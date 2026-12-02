---
description: Replace your room with a dark spotlit studio
argument-hint: <clip.mp4> [hex colour]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

1. Run `python -m vfx.void <clip> out/<clip-name>/matte.mp4 out/<clip-name>/void.mp4` (add `--color 1a0f2e` if I gave a colour).
2. Put the clip's audio back on the result (`-map 0:v -map 1:a -c:v copy`).
3. Show me one frame. If a chair edge or a door shows next to me, the matte needs a cleaner take: say so.

Arguments: $ARGUMENTS
