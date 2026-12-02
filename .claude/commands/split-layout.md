---
description: Split screen: an effect preview and a Claude chat on top, you talking below
argument-hint: <clip.mp4>
---

Work from the root of the claude-video-codes repo (it has `vfx/`, `templates/`, `models/`). If `models/` is empty, run `python -m vfx.models` first. The input is a vertical talking-head clip (1080x1920 is ideal). Put every output in `out/<clip-name>/` and tell me the path when you're done.

Build it with the HyperFrames template in `templates/reel/`: copy it to `out/<clip-name>/reel/`, put my clip in its `assets/` as `clip.mp4` and `out/<clip-name>/cutout.webm` as `assets/cutout.webm`. Everything moves as a pure function of time inside `render(t)`, and the template's comments show where each kind of layer goes. Check with `npx hyperframes check`, render with `npx hyperframes render -o out/<clip-name>/<name>.mp4`, and look at 4 frames before you hand it over.

Switch the template to `SPLIT = true`: the top 55% holds two rounded cards (left: the effect preview, the same clip with the effect applied; right: a chat card where each command is typed, sent, shows "Editing..." and then a red check "Done"), and the bottom 45% is me. On each beat, a red pill with the command pops on my chest as I say the line. Commands on screen must be real commands from this repo.

Arguments: $ARGUMENTS
