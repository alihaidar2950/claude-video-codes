# 20 Claude codes for editing your reels / ٢٠ كود Claude لتعدّل الريلز تبعك

<div dir="rtl">

## بالعربي

هيدي الـ٢٠ كود يلّي وعدتكن فيهن بالريل. كل كود هوّي **slash command** لـ Claude Code: بتكتبو، وClaude بيطبّق الإفكت على الفيديو تبعك.

- كل شي بيشتغل **عاللابتوب تبعك**. الفيديو ما بيطلع لأي موقع.
- الإفكتس يلّي بتشتغل على وجّك وجسمك (x-ray، snap، electrify...) إلها **سكريبتات Python جاهزة ومجرّبة**.
- الباقي (الكلمات، الكومنتس، اللايكات، الكابشنز) بيبنيهن Claude على **template** موجود بالـrepo.

### كيف بتبلّش (مرّة وحدة)

1. نزّل [Claude Code](https://claude.com/claude-code) و [ffmpeg](https://ffmpeg.org/download.html) و Python 3.10 أو أحدث و Node.js 18 أو أحدث.
2. نزّل هالـrepo:
   ```
   git clone https://github.com/alihaidar2950/claude-video-codes
   cd claude-video-codes
   pip install -r requirements.txt
   python -m vfx.models
   ```
   آخر أمر بينزّل ٣ موديلات مفتوحة (حوالي ٣١ MB).
3. حطّ الفيديو تبعك بالفولدر (عامودي، 1080x1920 أحسن شي)، وافتح Claude Code بنفس الفولدر:
   ```
   claude
   ```
4. اكتب الكود. مثلاً:
   ```
   /xray my-clip.mp4 2.0 4.5
   /snap my-clip.mp4
   /void my-clip.mp4
   ```

### الـ٢٠ كود

الجدول تحت بالإنكليزي فيه كل كود وشو بيعمل. الكودات من ١ لـ ٩ هنّي يلّي شفتوهن بالريل.

</div>

## In English

These are the 20 codes from the reel. Each one is a **Claude Code slash command**: you type it, and Claude applies the effect to your own video.

- **Everything runs on your machine.** Your footage is never uploaded anywhere.
- **The effects on your face and body** (x-ray, snap, electrify, breakdown, void, cut-out) come with tested Python scripts in `vfx/`.
- **The text and graphic layers** (kinetic text, comments, likes, captions, hero words) are built by Claude on the HyperFrames template in `templates/reel/`.

### Setup (once)

1. Install [Claude Code](https://claude.com/claude-code), [ffmpeg](https://ffmpeg.org/download.html), Python 3.10+ and Node.js 18+.
2. Clone and install:
   ```
   git clone https://github.com/alihaidar2950/claude-video-codes
   cd claude-video-codes
   pip install -r requirements.txt
   python -m vfx.models
   ```
   The last line downloads three open models (about 31 MB) into `models/`.
3. Put your clip in the folder (vertical; 1080x1920 is ideal) and start Claude Code there: `claude`.
4. Type a code, for example `/xray my-clip.mp4 2.0 4.5`. Outputs go to `out/<clip-name>/`.

### The 20 codes

| # | Code | What it does | Built with |
| --- | --- | --- | --- |
| 1 | `/xray` | You turn into an X-ray scan, with a skull locked to your face | `vfx/xray.py` |
| 2 | `/kinetic-text` | Huge words fly in behind you, between you and the room | template |
| 3 | `/orbit` | Cards orbit around you in 3D, passing behind and in front | template |
| 4 | `/graphs` | A bar chart rises in front of you, with a trend line and a % badge | template |
| 5 | `/likes` | A like counter races up behind you; hearts and follow pills burst out | template |
| 6 | `/comments` | Comment bubbles flood the screen until they cover everything | template |
| 7 | `/breakdown` | A face wireframe scans you, then target rings lock on your eyes and mouth | `vfx/breakdown.py` |
| 8 | `/snap` | Snap your fingers and turn into glowing dust | `vfx/snap.py` |
| 9 | `/electrify` | Blue-black room, a crackling rim around you, lightning arcs | `vfx/electrify.py` |
| 10 | `/cutout` | Cut yourself out of the clip (matte + transparent video) | `vfx/cutout.py` |
| 11 | `/face-track` | Track your eyes, nose and mouth on every frame | `vfx/face.py` |
| 12 | `/void` | Replace your room with a dark spotlit studio | `vfx/void.py` |
| 13 | `/cut-silence` | Cut the silences out, on measured audio, never mid-word | `vfx/silence.py` |
| 14 | `/hero-word` | One giant glowing word behind your head, with brackets and pixel flicker | template |
| 15 | `/glow-captions` | Word-by-word captions above your head, the key word on a glowing bar | template + local Whisper |
| 16 | `/punch-in` | Jump-cut zooms on the words that matter | template or ffmpeg |
| 17 | `/split-layout` | Split screen: effect preview and a Claude chat on top, you below | template |
| 18 | `/react-opener` | Open on you watching a reel on your phone, then "my turn" | template |
| 19 | `/loudness` | Master the mix: clear voice, quiet effects, -14 LUFS | ffmpeg |
| 20 | `/cover` | A cover from your real frame: sharp face, short headline, clean background | `vfx/` + template |

Each command lives in `.claude/commands/<name>.md`. Open one to see exactly what Claude will do, and edit it to make it yours.

### How it works

- **Cut-out:** [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting) draws the edge of your hair and hands, and MediaPipe's person segmenter removes the chair and the room. Everything else builds on this matte.
- **Face tracking:** OpenCV's YuNet detector finds your eyes, nose and mouth corners on every frame. It holds the last position when a hand passes in front, so the skull and the mesh don't jump.
- **Effects:** plain NumPy and OpenCV, frame by frame. Each one reads the matte and writes an MP4, or a WebM with transparency for overlays.
- **Layers:** in the [HyperFrames](https://hyperframes.heygen.com) template, the words and cards sit in `#behind`, your cut-out covers them, and `#front` sits on top. That's how a word can pass behind your head.

### Measured, not guessed

- **Cuts land in real gaps.** `vfx/silence.py` cuts on the audio level, not on transcript word times. Transcript times drift by up to half a second, and that clips the last letter of a word.
- **The snap is found by its sound.** `--clicks` lists sharp transients, and the loudest one while your hand is up is the snap.

### Tested on

A 1080x1920, 30 fps phone clip, on a Windows laptop CPU (no GPU): `cutout`, `face`, `xray`, `breakdown`, `snap`, `electrify`, `void` and `silence`.

### Licences

- **This repo's code and commands:** MIT (see `LICENSE`).
- **Models, downloaded separately by `python -m vfx.models` and not included here:**
  - Robust Video Matting: GPL-3.0;
  - MediaPipe selfie segmenter: Apache-2.0;
  - YuNet: MIT.
- **Fonts in `templates/reel/assets/fonts`:** Geist and Alexandria, both SIL Open Font License.
