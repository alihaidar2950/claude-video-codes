"""Shared video I/O for the vfx scripts: probe, frame readers (with an aligned matte), and ffmpeg writers.

Everything works on whatever size the input is (a 9:16 phone clip, 1080x1920, is what the codes were made on).
ffmpeg and ffprobe must be on PATH.
"""
import json
import subprocess
from pathlib import Path

import numpy as np

MODELS = Path(__file__).resolve().parent.parent / "models"


def probe(path):
    """Return (width, height, fps, duration) of a video."""
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    s = j["streams"][0]
    num, den = (int(x) for x in s["r_frame_rate"].split("/"))
    return int(s["width"]), int(s["height"]), num / den, float(j["format"]["duration"])


def frames(path, start=0.0, end=None, gray=False):
    """Yield (time, frame) from `path`. Frames are HxWx3 uint8 BGR (or HxW float32 0..1 when gray=True)."""
    w, h, fps, dur = probe(path)
    end = dur if end is None else min(end, dur)
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", str(path), "-t", f"{end - start:.3f}",
           "-f", "rawvideo", "-pix_fmt", "gray" if gray else "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * (1 if gray else 3)
    k = 0
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        a = np.frombuffer(buf, np.uint8)
        yield start + k / fps, (a.reshape(h, w).astype(np.float32) / 255.0 if gray else a.reshape(h, w, 3))
        k += 1
    p.stdout.close(); p.wait()


def frames_with_matte(video, matte, start=0.0, end=None):
    """Yield (time, frame, alpha) with the matte (a grey video from cutout.py) aligned frame by frame."""
    for (t, fr), (_, m) in zip(frames(video, start, end), frames(matte, start, end, gray=True)):
        yield t, fr, m


class Writer:
    """Pipe frames into ffmpeg. alpha=True writes a VP9 WebM with transparency (BGRA frames), else H.264 MP4 (BGR)."""

    def __init__(self, path, w, h, fps, alpha=False):
        if alpha:
            enc = ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "28", "-row-mt", "1",
                   "-deadline", "realtime", "-cpu-used", "8", "-auto-alt-ref", "0"]
        else:
            enc = ["-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p"]
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra" if alpha else "bgr24",
                                   "-s", f"{w}x{h}", "-r", f"{fps:.5f}", "-i", "-"] + enc + [str(path)], stdin=subprocess.PIPE)

    def write(self, frame):
        self.p.stdin.write(np.ascontiguousarray(frame).astype(np.uint8).tobytes())

    def close(self):
        self.p.stdin.close(); self.p.wait()


def model(name):
    """Path to a downloaded model file (run `python -m vfx.models` once)."""
    p = MODELS / name
    if not p.exists():
        raise SystemExit(f"Missing {p}. Run: python -m vfx.models")
    return p
