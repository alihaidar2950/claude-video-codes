"""/breakdown: a face wireframe scans down the speaker's face, then leader lines lock target rings on the eyes and
mouth. Output is a transparent overlay (WebM) to lay on top of the clip; the command adds the HUD labels.

    python -m vfx.breakdown clip.mp4 out/matte.mp4 out/face.json out/breakdown.webm --start 15.4 --end 18.0
"""
import argparse
import math

import cv2
import numpy as np

from .fxlib import Face, ellipse_pts, to_img
from .vio import Writer, frames_with_matte, probe


def template():
    pts = [ellipse_pts(0, 0.42, 1.0, 1.3, 36)]
    for sx in (-0.5, 0.5):
        pts += [ellipse_pts(sx, 0.0, 0.26, 0.13, 10), ellipse_pts(sx, -0.33, 0.3, 0.06, 6)]
    pts.append(np.array([[0, 0.1], [0, 0.3], [0, 0.5], [-0.14, 0.64], [0.14, 0.64], [0, 0.68]]))
    pts.append(ellipse_pts(0, 1.0, 0.42, 0.12, 12))
    rr, inner = np.random.default_rng(3), []
    while len(inner) < 70:
        x, y = rr.uniform(-0.95, 0.95), rr.uniform(-0.8, 1.6)
        if (x / 0.95) ** 2 + ((y - 0.42) / 1.25) ** 2 < 0.92:
            inner.append((x, y))
    pts = np.concatenate(pts + [np.array(inner)]).astype(np.float32)
    sub, sc = cv2.Subdiv2D((0, 0, 600, 600)), 100.0
    for p in pts:
        sub.insert((float(p[0] * sc + 300), float(p[1] * sc + 300)))
    tris = []
    for t in sub.getTriangleList():
        idx = [int(np.argmin(np.sum(((pts * sc + 300) - v) ** 2, 1))) for v in t.reshape(3, 2)]
        c = pts[idx].mean(0)
        if c[0] ** 2 + ((c[1] - 0.42) / 1.3) ** 2 <= 1.0:
            tris.append(idx)
    return pts, sorted({tuple(sorted((a, b))) for t in tris for a, b in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2]))})


def main():
    ap = argparse.ArgumentParser()
    for k in ("video", "matte", "face", "out"):
        ap.add_argument(k)
    ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float, default=None)
    a = ap.parse_args()
    w, h, fps, _ = probe(a.video)
    face, s = Face(a.face, fps), max(1, round(w / 540))
    pts, edges = template()
    anchors = [np.array([0.17 * w, 0.30 * h]), np.array([0.70 * w, 0.24 * h]), np.array([0.69 * w, 0.62 * h])]
    wr = Writer(a.out, w, h, fps, alpha=True)
    for t, fr, m in frames_with_matte(a.video, a.matte, a.start, a.end):
        u = t - a.start
        o, ex, ey, d, my = face.frame(t)
        q = pts.copy(); q[-(70 + 12):-70, 1] += my - 1.0
        ip = to_img(q, o, ex, ey, d)
        col = np.zeros((h, w, 3), np.float32); al = np.zeros((h, w), np.float32)
        reveal = o[1] - 1.2 * d + 2.9 * d * min(1.0, max(0.0, (u - 0.1) / 0.5))
        lay = np.zeros((h, w), np.uint8)
        for i, j in edges:
            if min(ip[i][1], ip[j][1]) < reveal:
                cv2.line(lay, tuple(np.round(ip[i]).astype(int)), tuple(np.round(ip[j]).astype(int)), 255, s, cv2.LINE_AA)
        lf = lay.astype(np.float32) / 255 * 0.55
        col += lf[..., None] * np.array([1.0, 0.95, 0.85]); al = np.maximum(al, lf)
        dots = np.zeros((h, w), np.uint8)
        for p in ip:
            if p[1] < reveal:
                cv2.circle(dots, tuple(np.round(p).astype(int)), 2 * s, 255, -1, cv2.LINE_AA)
        df = dots.astype(np.float32) / 255 * 0.9
        col = col * (1 - df[..., None]) + df[..., None] * np.array([1.0, 0.86, 0.5]); al = np.maximum(al, df)
        if u > 0.3:
            f = face.at(t)
            targets = [np.array(f["re"]), np.array(f["le"]), (np.array(f["rm"]) + np.array(f["lm"])) / 2]
            k = min(1.0, (u - 0.3) / 0.3)
            ln = np.zeros((h, w), np.uint8); rg = np.zeros((h, w), np.uint8)
            for an, tg in zip(anchors, targets):
                cv2.line(ln, tuple(np.round(an).astype(int)), tuple(np.round(an + (tg - an) * k).astype(int)), 255, 2 * s, cv2.LINE_AA)
                cv2.circle(rg, tuple(np.round(tg).astype(int)), int((10 + 3 * math.sin(t * 8)) * s), 255, 3 * s, cv2.LINE_AA)
            lnf = ln.astype(np.float32) / 255 * 0.9; rgf = rg.astype(np.float32) / 255 * (1.0 if k >= 1 else 0)
            col = col * (1 - lnf[..., None]) + lnf[..., None]; al = np.maximum(al, lnf)
            col = col * (1 - rgf[..., None]) + rgf[..., None] * np.array([0.17, 0.27, 0.89]); al = np.maximum(al, rgf)
        if 0.1 < u < 0.65:
            y = int(reveal)
            if 0 <= y < h:
                band = np.zeros((h, w), np.float32); band[max(0, y - 2 * s):y + 2 * s, :] = 1
                band = cv2.GaussianBlur(band, (0, 0), 4 * s) * 2.5 * (m > 0.2)
                col = col + band[..., None] * np.array([1.0, 0.9, 0.6]); al = np.maximum(al, np.clip(band, 0, 1))
        wr.write(np.dstack([np.clip(col, 0, 1) * 255, np.clip(al, 0, 1) * 255]))
    wr.close(); print("wrote", a.out)


if __name__ == "__main__":
    main()
