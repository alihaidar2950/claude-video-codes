---
description: A cover from your real frame: sharp face, short headline, clean background
argument-hint: <clip.mp4> <HEADLINE>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.
If `out/<clip-name>/matte.mp4` doesn't exist yet, run `python -m vfx.cutout <clip> out/<clip-name>/` first (a few minutes on a laptop CPU).

1. Pick 5 candidate frames: eyes open, mouth closed or mid-smile, face lit from the front, sharp (the highest Laplacian variance inside the face box). Show me all 5 and let me choose.
2. Cut me out with the matte and place me over the `/void` plate (or my brand colour), in the lower half of the frame.
3. Headline: 2-5 words, heavy type, top third, never over my face. Export a 1080x1920 PNG and a 1080x1350 crop for the profile grid.
4. Never let an image model redraw my face; only the background may be generated.

Arguments: $ARGUMENTS
