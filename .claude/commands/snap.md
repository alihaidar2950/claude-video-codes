---
description: Snap your fingers and turn into glowing dust
argument-hint: <clip.mp4> [snap time s]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

1. Find the snap: `python -m vfx.silence <clip> --clicks`. The snap is the loudest click while my hand is up. If I gave a time, use mine.
2. Run `python -m vfx.snap <clip> out/<clip-name>/matte.mp4 out/<clip-name>/snap.webm --start <snap - 0.3> --end <snap + 2.2> --snap <snap>`. Add `--from-right` if I snap with the hand on the right of the screen.
3. Composite: the room (or the `/void` plate) underneath, `snap.webm` on top from <snap - 0.3>. Add a 3-frame white flash on the snap and a short, quiet boom (about 15% volume, never louder than my voice, nothing else on top of it).

Arguments: $ARGUMENTS
