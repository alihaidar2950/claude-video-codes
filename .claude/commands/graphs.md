---
description: A bar chart rises in front of you with a trend line and a % badge
argument-hint: <clip.mp4> <start s> <end s> <numbers>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.

Between <start> and <end>, draw 6 bars at chest height that grow one after another (0.08 s apart), then a red line draws over their tops and a badge pops with the change. Use only numbers I give you, with their label (for example "views per reel, Jan-Jun"). If I give none, ask me. Never invent data.

Arguments: $ARGUMENTS
