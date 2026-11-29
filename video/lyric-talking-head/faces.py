#!/usr/bin/env python3
"""Detect faces 5x per second with OpenCV YuNet and write them as JSON for render.py.

Usage: python3 faces.py source.mp4 faces.json face_detection_yunet_2023mar.onnx
Model: https://huggingface.co/opencv/face_detection_yunet (MIT licence, OpenCV Zoo)
Output: [{"t": seconds, "f": [[x, y, w, h, score], ...]}, ...] in source pixels.
"""
import json
import sys

import cv2

cap = cv2.VideoCapture(sys.argv[1])
fps = cap.get(cv2.CAP_PROP_FPS)
sw, sh = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
scale = 960 / sw
det = cv2.FaceDetectorYN.create(sys.argv[3], "", (960, int(sh * scale)), 0.6, 0.3, 50)
out, i, step = [], 0, max(1, int(round(fps / 5)))
while cap.grab():
    if i % step == 0:
        _, frame = cap.retrieve()
        _, faces = det.detect(cv2.resize(frame, (960, int(sh * scale))))
        boxes = [] if faces is None else [
            [round(float(v) / scale) for v in r[:4]] + [round(float(r[-1]), 2)] for r in faces]
        out.append({"t": round(i / fps, 3), "f": boxes})
    i += 1
json.dump(out, open(sys.argv[2], "w"))
print(len(out), "samples")
