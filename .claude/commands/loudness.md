---
description: Master the mix: clear voice, quiet effects, -14 LUFS
argument-hint: <video.mp4>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

1. Measure: `ffmpeg -i <video> -af ebur128 -f null -`, and report the integrated loudness and true peak.
2. Voice: highpass 80 Hz, a gentle 2:1 compressor, loudnorm to -16 LUFS on the voice alone.
3. Effects 4-6 dB under the voice (accents only, no constant whooshes); a music bed, if any, about 20 dB under.
4. Master to -14 LUFS with true peak at -1.5 dB, video stream copied, into `out/<name>/master.mp4`.

Arguments: $ARGUMENTS
