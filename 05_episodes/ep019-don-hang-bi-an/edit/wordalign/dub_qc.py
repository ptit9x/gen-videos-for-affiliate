"""QC for ep018 sh010 take003 dubbed: Whisper, energy envelope, leak check."""
import subprocess
import numpy as np
from faster_whisper import WhisperModel

EP = "/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep018-don-hang-bi-an"
DUBBED = f"{EP}/generated/sh010-take003-dubbed.mp4"
NATIVE = f"{EP}/generated/sh010-take003.mp4"
ALIGNED = f"{EP}/edit/wordalign/sh010-aligned.wav"
TTS = "/home/hatch/workspace/colab-t4-test/ep018-dub-sh010/thaomy-ep018-sh010.wav"

model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base", device="cpu", compute_type="int8")
pcm16 = subprocess.run(["ffmpeg", "-v", "error", "-i", DUBBED, "-vn", "-ac", "1",
                        "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
audio16 = np.frombuffer(pcm16, dtype=np.int16).astype(np.float32) / 32768.0
print("DUBBED Whisper (unprompted):")
segs, _ = model.transcribe(audio16, language="vi", beam_size=5, word_timestamps=True)
for seg in segs:
    print(f" SEG {seg.start:.2f}-{seg.end:.2f}: {seg.text.strip()}")
    for w in seg.words:
        print(f"   {w.word} {w.start:.2f}-{w.end:.2f}")
print("DUBBED Whisper (prompted with the line):")
segs, _ = model.transcribe(audio16, language="vi", beam_size=5,
                           initial_prompt="Ủa? Mình có đặt gì đâu ta?")
for seg in segs:
    print(f" SEG {seg.start:.2f}-{seg.end:.2f}: {seg.text.strip()}")

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", DUBBED, "-vn", "-ac", "1",
                      "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(pcm, dtype=np.float32)
print("\nDUBBED energy 0.1s buckets:")
for i in range(0, 79):
    seg = a[i*4800:(i+1)*4800]
    if len(seg) == 0:
        break
    v = float(np.sqrt(np.mean(seg**2)))
    print(f"{i/10:.1f}s {v:.4f} " + "#" * int(min(40, v*400)))

nat = subprocess.run(["ffmpeg", "-v", "error", "-i", NATIVE, "-vn", "-ac", "2",
                      "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
n = np.frombuffer(nat, dtype=np.float32).reshape(-1, 2)
m = min(len(a), len(n[:, 0]))
for tag, ch in [("L", n[:, 0]), ("R", n[:, 1])]:
    x, y = a[:m], ch[:m]
    for (s, e) in [(1.55, 1.85), (2.30, 4.35)]:
        i0, i1 = int(s*48000), int(e*48000)
        xx, yy = x[i0:i1], y[i0:i1]
        xx = xx - xx.mean(); yy = yy - yy.mean()
        denom = np.sqrt((xx**2).sum() * (yy**2).sum())
        c = float((xx*yy).sum()/denom) if denom > 0 else 0.0
        print(f"corr dubbed-vs-native[{tag}] {s:.2f}-{e:.2f}s: {c:+.3f}")

al = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", ALIGNED, "-vn", "-ac", "1",
                                   "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout,
                   dtype=np.float32)
k = min(len(a), len(al))
xx, yy = a[:k]-a[:k].mean(), al[:k]-al[:k].mean()
print(f"corr dubbed-vs-alignedwav: {float((xx*yy).sum()/np.sqrt((xx**2).sum()*(yy**2).sum())):+.3f}")

def f0_median(path, t0, t1):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1-t0),
                        "-i", path, "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    seg = np.frombuffer(p, dtype=np.float32).astype(np.float64)
    f0s = []
    hop = 4800  # 0.1s
    for i in range(0, max(1, len(seg)-9600), hop):
        w = seg[i:i+9600]
        if len(w) < 9600 or np.sqrt(np.mean(w**2)) < 0.02:
            continue
        w = w - w.mean()
        ac = np.correlate(w, w, mode="full")[len(w)-1:]
        ac = ac / ac[0]
        lo, hi = int(48000/500), int(48000/50)
        lag = lo + int(np.argmax(ac[lo:hi]))
        if ac[lag] > 0.3:
            f0s.append(48000/lag)
    return float(np.median(f0s)) if f0s else None

print(f"F0 median dubbed P2 (2.3-4.35s): {f0_median(DUBBED, 2.3, 4.35)} Hz")
print(f"F0 median TTS P2 (1.38-3.02s): {f0_median(TTS, 1.38, 3.02)} Hz")
print(f"F0 median native P2 (2.3-4.35s): {f0_median(NATIVE, 2.3, 4.35)} Hz")
