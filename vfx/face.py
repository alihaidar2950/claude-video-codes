"""/face-track: track the speaker's face on every frame (YuNet), smoothed, with continuity.

Writes a JSON list, one entry per frame: {box:[x,y,w,h], re:[x,y], le, nose, rm, lm} (right eye, left eye, nose,
mouth corners) in the clip's pixel coordinates. A sudden jump (a hand in front of the face) holds the last face.

    python -m vfx.face clip.mp4 out/face.json
"""
import json
import sys

import cv2
import numpy as np

from .vio import frames, model, probe


def main():
    video, out = sys.argv[1], sys.argv[2]
    w, h, _, _ = probe(video)
    det = cv2.FaceDetectorYN.create(str(model("face_detection_yunet_2023mar.onnx")), "", (w, h), 0.6, 0.3, 5000)
    jump = 0.085 * w
    raw, last = [], None
    ctr = lambda r: np.array([r[0] + r[2] / 2, r[1] + r[3] / 2])
    for _, fr in frames(video):
        _, faces = det.detect(fr)
        f = None
        if faces is not None and len(faces):
            f = max(faces, key=lambda r: r[2] * r[3]) if last is None else min(faces, key=lambda r: np.linalg.norm(ctr(r) - ctr(last)))
            if last is not None and np.linalg.norm(ctr(f) - ctr(last)) > jump:
                f = None
        if f is not None:
            last = f
        raw.append(None if last is None else last[:14].astype(float))
    first = next((r for r in raw if r is not None), None)
    if first is None:
        raise SystemExit("no face found")
    raw = [first if r is None else r for r in raw]
    arr = np.array(raw)
    k = np.ones(5) / 5  # light smoothing
    sm = np.stack([np.convolve(np.pad(arr[:, j], 2, mode="edge"), k, "valid") for j in range(arr.shape[1])], 1)
    out_l = [{"box": r[0:4].round(1).tolist(), "re": r[4:6].round(1).tolist(), "le": r[6:8].round(1).tolist(),
              "nose": r[8:10].round(1).tolist(), "rm": r[10:12].round(1).tolist(), "lm": r[12:14].round(1).tolist()} for r in sm]
    open(out, "w").write(json.dumps(out_l))
    print("frames", len(out_l), "->", out)


if __name__ == "__main__":
    main()
