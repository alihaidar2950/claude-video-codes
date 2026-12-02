---
description: Open on you watching a reel on your phone, then "my turn"
argument-hint: <watching.mp4> <reel.mp4> <talk.mp4>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

Inputs: <watching.mp4> (me holding my phone, watching), <reel.mp4> (the reel I watched: a recording I may show, credited on screen with the creator's handle), <talk.mp4> (my take).

1. Opener, about 11 s: the top shows a phone mock playing the first 8 s of <reel.mp4> at normal speed (its audio at 55% with a phone-speaker EQ: highpass 380 Hz, lowpass 6.5 kHz). The bottom shows me watching, framed wide enough that my hands and the phone are in shot. No fast-forward.
2. Hard cut to the end of my watching shot: I lower the phone and look up into the lens. If I say a line there ("my turn"), find it on the audio and pop it up as one glowing word.
3. Zoom through the phone screen into <talk.mp4>.

Arguments: $ARGUMENTS
