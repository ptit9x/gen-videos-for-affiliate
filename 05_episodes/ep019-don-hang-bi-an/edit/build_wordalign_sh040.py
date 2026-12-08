"""Wordalign dub for ep018 sh040 (paper shot) — master v2 change 1.

Method (proven ep008-ep018, Richard-approved; adapted from ep018
build_wordalign_sh010.py):
- sh040 is a SILENT STILL in master v1: there is NO native speech onset to
  measure and NO native voice to mute. The clone goes over silence, dry.
- Line: "Khoan... không cho đổi trả là sao?" (7 words, verbatim).
  TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep018-dub-sh040 (created, used, stopped — slot
  freed): /home/hatch/workspace/colab-t4-test/ep018-dub-sh040/thaomy-ep018-sh040.wav
  (2.88s, 48kHz mono). Ellipsis kept as written; no fallback needed.
- TTS structure (energy envelope, 48kHz, 0.05s buckets):
  leading silence 0.00-0.10, "Khoan..." 0.10-0.45, hesitation pause
  0.50-1.00 (the "..." is a real ~0.5s pause, rms 0.004-0.016),
  "không cho đổi trả là sao?" 1.00-2.40, trailing silence 2.45-2.88.
  First |x|>0.02 at 0.104s, last at 2.410s -> speech span 2.31s.
- Placement: trim TTS 0.05-2.45 (2.40s, keeps 0.05s lead pad + the full
  trailing decay), place at 0.35s in a 4.0s segment -> speech onset
  ~0.40s, speech end ~2.76s, trailing beat ~1.24s. Fits with room:
  0.40 + 2.40 = 2.80s < 3.8s, so NO atempo needed (natural speed kept).
- Gain +4dB on the clone (same as sh010/sh020); raw TTS peak 0.5890 ->
  placed peak ~0.93, checked < 0.99.
- Output: edit/wordalign-sh040/sh040-segment-audio.wav — 48kHz STEREO,
  exactly 4.0s, voice only in the line window, silence elsewhere.
  The rebuild agent uses this file as the sh040 segment's audio track.
  Placed sample-accurately with numpy (no adelay).
"""
import hashlib
import pathlib
import subprocess
import wave

import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep018-don-hang-bi-an")
EDIT = EP / "edit"
WORK = EDIT / "wordalign-sh040"
WORK.mkdir(parents=True, exist_ok=True)
TTS = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep018-dub-sh040/thaomy-ep018-sh040.wav")
OUT = WORK / "sh040-segment-audio.wav"
SR = 48000
DUR = 4.0  # sh040 segment duration in master v2
GAIN = 10 ** (4.0 / 20)  # +4dB, same as sh010/sh020

# TTS slice to keep (s) and placement offset (s) in the segment
TS, TE = 0.05, 2.45   # trimmed TTS: lead pad + full line + trailing decay
OFFSET = 0.35         # -> speech onset ~0.40s, speech end ~2.76s


def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd))
        print(r.stderr[-3000:])
        raise SystemExit(1)
    return r


def read_wav_f32(path):
    return np.frombuffer(subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR),
         "-f", "f32le", "-"], capture_output=True, check=True).stdout, dtype=np.float32)


def write_wav_s16_stereo(path, data_stereo):
    # data_stereo: (N, 2) float32 in [-1, 1]
    w = wave.open(str(path), "wb")
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(data_stereo, -1, 1) * 32767).astype(np.int16).tobytes())
    w.close()


assert TTS.exists(), f"missing TTS wav {TTS}"
tts = read_wav_f32(TTS)
print(f"TTS: {len(tts)/SR:.2f}s peak={float(np.abs(tts).max()):.4f}")
s0, s1 = int(round(TS * SR)), int(round(TE * SR))
slice_ = tts[s0:s1] * GAIN
print(f"TTS slice {TS:.2f}-{TE:.2f}s ({len(slice_)/SR:.2f}s) placed at {OFFSET:.2f}s, gain +4dB")

full = np.zeros(int(DUR * SR), dtype=np.float32)
o0 = int(round(OFFSET * SR))
full[o0:o0 + len(slice_)] += slice_
peak = float(np.abs(full).max())
print(f"segment: {len(full)/SR:.2f}s mono peak={peak:.3f} (gain +4dB applied)")
assert peak < 0.99, "segment clips"

# Envelope check: sound only in the line window
buckets = np.array([float(np.sqrt(np.mean(full[i*4800:(i+1)*4800] ** 2)))
                    for i in range(int(len(full) / 4800))])
for i, b in enumerate(buckets):
    t = i / 10
    inside = 0.30 <= t < 2.85
    if not inside and b > 0.005:
        print(f"WARNING: energy {b:.4f} outside line window at {t:.1f}s")
print("outside-window energy max:",
      max([b for i, b in enumerate(buckets) if not (0.30 <= i / 10 < 2.85)], default=0.0))
print("inside-window energy:",
      " ".join(f"{i/10:.1f}s={b:.3f}" for i, b in enumerate(buckets) if 0.30 <= i / 10 < 2.85))

stereo = np.column_stack([full, full])
write_wav_s16_stereo(OUT, stereo)
print(f"SEGMENT: {OUT}")
print(f"  sha256: {hashlib.sha256(OUT.read_bytes()).hexdigest()}")
(EDIT / "wordalign-sh040-report.md").write_text(
    "# ep018 sh040 (paper shot) wordalign dub — build report\n\n"
    f"Line: \"Khoan... không cho đổi trả là sao?\" (7 words, verbatim)\n"
    f"TTS: {TTS} (2.88s, 48kHz mono; VieNeu v3 Turbo, clone ThaoMyVeo, "
    "session ep018-dub-sh040)\n"
    f"TTS structure (energy envelope, 0.05s buckets): leading silence 0.00-0.10s, "
    "\"Khoan...\" 0.10-0.45s, hesitation pause 0.50-1.00s, "
    "\"không cho đổi trả là sao?\" 1.00-2.40s, trailing silence 2.45-2.88s. "
    "First |x|>0.02 at 0.104s, last at 2.410s (speech span 2.31s).\n"
    f"Placement: TTS slice {TS:.2f}-{TE:.2f}s ({TE-TS:.2f}s) at offset {OFFSET:.2f}s "
    f"in a {DUR:.1f}s segment -> speech onset ~0.40s, speech end ~2.76s, "
    "trailing beat ~1.24s. No atempo (0.40 + 2.40 = 2.80s < 3.8s). Gain +4dB.\n"
    f"Output: {OUT}\n"
    f"  48kHz stereo, exactly {DUR:.1f}s, peak {peak:.3f} (< 0.99).\n"
    "Mix: dry clone over silence — sh040 is a silent still, no native voice to mute.\n"
    "No lip-sync (off-screen voice, nobody on screen). "
    "Onset verified by energy envelope, not Whisper.\n")
print("WORDALIGN SH040 DONE")
