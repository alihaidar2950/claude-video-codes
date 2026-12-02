---
description: One giant glowing word behind your head, with corner brackets and pixel flicker
argument-hint: <clip.mp4> <time s> <WORD> [red]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.

The template already does this: add `{ word: "<WORD>", at: <time>, out: <time + 1.5> }` to `HERO` (add `cls: "red"` for a warning word). It glitches in (flicker frames and a small shake), scales from 0.86 to 1, and sits in `#behind`, so my head covers its middle. Corner brackets slide in and pixel squares flicker around it. Size it to span about 90% of the width.

Arguments: $ARGUMENTS
