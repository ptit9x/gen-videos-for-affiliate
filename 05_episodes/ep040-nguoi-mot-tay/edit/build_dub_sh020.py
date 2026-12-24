#!/usr/bin/env python3
"""ep040 sh020 clone dub: voice Thao enrolled from sh040 take001 native
speech (0.30-5.00s, clean single line), pick whole take closest to
mouth window (onset 0.50s, native speech ends ~4.30s), mute native
fully, place clone onset at 0.50s on silent stem, verify per-channel
correlation vs native ~0, write generated/sh020-take001-dubbed.mp4."""
import json, pathlib, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep040-nguoi-mot-tay")
DUB = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep040-dub-sh020")
SR = 48000
ONSET = 0.50
TARGET_SPAN = 3.80  # native 0.50 -> 4.30

def read_f32(p, ac=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", str(ac),
                        "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, ac)

def speech_span(x):
    mono = x.mean(axis=1) if x.ndim == 2 else x
    n = SR // 100
    rms = np.array([np.sqrt(np.mean(mono[i:i+n] ** 2)) for i in range(0, len(mono) - n, n)])
    idx = np.where(rms > 0.02)[0]
    if len(idx) == 0:
        return 0.0, len(mono) / SR
    return idx[0] * 0.01, (idx[-1] + 1) * 0.01

def write_wav_f32(p, data):
    raw = np.clip(data, -1, 1).astype("<f4").tobytes()
    hdr = b"RIFF" + struct.pack("<I", 36 + len(raw)) + b"WAVE"
    hdr += b"fmt " + struct.pack("<IHHIIHH", 16, 3, 2, SR, SR * 8, 8, 32)
    hdr += b"data" + struct.pack("<I", len(raw))
    pathlib.Path(p).write_bytes(hdr + raw)
    assert pathlib.Path(p).read_bytes()[20:22] == struct.pack("<H", 3)

res = json.loads((DUB / "results.json").read_text())
cands = []
for r in res:
    if r["name"] != "sh020-whole":
        continue
    p = DUB / pathlib.Path(r["file"]).name
    x = read_f32(p)
    s0, s1 = speech_span(x)
    cands.append((abs((s1 - s0) - TARGET_SPAN), r["tag"], p, x, s0, s1))
    print(f"whole-{r['tag']}: dur {len(x)/SR:.2f}s speech {s0:.2f}-{s1:.2f} span {s1-s0:.2f}")
cands.sort(key=lambda c: c[0])
_, tag, p, x, s0, s1 = cands[0]
print(f"picked whole-{tag} span {s1-s0:.2f}s (target {TARGET_SPAN})")

src = EP / "generated" / "sh020-take001.mp4"
native = read_f32(src)
stem = np.zeros_like(native)
start = int((ONSET - s0) * SR)
seg = x[:len(stem) - start] if start >= 0 else x[-start:]
o = max(start, 0)
stem[o:o + len(seg)] += seg
n = int(0.005 * SR)
stem[o:o+n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]

corrs = []
for ch in range(2):
    a, b = stem[:, ch], native[:, ch]
    corr = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 0.0
    corrs.append(round(corr, 4))
    print(f"corr ch{ch} clone-stem vs native = {corr:.4f}")
    assert abs(corr) < 0.05, "native leak suspected"

work = EP / "edit" / "build-v2"; work.mkdir(parents=True, exist_ok=True)
wav = work / "sh020-dub-stem.wav"
write_wav_f32(wav, stem)
back = read_f32(wav)
print(f"wav readback max diff {float(np.max(np.abs(back - stem))):.6f}")
out = EP / "generated" / "sh020-take001-dubbed.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-i", str(wav),
                "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                "-shortest", str(out)], check=True)
print(f"dubbed -> {out} take whole-{tag} onset {ONSET}s speech {ONSET:.2f}-{ONSET + (s1-s0):.2f}s")
json.dump({"take": f"whole-{tag}", "onset": ONSET, "speech_end": round(ONSET + (s1 - s0), 2),
           "span": round(s1 - s0, 2), "corr": corrs,
           "sample": "sh040 take001 native 0.30-5.00s"},
          open(work / "dub-sh020.json", "w"))
