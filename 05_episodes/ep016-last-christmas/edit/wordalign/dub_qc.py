import numpy as np, subprocess
from faster_whisper import WhisperModel
EP = "/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep016-last-christmas"
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base", device="cpu", compute_type="int8")
# 16k mono wav of the dubbed audio for Whisper
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{EP}/generated/sh020-take001-dubbed.mp4","-vn","-ac","1","-ar","16000",f"{EP}/edit/wordalign/sh020-dubbed-16k.wav"],check=True)
audio16 = np.fromfile(f"{EP}/edit/wordalign/sh020-dubbed-16k.wav", dtype=np.int16).astype(np.float32) / 32768.0
segs, _ = model.transcribe(audio16, language="vi", beam_size=5, word_timestamps=True)
print("DUBBED Whisper (unprompted):")
for seg in segs:
    print(f" SEG {seg.start:.2f}-{seg.end:.2f}: {seg.text.strip()}")
    for w in seg.words:
        print(f"   {w.word} {w.start:.2f}-{w.end:.2f}")
pcm = subprocess.run(["ffmpeg","-v","error","-i",f"{EP}/generated/sh020-take001-dubbed.mp4","-vn","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout
a = np.frombuffer(pcm, dtype=np.float32)
print("\nDUBBED energy 0.1s buckets:")
for i in range(0, 80):
    seg = a[i*4800:(i+1)*4800]
    if len(seg)==0: break
    v = float(np.sqrt(np.mean(seg**2)))
    print(f"{i/10:.1f}s {v:.4f} " + "#" * int(min(40, v*400)))
# --- leak check: dubbed audio vs native audio (per-channel) ---
# dubbed is mono (1ch). Native is stereo. Correlate dubbed against each native
# channel over the phrase windows; a leaked native voice would correlate.
nat = subprocess.run(["ffmpeg","-v","error","-i",f"{EP}/generated/sh020-take001-1080p.mp4","-vn","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout
n = np.frombuffer(nat, dtype=np.float32).reshape(-1,2)
L, R = n[:,0], n[:,1]
m = min(len(a), len(L))
for tag, ch in [("L", L), ("R", R)]:
    x, y = a[:m], ch[:m]
    # windowed correlation in phrase windows only (1.4-2.1, 2.4-5.2)
    for (s,e) in [(1.4,2.1),(2.4,5.2)]:
        i0, i1 = int(s*48000), int(e*48000)
        xx, yy = x[i0:i1], y[i0:i1]
        xx = xx - xx.mean(); yy = yy - yy.mean()
        denom = np.sqrt((xx**2).sum() * (yy**2).sum())
        c = float((xx*yy).sum()/denom) if denom > 0 else 0.0
        print(f"corr dubbed-vs-native[{tag}] {s:.1f}-{e:.1f}s: {c:+.3f}")
# dubbed vs aligned wav (should be ~identical modulo AAC)
al = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{EP}/edit/wordalign/sh020-aligned.wav","-vn","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout, dtype=np.float32)
k = min(len(a), len(al))
xx, yy = a[:k]-a[:k].mean(), al[:k]-al[:k].mean()
print(f"corr dubbed-vs-alignedwav: {float((xx*yy).sum()/np.sqrt((xx**2).sum()*(yy**2).sum())):+.3f}")
