---
description: Cut yourself out of a talking-head clip (matte + transparent WebM)
argument-hint: <clip.mp4> [cut times, e.g. 2.5,5.0]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

1. Run `python -m vfx.cutout <clip> out/<clip-name>/`. If I gave cut times (the clip is an edit), pass them as `--seams 2.5,5.0` so the matting resets at each cut.
2. Check it: put 3 frames of `cutout.webm` over a magenta background (decode with `-c:v libvpx-vp9` before `-i` to keep the transparency) and look at them. Hair, hands and shoulders should be whole; the chair and the room should be gone.
3. If the room leaks in anywhere, tell me where and at what second. Don't hide it.

Arguments: $ARGUMENTS
