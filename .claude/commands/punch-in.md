---
description: Jump-cut zooms on the words that matter
argument-hint: <clip.mp4> [words or times]
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

1. Pick one punch every 3-6 s: on a key word, on a pivot ("but", "the best part") and on the call to action. If I listed words or times, use mine.
2. Each punch is an instant scale to 1.08-1.15x centred on my face (`python -m vfx.face` gives the face box), held until the next punch, then back to 1.0. Never above 1.2x when I'm already close to the camera.
3. Render with the template's `PUNCH` list, or with ffmpeg `crop` + `scale` per span.

Arguments: $ARGUMENTS
