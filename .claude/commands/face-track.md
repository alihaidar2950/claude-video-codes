---
description: Track your face on every frame (eyes, nose, mouth corners)
argument-hint: <clip.mp4>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

1. Run `python -m vfx.face <clip> out/<clip-name>/face.json`.
2. Report the frame count, then check 3 frames by drawing the box and the 5 points with OpenCV. A hand passing in front of the face must not make the box jump (the script holds the last face on a jump).

Arguments: $ARGUMENTS
