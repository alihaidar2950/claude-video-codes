"""Download the three open models the codes use into ./models (about 31 MB). Run once:  python -m vfx.models

- Robust Video Matting, MobileNetV3 (ONNX): the person cut-out edge.   GPL-3.0, PeterL1n/RobustVideoMatting
- MediaPipe selfie multiclass segmenter: drops the chair/background.   Apache-2.0, Google
- YuNet face detector (ONNX): face box, eyes, nose, mouth corners.     MIT, opencv/opencv_zoo
"""
import urllib.request

from .vio import MODELS

FILES = {
    "rvm_mobilenetv3_fp32.onnx": "https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx",
    "selfie_multiclass_256x256.tflite": "https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite",
    "face_detection_yunet_2023mar.onnx": "https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx",
}

if __name__ == "__main__":
    MODELS.mkdir(exist_ok=True)
    for name, url in FILES.items():
        dst = MODELS / name
        if dst.exists():
            print("have", name); continue
        print("downloading", name)
        urllib.request.urlretrieve(url, dst)
    print("models ready in", MODELS)
