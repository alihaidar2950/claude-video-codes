---
description: A face wireframe scans you, then target rings lock on your eyes and mouth
argument-hint: <clip.mp4> <start s> <end s>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).
If `out/<clip-name>/face.json` doesn't exist yet, run `python -m vfx.face <clip> out/<clip-name>/face.json` first.

1. Run `python -m vfx.breakdown <clip> out/<clip-name>/matte.mp4 out/<clip-name>/face.json out/<clip-name>/breakdown.webm --start <start> --end <end>`.
2. Overlay it on the clip from <start> (decode the WebM with `-c:v libvpx-vp9` to keep its transparency), with a 1.25x punch-in on the face for the same span.
3. Put labels at the ends of the three leader lines. Use real numbers only if I give them; otherwise neutral labels (EYES, MOUTH, FRAME). Never invent stats.

Arguments: $ARGUMENTS
