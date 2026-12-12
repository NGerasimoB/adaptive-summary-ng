"""Locate candidate moments on a local video clock. No network or frame files.
Run with the media or transcription Python (NumPy), FFmpeg and FFprobe.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
import re
import statistics
import subprocess
import tempfile
import numpy as np

WIDTH, HEIGHT = 256, 144


def region(value):
    try:
        x, y, w, h = map(float, value.split(","))
        if not (0 <= x < 1 and 0 <= y < 1 and w > 0 and h > 0 and x+w <= 1 and y+h <= 1):
            raise ValueError
        return (slice(int(y*HEIGHT), math.ceil((y+h)*HEIGHT)),
                slice(int(x*WIDTH), math.ceil((x+w)*WIDTH)))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("ROI: x,y,width,height as fractions in [0,1]") from exc


def scan(path, start, end, fps, zones):
    # select() retains actual presentation timestamps, including variable fps.
    cmd = ["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-v", "info", "-xerror",
           "-ss", str(start), "-i", str(path), "-t", str(end-start),
           "-map", "0:v:0", "-an", "-vf",
           f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{1/fps-0.000001})',"
           f"scale={WIDTH}:{HEIGHT}:flags=area,format=gray,showinfo",
           "-fps_mode","passthrough","-f","rawvideo","pipe:1"]
    # Bound pixel memory independently of duration. Keep only scalar changes
    # and compact signatures. The showinfo log is a temporary stream.
    scores, keys = [], []
    last = None
    with tempfile.TemporaryFile() as log:
        with subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=log) as proc:
            while True:
                chunk = proc.stdout.read(WIDTH*HEIGHT)
                if not chunk:
                    break
                if len(chunk) != WIDTH*HEIGHT:
                    raise ValueError("incomplete video frame")
                image = np.frombuffer(chunk,dtype=np.uint8).reshape(HEIGHT,WIDTH)
                if last is None:
                    scores.append(0.)
                else:
                    diff = np.abs(image.astype(np.int16)-last)
                    scores.append(float(max([diff.mean()]+[diff[r].mean() for r in zones])))
                keys.append((image.reshape(9,16,16,16).mean(axis=(1,3))//12).astype("u1").tobytes()
                            + bytes(int(image[r].mean()//6) for r in zones))
                last = image
            status = proc.wait()
        log.seek(0)
        stamps = []
        for line in log:
            if b"showinfo" in line:
                match = re.search(rb"\bn:\s*(\d+).*?\bpts_time:\s*([.\deE+-]+)",line)
                if match:
                    stamps.append(start+float(match[2]))
        if status or not scores or len(stamps)<len(scores):
            raise RuntimeError(f"decode or timestamp failure: exit {status}, {len(scores)} frames, {len(stamps)} timestamps")
    return stamps[:len(scores)], scores, keys


def select(stamps, scores, keys, limit):
    # Compare a frame with nearby baseline activity, not a global magic threshold.
    changes = []
    for i,score in enumerate(scores):
        if score < 5.:
            continue
        local = scores[max(1,i-4):i]+scores[i+1:i+5]
        avg = statistics.median(local) if local else 0.
        if score >= max(5.,avg*2.7):
            changes.append(i)
    # Suppress consecutive near duplicates only, never a return to a prior chart.
    overview = []
    for n in np.linspace(0,len(keys)-1,min(10,len(keys)),dtype=int):
        i = int(n)
        if not overview or keys[i] != keys[overview[-1]] or any(overview[-1]<j<=i for j in changes):
            overview.append(i)
    candidates = sorted(set(overview+changes))
    if len(candidates)>limit:
        chosen = [candidates[int(i)] for i in np.linspace(0,len(candidates)-1,limit)]
    else:
        chosen = candidates
    keep = set(chosen)
    return {"overview_s":[round(stamps[i],4) for i in chosen],
            "change_s":[round(stamps[i],4) for i in changes if i in keep],
            "omitted":len(candidates)-len(chosen)}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("path",type=Path)
    p.add_argument("--start",type=float,default=0)
    p.add_argument("--end",type=float)
    p.add_argument("--fps",type=float)
    p.add_argument("--roi",type=region,action="append",default=[])
    p.add_argument("--limit",type=int,default=32)
    args=p.parse_args()
    path=args.path.resolve(strict=True)
    info=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries",
        "stream=codec_type,start_time,duration:format=duration","-of","json",str(path)]))
    if not any(s["codec_type"]=="video" for s in info["streams"]):
        p.error("no video stream")
    duration=float(info.get("format",{}).get("duration") or 0)
    end=duration if args.end is None else args.end
    if not 0<=args.start<end<=duration+.001 or not 2<=args.limit<=500:
        p.error("invalid interval or result limit")
    fps=args.fps if args.fps is not None else (8 if end-args.start<=60 else 4 if end-args.start<=600 else 2)
    if not .1<=fps<=60:
        p.error("fps outside 0.1..60")
    ts,values,keys=scan(path,args.start,end,fps,args.roi)
    summary=select(ts,values,keys,args.limit)
    print(json.dumps(dict(start=args.start,end=end,fps=fps,sampled=len(ts),first=ts[0],last=ts[-1],
        audio_tracks=sum(s["codec_type"]=="audio" for s in info["streams"]),**summary)))


if __name__=="__main__":
    main()
