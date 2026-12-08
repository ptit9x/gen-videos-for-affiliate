"""QC for ep018 sh040 segment audio: Whisper, energy envelope, F0 vs TTS."""
import subprocess
import numpy as np
from faster_whisper import WhisperModel

EP = "/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep018-don-hang-bi-an"
SEG = f"{EP}/edit/wordalign-sh040/sh040-segment-audio.wav"
TTS = "/home/hatch/workspace/colab-t4-test/ep018-dub-sh040/thaomy-ep018-sh040.wav"
LINE = "Khoan... không cho đổi trả là sao?"

model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base", device="cpu", compute_type="int8")
pcm16 = subprocess.run(["ffmpeg", "-v", "error", "-i", SEG, "-vn", "-ac", "1",
                        "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
audio16 = np.frombuffer(pcm16, dtype=np.int16).astype(np.float32) / 32768.0
print("SEGMENT Whisper (unprompted):")
segs, _ = model.transcribe(audio16, language="vi", beam_size=5, word_timestamps=True)
for seg in segs:
    print(f" SEG {seg.start:.2f}-{seg.end:.2f}: {seg.text.strip()}")
    for w in seg.words:
        print(f"   {w.word} {w.start:.2f}-{w.end:.2f}")
print("SEGMENT Whisper (prompted with the line):")
segs, _ = model.transcribe(audio16, language="vi", beam_size=5, initial_prompt=LINE)
for seg in segs:
    print(f" SEG {seg.start:.2f}-{seg.end:.2f}: {seg.text.strip()}")

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", SEG, "-vn", "-ac", "1",
                      "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(pcm, dtype=np.float32)
print("\nSEGMENT energy 0.05s buckets (rms > 0.005 only):")
for i in range(int(len(a) / 2400)):
    seg = a[i*2400:(i+1)*2400]
    v = float(np.sqrt(np.mean(seg**2)))
    if v > 0.005:
        print(f"{i*0.05:.2f}-{(i+1)*0.05:.2f}s rms={v:.4f}")
print(f"SEGMENT peak: {float(np.abs(a).max()):.4f}")

# corr segment voice window vs TTS slice (gain +4dB only, no atempo)
tts = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", TTS, "-vn", "-ac", "1",
                                    "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout,
                    dtype=np.float32)
sl = tts[int(0.05*48000):int(2.45*48000)] * 10**(4.0/20)
sg = a[int(0.35*48000):int(0.35*48000)+len(sl)]
k = min(len(sl), len(sg))
xx, yy = sl[:k]-sl[:k].mean(), sg[:k]-sg[:k].mean()
print(f"corr segment-vs-TTS-slice: {float((xx*yy).sum()/np.sqrt((xx**2).sum()*(yy**2).sum())):+.6f}")

def f0_median(path, t0, t1):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1-t0),
                        "-i", path, "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    seg = np.frombuffer(p, dtype=np.float32).astype(np.float64)
    f0s = []
    hop = 4800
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

print(f"F0 median segment line (0.40-2.76s): {f0_median(SEG, 0.40, 2.76)} Hz")
print(f"F0 median TTS line (0.10-2.41s): {f0_median(TTS, 0.10, 2.41)} Hz")
