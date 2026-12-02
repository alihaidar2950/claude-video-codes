"""/cut-silence and helpers: measure speech and silence on the audio itself (not on a transcript's word times,
which drift by up to half a second), so cuts land in real gaps and never clip a word.

    python -m vfx.silence clip.mp4                 # speech islands: [start-end] per spoken phrase
    python -m vfx.silence clip.mp4 --gaps          # silences long enough to cut (default >= 0.35 s)
    python -m vfx.silence clip.mp4 --clicks        # sharp clicks (finger snaps, claps) with their times
    python -m vfx.silence clip.mp4 --cut out.mp4   # remove the silences, keep 0.12 s of air around each phrase
"""
import argparse
import subprocess

import numpy as np


def audio(path, sr=16000, hp=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr)] + (["-af", f"highpass=f={hp}"] if hp else []) + ["-f", "s16le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.int16).astype(np.float32)


def islands(x, sr=16000, thr=-34.0, win=0.025, merge=0.12, min_len=0.06):
    w = int(sr * win)
    db = np.array([20 * np.log10(np.sqrt((x[i:i + w] ** 2).mean()) / 32768 + 1e-9) for i in range(0, len(x) - w, w)])
    on, out, s = db > thr, [], None
    for k, v in enumerate(on):
        if v and s is None:
            s = k
        if not v and s is not None:
            out.append([s, k]); s = None
    if s is not None:
        out.append([s, len(on)])
    m = []
    for a, b in out:
        if m and (a - m[-1][1]) * win < merge:
            m[-1][1] = b
        else:
            m.append([a, b])
    return [(a * win, b * win) for a, b in m if (b - a) * win > min_len]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--thr", type=float, default=-34.0, help="speech threshold in dBFS")
    ap.add_argument("--gaps", action="store_true"); ap.add_argument("--min-gap", type=float, default=0.35)
    ap.add_argument("--clicks", action="store_true"); ap.add_argument("--cut", default=None)
    ap.add_argument("--air", type=float, default=0.12)
    a = ap.parse_args()
    if a.clicks:
        sr = 48000; x = audio(a.video, sr, hp=2500); h = int(0.005 * sr)
        e = np.array([np.abs(x[i:i + h]).max() for i in range(0, len(x) - h, h)])
        bg = np.convolve(e, np.ones(60) / 60, "same"); last = -1
        for i in range(1, len(e) - 1):
            if e[i] >= e[i - 1] and e[i] >= e[i + 1] and e[i] > 12000 and e[i] / (bg[i] + 1) > 8 and i * 0.005 - last > 0.25:
                last = i * 0.005; print(f"click {last:.2f}s  peak {int(e[i])}")
        return
    isl = islands(audio(a.video), thr=a.thr)
    if a.gaps:
        for (_, e0), (s1, _) in zip(isl, isl[1:]):
            if s1 - e0 >= a.min_gap:
                print(f"gap {e0:.2f}-{s1:.2f}  ({s1 - e0:.2f} s)")
        return
    if a.cut:
        keep = [(max(0, s - a.air), e + a.air) for s, e in isl]
        merged = []
        for s, e in keep:
            if merged and s <= merged[-1][1]:
                merged[-1][1] = e
            else:
                merged.append([s, e])
        sel = "+".join(f"between(t,{s:.3f},{e:.3f})" for s, e in merged)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf", f"select='{sel}',setpts=N/FRAME_RATE/TB",
                        "-af", f"aselect='{sel}',asetpts=N/SR/TB", a.cut], check=True)
        print("kept", len(merged), "phrases ->", a.cut)
        return
    for s, e in isl:
        print(f"[{s:.2f}-{e:.2f}]")


if __name__ == "__main__":
    main()
