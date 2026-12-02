"""/snap: on the finger snap, the speaker disintegrates into glowing dust (a burning ember edge sweeps across).

Output is a transparent WebM of the speaker over nothing: lay it over any background (the room, a void, a card).
--snap is the time of the snap (find it as the loudest click: `python -m vfx.silence clip.mp4 --clicks`).

    python -m vfx.snap clip.mp4 out/matte.mp4 out/snap.webm --start 18.9 --end 21.4 --snap 19.1 [--from-left]
"""
import argparse

import cv2
import numpy as np

from .vio import Writer, frames_with_matte, probe


def main():
    ap = argparse.ArgumentParser()
    for k in ("video", "matte", "out"):
        ap.add_argument(k)
    ap.add_argument("--start", type=float, required=True); ap.add_argument("--end", type=float, required=True)
    ap.add_argument("--snap", type=float, required=True)
    ap.add_argument("--from-right", action="store_true", help="sweep from screen right (default: from screen left)")
    a = ap.parse_args()
    w, h, fps, _ = probe(a.video)
    B = max(2, round(w / 270)); gh, gw = h // B, w // B; sc = w / 540
    r = np.random.default_rng(11)
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32)
    if a.from_right:
        xx = gw - 1 - xx
    noise = cv2.resize(r.random((gh // 10, gw // 10)).astype(np.float32), (gw, gh), interpolation=cv2.INTER_CUBIC)
    fine = cv2.resize(r.random((gh // 3, gw // 3)).astype(np.float32), (gw, gh), interpolation=cv2.INTER_LINEAR)
    rel = a.snap + 1.05 * (0.78 * xx / gw + 0.22 * (1 - yy / gh)) + (noise - 0.5) * 0.42 + (fine - 0.5) * 0.12
    ang = r.normal(-0.55, 0.45, (gh, gw))
    if a.from_right:
        ang = np.pi - ang
    spd = (90 + r.gamma(2.0, 45, (gh, gw))) * sc
    vx, vy = np.cos(ang) * spd, np.sin(ang) * spd
    life = 0.55 + r.random((gh, gw)) * 0.6
    phase = r.random((gh, gw)) * 6.28
    relf = cv2.resize(rel, (w, h), interpolation=cv2.INTER_LINEAR)

    def splat(img, al, px, py, col, aa):
        ok = (px >= 0) & (px < w - 1) & (py >= 0) & (py < h - 1)
        px, py, col, aa = px[ok], py[ok], col[ok], aa[ok]
        img[py, px] = np.maximum(img[py, px], col * aa[:, None]); al[py, px] = np.maximum(al[py, px], aa)

    frozen = None
    wr = Writer(a.out, w, h, fps, alpha=True)
    for t, fr, m in frames_with_matte(a.video, a.matte, a.start, a.end):
        fl = fr.astype(np.float32) / 255
        if t >= a.snap and frozen is None:
            frozen = (cv2.resize(fl, (gw, gh), interpolation=cv2.INTER_AREA), cv2.resize(m, (gw, gh), interpolation=cv2.INTER_AREA))
        d = relf - t
        intact = np.clip(d / 0.05, 0, 1) * m
        edge = np.exp(-((d - 0.03) / 0.05) ** 2) * (m > 0.3) * (t >= a.snap)
        img = fl * intact[..., None] + edge[..., None] * np.array([0.25, 0.65, 1.0]) * 1.1
        al = np.maximum(intact, np.clip(edge * 1.2, 0, 1))
        pimg = np.zeros((h, w, 3), np.float32); pal = np.zeros((h, w), np.float32)
        if frozen is not None:
            fc, fm = frozen
            age = t - rel
            ys, xs = np.nonzero((age > 0) & (age < life) & (fm > 0.4))
            if len(ys):
                ag = age[ys, xs]; k = ag / life[ys, xs]
                turb = 18 * sc * np.sin(phase[ys, xs] + ag * 7)
                gx = xs  # cells stay in screen coordinates; only the release order is mirrored
                px = gx * B + vx[ys, xs] * ag + 70 * sc * ag * ag * (-1 if a.from_right else 1) + turb
                py = ys * B + vy[ys, xs] * ag - 40 * sc * ag * ag + turb * 0.5
                warm = np.clip(1 - k * 2.2, 0, 1)[:, None]
                src = fc[ys, gx]
                col = src * (1 - 0.55 * warm) + np.array([0.3, 0.7, 1.0]) * 0.55 * warm
                col = col * (1 - 0.5 * k[:, None]) + np.array([0.55, 0.55, 0.58]) * 0.5 * k[:, None]
                fade = (1 - k) ** 1.3
                for st in (0.0, 0.35, 0.7):
                    splat(pimg, pal, (px - vx[ys, xs] * st / fps).astype(int), (py - vy[ys, xs] * st / fps).astype(int), col, fade * (1 - st * 0.6))
        pimg = cv2.GaussianBlur(pimg, (0, 0), 0.7 * sc); pal = np.clip(cv2.GaussianBlur(pal, (0, 0), 0.7 * sc) * 1.6, 0, 1)
        out = img * al[..., None] + (pimg + cv2.GaussianBlur(pimg, (0, 0), 3 * sc) * 0.6) * (1 - al[..., None])
        A = np.clip(np.maximum(al, pal), 0, 1)
        rgb = np.clip(out / np.maximum(A[..., None], 1e-3), 0, 1)
        wr.write(np.dstack([rgb * 255, A * 255]))
    wr.close(); print("wrote", a.out)


if __name__ == "__main__":
    main()
