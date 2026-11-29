#!/usr/bin/env python3
"""Word-level transcription with faster-whisper.
Usage: python3 transcribe.py audio.wav medium out.json [initial prompt]"""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8")
segs, info = m.transcribe(sys.argv[1], language="ms", word_timestamps=True, vad_filter=False, beam_size=5,
  initial_prompt=sys.argv[4] if len(sys.argv) > 4 else None)
out=[]
for s in segs:
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text}", flush=True)
    out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":w.word,"s":w.start,"e":w.end} for w in s.words]})
json.dump(out, open(sys.argv[3],"w"), ensure_ascii=False, indent=1)
