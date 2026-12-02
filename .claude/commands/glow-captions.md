---
description: Word-by-word captions above your head, the key word on a glowing bar
argument-hint: <clip.mp4>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

1. Get my words and their times with a local Whisper (faster-whisper, large-v3-turbo), so the audio stays on my machine. Run it on each phrase from `python -m vfx.silence <clip>` (whole-file transcripts loop and drift), and snap each phrase's start to its measured speech island.
2. Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.
3. Fill `KICK`: one line per phrase, 1-4 words, each word appearing at its time, one key word per line (`key: true`) on the blue bar. About 50 px, white, above my head, never over my mouth. Arabic stays right-to-left; English words inside an Arabic line keep their own direction.

Arguments: $ARGUMENTS
