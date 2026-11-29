---
name: harvest
description: Turn a raw .docx article in old_apps/BaagvaaniBrain/social-media-content/raw-blog/ into a publication-ready bilingual blog folder (english.md, hindi.md, metadata.md, prompts.md, images/). Use when the user says "harvest", "🍏 harvest", "process the latest blog", "process a new blog", "generate blog content", or names a raw-blog document.
---

# Baagvaani Harvest (from the workspace root)

This is the workspace copy of the `harvest` skill in
`old_apps/BaagvaaniBrain/.claude/skills/harvest/`, so it works when Claude is
opened at `BaagichaWorkspace/`. Keep the two in step.

All paths below are under **`old_apps/BaagvaaniBrain/`** (call it `BRAIN`).
The full specification is `BRAIN/social-media-content/baagvaani-brain/INSTRUCTIONS.md`;
read it before you start and follow it end to end. Also read `BRAIN/CLAUDE.md`
(house rules). This file is only the short version.

## Non-negotiables

1. **Never retype the source.** `extract-docx.py` transcribes the `.docx`
   mechanically. Hand-typing body copy breaks RULE #1 (verbatim English).
2. **HTML only** in `english.md` / `hindi.md`, no Markdown, ever.
3. **Always finish with `validate.py`** and fix every FAIL before reporting.
4. **Never edit files in `raw-blog/`.**

## Commands

On this Windows PC Python is `py` (Git Bash). Run from
`BRAIN/social-media-content/baagvaani-brain/`:

```bash
cd old_apps/BaagvaaniBrain/social-media-content/baagvaani-brain
py extract-docx.py --list                    # what's pending
py extract-docx.py "fragment" --report       # how headings were detected
py extract-docx.py "fragment" --write        # writes ../blogs/<slug>/english.md + images/
py validate.py <slug> --source "fragment"    # grade the output
```

The argument is a case-insensitive **fragment** of the filename. raw-blog
names contain non-breaking spaces, so never type them in full.

If `python-docx` is missing: `py -m pip install --user python-docx Pillow`.

## Sequence

1. `--list` → find the PENDING file (or the one the user named).
2. `--report` → note any AMBIGUOUS short-bold lines.
3. `--write` → generates `english.md` and `images/`.
4. Edit `english.md`: fix ambiguous tags, add `<!-- IMAGE 1..N -->` markers,
   replace the TODO excerpt (≤ 500 chars). Change tags only, never words.
5. Write `hindi.md`, `metadata.md`, `prompts.md` per
   `blog-combined-prompt.md`, using `hinglish-glossary.md` for Hindi wording.
6. `validate.py <slug> --source "fragment"` until clean.
7. Add the row to `manifest.md` with status `done` and today's date.
8. Report the paths, the prompt count, the validator summary, and any
   judgement calls you made.

## Related

- Images: `BRAIN/.claude/skills/compress-images/SKILL.md`.
- Pushing to the app: `BRAIN/.claude/skills/publish-content/SKILL.md`.
- Working in a plain chat window with no repo access? Hand the user
  `BRAIN/social-media-content/baagvaani-brain/PORTABLE-PROMPT.md`.
