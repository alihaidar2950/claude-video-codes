---
description: Comment bubbles flood the screen until they cover everything
argument-hint: <clip.mp4> <start s> <end s> [comments.txt]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.

Between <start> and <end>: first about 20 bubbles land along my outline (30-150 px outside the matte edge, from the bottom up over my head), then an accelerating flood of about 150 overlapping bubbles (white and dark, an avatar letter plus text, a few "seen?" and heart-count tags) covers the whole frame, face included, by the end. Use real comments from my posts if I give a file (no usernames, first letters only), otherwise short generic reactions in my language ("how??", "need this", "tutorial pls").

Arguments: $ARGUMENTS
