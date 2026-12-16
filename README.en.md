# Summ 2

**Summarize books and videos or extract decisions, deadlines and open questions from meetings.**

Codex · 2026.12.17 · [Русский](README.md)

[Features](#features) · [Install](#install) · [Commands](#commands) · [FAQ](#faq)

<a name="features"></a>

## What Summ 2 does

```text
$summ-2 Summarize the attached meeting. Separate proposals from decisions and identify cancellations.
```

A brief with current decisions, dropped proposals and open questions.

**If you only have a local recording**, provide it and request a summary. For speech without a transcript, install [Transcribe Local Media](https://github.com/NGerasimoB/Transcribe-Local-Media-NG) on Windows with NVIDIA. Temporary text is not saved beside the source. If you request both outputs, one transcription serves both.

## Why use it

If a Friday launch moves to Monday at the end of a meeting, the team needs one current date. Summ 2 distinguishes final decisions from earlier proposals. Timestamps let you revisit disputed figures.

## How it works

1. Identify the audience and recording range.
2. Check statements against slides and later corrections.
3. Group outcomes by topic and flag unresolved questions.

<a name="install"></a>

## Installation

Paste into Codex:

```text
Install from https://github.com/NGerasimoB/adaptive-summary-ng, branch main:
skill/summ-2 → $CODEX_HOME/skills/summ-2
Copy the folders with resources, excluding .git.
CODEX_HOME defaults to ~/.codex. Preserve local edits.
Check dependencies and skill discovery. Report missing components.
Do not run production tasks during setup.
```

<details>
<summary><strong>Requirements and dependencies</strong></summary>

Codex skill files: Windows, macOS and Linux. Runtime requirements depend on the task.

Text needs only Codex and the source. Local video uses FFmpeg and FFprobe; scene scanning also needs Python 3.11+ and `python -m pip install numpy`. Spoken content requires audio access or a transcript.

</details>

<details>
<summary><strong>Manual installation and setup</strong></summary>

1. Download the [current branch ZIP](https://github.com/NGerasimoB/adaptive-summary-ng/archive/refs/heads/main.zip) and extract it, or run:

   ```sh
   git clone --depth 1 https://github.com/NGerasimoB/adaptive-summary-ng.git
   ```

2. Copy the contents of each selected source into its destination under `~/.codex/skills/` (Windows: `%USERPROFILE%\.codex\skills\`). Use `CODEX_HOME/skills` if configured. Paths start at the checkout root; `.` means the root without `.git`.

| Source | Folder under skills | Purpose |
|---|---|---|
| `skill/summ-2` | [summ-2](skill/summ-2/SKILL.md) | Summarize books and videos or extract decisions, deadlines and open questions from meetings. |

No Whisper required for text. For transcription plus summary install [Transcribe Local Media](https://github.com/NGerasimoB/Transcribe-Local-Media-NG) separately.

</details>

<details>
<summary><strong>Verification, updates and removal</strong></summary>

- Check `skills/summ-2/SKILL.md`. In a fresh Codex chat select `$summ-2` and ask what inputs it needs without running it. Verify it appears in the picker and describes its inputs.
- Download a fresh copy or run `git pull --ff-only` in a clean clone. Save local edits outside the skills directory and replace only mapped folders.
- Remove only the installed folders from `skills` to uninstall. Start a new chat.

</details>

<a name="commands"></a>

## Commands

| Request | Result |
| :--- | :--- |
| `$summ-2 Compare these two meetings. What got resolved?` | Updates on earlier questions and remaining disagreements |
| `$summ-2 Find discrepancies between slides and speech` | Both values with timestamps when available |

<a name="faq"></a>

## FAQ

<details>
<summary><strong>What if nobody named an owner?</strong></summary>

The brief leaves unassigned work open rather than inventing names or dates.

</details>

<details>
<summary><strong>Do I need a transcript?</strong></summary>

No. Accessible content is enough. If you supply text only, checking the screen requires the recording.

</details>

<details>
<summary><strong>Change history</strong></summary>

2026.12.17 · Added a single `summary-text` pass for local recordings without a transcript.

2026.12.13 · Added timestamped frame review, recurring discussion tracking and a trading meeting format.

</details>

<details>
<summary><strong>Technical documentation</strong></summary>

- [summ-2](skill/summ-2/SKILL.md)
- [video.md](skill/summ-2/references/video.md)
- [meeting-and-book-discussion.md](skill/summ-2/references/meeting-and-book-discussion.md)

</details>

<details>
<summary><strong>License and sources</strong></summary>

No package-wide license is specified. Third-party components keep their own terms.

</details>

---

Package by [NGerasimoB](https://github.com/NGerasimoB) · [More skills](https://github.com/NGerasimoB?tab=repositories)
