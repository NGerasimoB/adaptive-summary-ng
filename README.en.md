# Summ 2

[Русский](README.md) · Codex · 2026.12.13

Summarize books and videos or extract decisions, deadlines and open questions from meetings.

## Example

> `$summ-2` Summarize the attached meeting. Separate proposals from decisions and identify cancellations.

## Agent installation prompt

> Install only summ-2 from https://github.com/NGerasimoB/adaptive-summary-ng into Codex using the default branch. Follow the README mapping and requirements, preserve local edits and exclude .git. Check SKILL.md names and dependencies. Report installed paths and missing tools without running a production task.

## Manual setup

Codex skill files: Windows, macOS and Linux. Runtime requirements depend on the task.

Text needs only Codex and the source. Local video uses FFmpeg and FFprobe; scene scanning also needs Python 3.11+ and `python -m pip install numpy`. Spoken content requires audio access or a transcript.

1. Download the [current branch ZIP](https://github.com/NGerasimoB/adaptive-summary-ng/archive/refs/heads/main.zip) and extract it, or run:

   ```sh
   git clone --depth 1 https://github.com/NGerasimoB/adaptive-summary-ng.git
   ```

2. Copy the contents of each selected source into its destination under `~/.codex/skills/` (Windows: `%USERPROFILE%\.codex\skills\`). Use `CODEX_HOME/skills` if configured. Paths start at the checkout root; `.` means the root without `.git`.

| Source | Folder under skills | Purpose |
|---|---|---|
| `skill/summ-2` | [summ-2](skill/summ-2/SKILL.md) | Summarize books and videos or extract decisions, deadlines and open questions from meetings. |

No Whisper required for text. For transcription plus summary install [Transcribe Local Media](https://github.com/NGerasimoB/Transcribe-Local-Media-NG) separately.

## Verify, update and uninstall

- Check `skills/summ-2/SKILL.md`. In a fresh Codex chat select `$summ-2` and ask what inputs it needs without running it. Verify it appears in the picker and describes its inputs.
- Download a fresh copy or run `git pull --ff-only` in a clean clone. Save local edits outside the skills directory and replace only mapped folders.
- Remove only the installed folders from `skills` to uninstall. Start a new chat.

## Changes · 2026.12.13

Added timestamped frame review, recurring discussion tracking and a trading meeting format.

## Credits and licensing

[NGerasimoB](https://github.com/NGerasimoB) · No package-wide license is specified. Third-party components keep their own terms.
