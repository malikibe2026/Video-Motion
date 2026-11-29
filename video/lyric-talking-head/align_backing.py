#!/usr/bin/env python3
"""Warp a backing track (karaoke) onto a free-tempo a cappella vocal.

The vocal keeps its timing (so lip sync in the video stays intact); the backing
track is time-stretched piecewise so that each lyric line of the karaoke starts
where the singer starts that line, and pitch-shifted to the singer's key.

Usage:
    python3 align_backing.py anchors.json karaoke.mp3 out.wav \
        --pitch -3.8 --duration 115.6 [--tail-ratio 1.15]

anchors.json: {"v": [video line onsets...], "k": [karaoke line onsets...],
               "v_end": last sung moment in the video}
Needs ffmpeg and the rubberband CLI (apt install rubberband-cli).
"""
import argparse
import json
import os
import subprocess
import tempfile

ap = argparse.ArgumentParser()
ap.add_argument("anchors")
ap.add_argument("karaoke")
ap.add_argument("out")
ap.add_argument("--pitch", type=float, default=0.0, help="semitones")
ap.add_argument("--duration", type=float, required=True, help="video length in seconds")
ap.add_argument("--tail-ratio", type=float, default=1.15, help="stretch of the last line")
a = ap.parse_args()

A = json.load(open(a.anchors))
v, k, v_end = A["v"], A["k"], A["v_end"]
sr = 44100
k0 = k[0] - v[0]                                   # 1:1 lead-in before the first line
k_end = k[-1] + (v_end - v[-1]) / a.tail_ratio
k1 = k_end + (a.duration - v_end)                  # 1:1 tail for the outro
pairs = [(0.0, k0)] + list(zip(v, k)) + [(v_end, k_end), (a.duration, k1)]

with tempfile.TemporaryDirectory() as tmp:
    seg = os.path.join(tmp, "seg.wav")
    tmap = os.path.join(tmp, "map.txt")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(k0), "-to", str(k1), "-i", a.karaoke,
                    "-ar", str(sr), "-ac", "2", seg], check=True)
    with open(tmap, "w") as f:
        for vt, kt in pairs:
            f.write(f"{int(round((kt - k0) * sr))} {int(round(vt * sr))}\n")
    subprocess.run(["rubberband", "-3", "-F", "-p", str(a.pitch), "-M", tmap,
                    "-D", str(a.duration), seg, a.out], check=True)
print("wrote", a.out)
