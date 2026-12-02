---
description: Cut the silences out, on measured audio, never mid-word
argument-hint: <clip.mp4>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

1. `python -m vfx.silence <clip> --gaps`, and show me the gaps it found.
2. `python -m vfx.silence <clip> --cut out/<clip-name>/tight.mp4` (it keeps 0.12 s of air around each phrase).
3. Check every join: the level 50 ms either side of each cut must be under -45 dBFS. Transcript word times drift by up to half a second, so never pick cut points from a transcript alone.
4. If I repeated a line (a retake, a false start), keep the last full take and tell me which one you dropped. A false start that runs straight into the real line has no silence: cut at the quietest 10 ms between them.

Arguments: $ARGUMENTS
