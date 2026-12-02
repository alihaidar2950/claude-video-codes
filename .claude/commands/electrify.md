---
description: Get electrocuted: blue-black room, crackling rim, lightning arcs
argument-hint: <clip.mp4> <start s> <end s>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

1. Run `python -m vfx.electrify <clip> out/<clip-name>/matte.mp4 out/<clip-name>/electrify.mp4 --start <start> --end <end>`.
2. Splice it back into the clip with the original audio. It reads best on a line where I shake my hands like a shock.

Arguments: $ARGUMENTS
