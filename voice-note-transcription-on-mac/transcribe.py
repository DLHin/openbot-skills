"""Local speech to text with a Whisper model in sherpa-onnx format.

Usage: transcribe.py --model-dir DIR [--lang auto|en|zh|...] FILE.wav...
Prints one line of text per file on stdout. Errors go to stderr.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import sherpa_onnx
import soundfile as sf


def find(folder, *patterns):
    for pattern in patterns:
        hits = sorted(folder.glob(pattern))
        if hits:
            return str(hits[0])
    sys.exit(f"Missing model file in {folder}: {' or '.join(patterns)}")


p = argparse.ArgumentParser()
p.add_argument("--model-dir", required=True, type=Path)
p.add_argument("--lang", default="auto")
p.add_argument("files", nargs="+")
a = p.parse_args()
d = a.model_dir.expanduser()

recognizer = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=find(d, "*encoder.int8.onnx", "*encoder.onnx"),
    decoder=find(d, "*decoder.int8.onnx", "*decoder.onnx"),
    tokens=find(d, "*tokens.txt"),
    language="" if a.lang == "auto" else a.lang,
    num_threads=3,
)

for name in a.files:
    audio, rate = sf.read(name, dtype="float32", always_2d=True)
    audio = np.ascontiguousarray(audio.mean(axis=1))
    parts = []
    size = 28 * rate  # Whisper reads at most 30 seconds at a time
    for i in range(0, len(audio), size):
        stream = recognizer.create_stream()
        stream.accept_waveform(rate, audio[i : i + size])
        recognizer.decode_stream(stream)
        parts.append(stream.result.text.strip())
    print(" ".join(parts), flush=True)
