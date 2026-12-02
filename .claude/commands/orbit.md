---
description: Cards orbit around you in 3D, passing behind and in front
argument-hint: <clip.mp4> <start s> <end s> [images]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.

Between <start> and <end>, put 5-7 rounded cards (my images if I gave them, otherwise ask me for some) on a tilted ring around my chest. Each card's depth decides its layer: the back half of the ring in `#behind` (my cut-out covers it), the front half in `#front`. One full turn takes about 4 s. Draw the ring line too, split the same way.

Arguments: $ARGUMENTS
