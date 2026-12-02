---
description: A like counter races up behind you; hearts and follow pills burst out
argument-hint: <clip.mp4> <start s> <end s> <from> <to>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.

Between <start> and <end>, a giant counter in `#behind` counts from <from> to <to> (formatted 1.2K / 98.4K), easing out. In `#front`, heart pills with counts and two "+1 FOLLOW" pills pop around me (0.2 s apart), and about 40 small hearts float up from the bottom with random drift. Real numbers get their source in small type; illustrative numbers stay obviously round.

Arguments: $ARGUMENTS
