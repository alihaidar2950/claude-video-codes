"""Helpers shared by the effects: the face frame from face.json, and simple geometry."""
import json

import numpy as np


class Face:
    def __init__(self, path, fps):
        self.f = json.loads(open(path).read()); self.fps = fps

    def at(self, t):
        return self.f[min(max(0, int(round(t * self.fps))), len(self.f) - 1)]

    def frame(self, t):
        """Local face frame: origin at the eye midpoint, unit = eye distance, x along the eye line, my = mouth depth."""
        f = self.at(t)
        re, le = np.array(f["re"]), np.array(f["le"])
        o = (re + le) / 2; ex = le - re; d = float(np.linalg.norm(ex)) or 1.0; ex = ex / d; ey = np.array([-ex[1], ex[0]])
        mouth = (np.array(f["rm"]) + np.array(f["lm"])) / 2
        return o, ex, ey, d, float(np.dot(mouth - o, ey) / d)


def to_img(pts, o, ex, ey, d):
    pts = np.asarray(pts, np.float32)
    return (o + (pts[:, :1] * ex + pts[:, 1:2] * ey) * d).astype(np.float32)


def ellipse_pts(cx, cy, rx, ry, n=48):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], 1)
