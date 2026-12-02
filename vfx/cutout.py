"""/cutout: cut the speaker out of a talking-head clip.

Writes <out>/matte.mp4 (grey alpha, same size and frame count) and <out>/cutout.webm (VP9 with transparency).
Robust Video Matting draws the edge (hair, hands); MediaPipe's person mask gates it so the chair and the room
don't leak in. Pass --seams with cut times (seconds) if the clip is an edit, so RVM's memory resets at each cut.

    python -m vfx.cutout clip.mp4 out/ [--seams 2.5,5.0]
"""
import argparse
from pathlib import Path

import cv2
import numpy as np

from .vio import Writer, frames, model, probe


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("out")
    ap.add_argument("--seams", default="", help="comma-separated cut times in seconds")
    a = ap.parse_args()
    import mediapipe as mp
    import onnxruntime as ort
    from mediapipe.tasks.python import BaseOptions, vision

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    w, h, fps, _ = probe(a.video)
    seams = {round(float(s) * fps) for s in a.seams.split(",") if s.strip()}
    sess = ort.InferenceSession(str(model("rvm_mobilenetv3_fp32.onnx")), providers=["CPUExecutionProvider"])
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=str(model("selfie_multiclass_256x256.tflite"))), output_confidence_masks=True))
    ratio = np.array([0.25 if h >= 1280 else 0.4], np.float32)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41))
    blank = lambda: [np.zeros([1, 1, 1, 1], np.float32) for _ in range(4)]
    rec = blank()
    mw, cw = Writer(out / "matte.mp4", w, h, fps), Writer(out / "cutout.webm", w, h, fps, alpha=True)
    for k, (_, fr) in enumerate(frames(a.video)):
        if k in seams:
            rec = blank()
        rgb = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
        src = (rgb.astype(np.float32) / 255).transpose(2, 0, 1)[None]
        o = sess.run(None, {"src": src, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": ratio})
        rec = list(o[2:6]); alpha = o[1][0, 0]
        bg = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb.copy())).confidence_masks[0].numpy_view()
        person = (cv2.resize(bg, (w, h)) < 0.5).astype(np.uint8)
        gate = cv2.GaussianBlur(cv2.dilate(person, kernel).astype(np.float32), (0, 0), 9)
        m = np.clip(alpha * gate, 0, 1)
        mw.write(np.dstack([m * 255] * 3))
        cw.write(np.dstack([fr, m * 255]))
        if k % 100 == 0:
            print("frame", k, flush=True)
    mw.close(); cw.close()
    print("wrote", out / "matte.mp4", "and", out / "cutout.webm")


if __name__ == "__main__":
    main()
