"""/xray: the speaker turns into an X-ray scan, with a skull locked to the tracked face.

Needs the matte from cutout.py and face.json from face.py.

    python -m vfx.xray clip.mp4 out/matte.mp4 out/face.json out/xray.mp4 --start 0 --end 3.4
"""
import argparse

import cv2
import numpy as np

from .fxlib import Face, ellipse_pts, to_img
from .vio import Writer, frames_with_matte, probe


def skull(face, t, w, h):
    o, ex, ey, d, my = face.frame(t)
    bone = np.zeros((h, w), np.float32); hole = np.zeros((h, w), np.float32)
    poly = lambda pts: np.round(to_img(pts, o, ex, ey, d)).astype(np.int32)
    cv2.fillPoly(bone, [poly(ellipse_pts(0, -0.42, 1.02, 1.18))], 0.85, cv2.LINE_AA)
    jaw = [(-1.0, -0.1), (-0.95, 0.45), (-0.72, my * 0.95), (-0.45, my + 0.55), (0, my + 0.72), (0.45, my + 0.55), (0.72, my * 0.95), (0.95, 0.45), (1.0, -0.1)]
    cv2.fillPoly(bone, [poly(jaw)], 0.72, cv2.LINE_AA)
    for sx in (-0.5, 0.5):
        cv2.fillPoly(hole, [poly(ellipse_pts(sx, 0.02, 0.36, 0.31))], 1.0, cv2.LINE_AA)
    cv2.fillPoly(hole, [poly([(0, 0.32), (0.16, 0.66), (0.04, 0.72), (0, 0.66), (-0.04, 0.72), (-0.16, 0.66)])], 1.0, cv2.LINE_AA)
    for sx in (-0.95, 0.95):
        cv2.fillPoly(hole, [poly(ellipse_pts(sx * 0.98, -0.05, 0.12, 0.3))], 0.45, cv2.LINE_AA)
    tw = 0.13
    for k in range(-3, 3):
        x0 = k * tw + 0.012
        for y0, y1 in ((my - 0.2, my - 0.02), (my + 0.02, my + 0.18)):
            cv2.fillPoly(bone, [poly([(x0, y0), (x0 + tw - 0.03, y0), (x0 + tw - 0.03, y1), (x0, y1)])], 0.98, cv2.LINE_AA)
    cv2.fillPoly(hole, [poly([(-0.42, my - 0.02), (0.42, my - 0.02), (0.42, my + 0.02), (-0.42, my + 0.02)])], 0.9, cv2.LINE_AA)
    s = max(1.0, w / 540)
    return cv2.GaussianBlur(bone, (0, 0), 1.0 * s), cv2.GaussianBlur(hole, (0, 0), 1.6 * s)


def main():
    ap = argparse.ArgumentParser()
    for k in ("video", "matte", "face", "out"):
        ap.add_argument(k)
    ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float, default=None)
    a = ap.parse_args()
    w, h, fps, _ = probe(a.video)
    face = Face(a.face, fps); s = max(1.0, w / 540)
    dots = (np.random.default_rng(7).random((h, w)) * 0.55 + 0.45).astype(np.float32)
    clahe = cv2.createCLAHE(3.0, (8, 8))
    wr = Writer(a.out, w, h, fps)
    for t, fr, m in frames_with_matte(a.video, a.matte, a.start, a.end):
        g = clahe.apply(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)).astype(np.float32) / 255.0
        e = np.clip(np.abs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), 1.2 * s), cv2.CV_32F, ksize=3)) * 6.0 * s, 0, 1)
        v = np.clip(((1.0 - g) * 0.62 + e * 0.9 + cv2.GaussianBlur(e, (0, 0), 3 * s) * 0.5) * dots * 1.2, 0, 1)
        bone, hole = skull(face, t, w, h)
        be = np.clip(np.abs(cv2.Laplacian(bone, cv2.CV_32F, ksize=3)) * 3 * s, 0, 1)
        v = np.clip(np.maximum(v * (1 - bone * 0.6), bone * (0.55 + 0.45 * dots)) + be * 0.6, 0, 1) * (1 - hole * 0.92)
        xr = np.dstack([v, v * 0.93, v * 0.58]) + np.dstack([e, e, e]) * 0.3          # BGR: cyan-white
        gl = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
        bg = np.dstack([0.20 + gl * 0.30, 0.13 + gl * 0.22, 0.08 + gl * 0.14])          # dark blue room
        mm = cv2.GaussianBlur(m, (0, 0), 1.5 * s)[..., None]
        halo = np.clip(cv2.GaussianBlur(m, (0, 0), 9 * s) - m, 0, 1)[..., None]
        out = np.clip(xr * mm + bg * (1 - mm) + halo * np.array([1.0, 0.85, 0.4]) * 0.6, 0, 1)
        wr.write(out * 255)
    wr.close(); print("wrote", a.out)


if __name__ == "__main__":
    main()
