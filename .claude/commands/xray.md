---
description: Turn into an X-ray scan with a skull locked to your face
argument-hint: <clip.mp4> <start s> <end s>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).
If `out/<clip-name>/face.json` doesn't exist yet, run `python -m vfx.face <clip> out/<clip-name>/face.json` first.

1. Run `python -m vfx.xray <clip> out/<clip-name>/matte.mp4 out/<clip-name>/face.json out/<clip-name>/xray.mp4 --start <start> --end <end>`.
2. Splice it back into the clip at <start> with ffmpeg (keep the original audio) and add a 4-frame white flash where it cuts in. Write `out/<clip-name>/xray-edit.mp4`.
3. A HUD (three small mono labels top-left) only if I ask for one.

Arguments: $ARGUMENTS
