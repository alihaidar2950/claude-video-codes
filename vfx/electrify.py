"""/electrify: the room drops to blue-black, the speaker goes cold blue with a crackling white-cyan rim, and jagged
lightning arcs jump from the frame edges onto the outline and between hands and head, with flash frames.

    python -m vfx.electrify clip.mp4 out/matte.mp4 out/electrify.mp4 --start 21 --end 23.5 [--charge 0.35]
"""
import argparse

import cv2
import numpy as np

from .vio import Writer, frames_with_matte, probe

rng = np.random.default_rng(21)


def bolt(img, p0, p1, width, col, depth=0):
    """Midpoint-displacement lightning from p0 to p1; sometimes forks once."""
    pts = [np.array(p0, np.float32), np.array(p1, np.float32)]
    disp = np.linalg.norm(pts[1] - pts[0]) * 0.28
    for _ in range(6):
        new = [pts[0]]
        for a, b in zip(pts[:-1], pts[1:]):
            d = b - a; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
            new += [(a + b) / 2 + n * rng.normal(0, disp), b]
        pts, disp = new, disp * 0.55
    cv2.polylines(img, [np.array(pts, np.int32).reshape(-1, 1, 2)], False, col, width, cv2.LINE_AA)
    if depth < 1 and rng.random() < 0.6:
        k = rng.integers(len(pts) // 3, len(pts) - 2)
        bolt(img, pts[k], pts[k] + rng.normal(0, 60, 2), max(1, width - 1), col, depth + 1)


def main():
    ap = argparse.ArgumentParser()
    for k in ("video", "matte", "out"):
        ap.add_argument(k)
    ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--charge", type=float, default=0.35, help="seconds after start before it fully charges")
    a = ap.parse_args()
    w, h, fps, _ = probe(a.video)
    s = max(1, round(w / 540))
    wr = Writer(a.out, w, h, fps)
    for t, fr, m in frames_with_matte(a.video, a.matte, a.start, a.end):
        k = float(np.clip((t - a.start) / max(a.charge, 1e-3), 0, 1)); flick = 0.75 + 0.25 * rng.random()
        f = fr.astype(np.float32)
        grey = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None]
        cold = grey * np.array([1.25, 1.0, 0.62]) * 0.9 + np.array([28, 10, 0])
        person = f * (1 - k) + cold * k
        bg = f * (1 - 0.82 * k) + np.array([40, 14, 6]) * k
        out = bg * (1 - m[..., None]) + person * m[..., None]
        mb = (m > 0.5).astype(np.uint8)
        band = cv2.dilate(mb, np.ones((4 * s + 1, 4 * s + 1), np.uint8)) - cv2.erode(mb, np.ones((2 * s + 1, 2 * s + 1), np.uint8))
        rim = cv2.GaussianBlur(band.astype(np.float32) * (rng.random((h, w)) < 0.55), (0, 0), 1.2 * s)
        glow = cv2.GaussianBlur(band.astype(np.float32), (0, 0), 9 * s) * 1.6
        light = np.zeros((h, w, 3), np.float32)
        ys, xs = np.nonzero(band)
        if k > 0 and len(ys):
            for _ in range(int(2 + 3 * k * flick)):
                j = rng.integers(len(ys))
                src = [(rng.integers(w), 0), (0, rng.integers(h // 2, h)), (w - 1, rng.integers(h // 2, h))][rng.integers(3)]
                bolt(light, src, (xs[j], ys[j]), int(rng.integers(2, 4)) * s, (255, 240, 200))
            for _ in range(int(1 + 2 * k)):
                i, j = rng.integers(len(ys), size=2)
                if abs(int(ys[i]) - int(ys[j])) > 0.125 * h:
                    bolt(light, (xs[i], ys[i]), (xs[j], ys[j]), 2 * s, (255, 250, 220))
            light = light + cv2.GaussianBlur(light, (0, 0), 7 * s) * np.array([1.4, 1.1, 0.6]) * 2.2
        edge = (rim * 255 * 1.2 + glow * 120)[..., None] * np.array([1.0, 0.92, 0.55])
        out = out + (edge + light) * k * flick
        if k > 0 and rng.random() < 0.12:
            out = out * 0.55 + np.array([255, 235, 200]) * 0.45
        wr.write(np.clip(out, 0, 255))
    wr.close(); print("wrote", a.out)


if __name__ == "__main__":
    main()
