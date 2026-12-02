"""/void: replace the room with a dark, spotlit studio void and keep the speaker in front of it.

    python -m vfx.void clip.mp4 out/matte.mp4 out/void.mp4 [--color 0a1330] [--grade 1.06]
"""
import argparse

import cv2
import numpy as np

from .vio import Writer, frames_with_matte, probe


def void_plate(w, h, base):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx, ny = (xx - w / 2) / w, yy / h
    room = np.exp(-((nx / 0.75) ** 2 + ((ny - 0.55) / 0.55) ** 2)) * 1.0           # navy glow in the middle
    col = np.array(base, np.float32)[None, None, :] * room[..., None] + np.array([5, 3, 1], np.float32)
    cone_w = 0.09 + 0.42 * ny                                                       # light cone from the top
    cone = np.clip(1 - np.abs(nx) / cone_w, 0, 1) ** 1.6 * np.clip(1 - ny * 0.9, 0, 1)
    cone = cv2.GaussianBlur(cone.astype(np.float32), (0, 0), w * 0.025)
    hot = np.exp(-(((xx - w / 2) / (0.1 * w)) ** 2 + ((yy - 0.012 * h) / (0.012 * h)) ** 2))
    return np.clip(col + (cone * 95 + hot * 230)[..., None] * np.array([1.0, 0.94, 0.88]), 0, 255)


def main():
    ap = argparse.ArgumentParser()
    for k in ("video", "matte", "out"):
        ap.add_argument(k)
    ap.add_argument("--color", default="0a1330", help="hex RGB of the void")
    ap.add_argument("--grade", type=float, default=1.06, help="contrast on the speaker")
    a = ap.parse_args()
    w, h, fps, _ = probe(a.video)
    r, g, b = (int(a.color[i:i + 2], 16) for i in (0, 2, 4))
    plate = void_plate(w, h, (b, g, r))
    wr = Writer(a.out, w, h, fps)
    for _, fr, m in frames_with_matte(a.video, a.matte):
        p = np.clip((fr.astype(np.float32) - 128) * a.grade + 128 + 4, 0, 255)
        mm = cv2.GaussianBlur(m, (0, 0), 0.8)[..., None]
        wr.write(p * mm + plate * (1 - mm))
    wr.close(); print("wrote", a.out)


if __name__ == "__main__":
    main()
