#!/usr/bin/env python3
"""ep037 sh060 ThaoMy clone dub: mute native entirely, whole-phrase
placement (numpy). Native mouth window energy+whisper 19/12: phrase1
onset ~0.42, speech end 4.84. Clone take whole-b speech 4.98s,
atempo 1.10 -> 4.53s, placed onset 0.42, ends ~4.95."""
import hashlib, json, pathlib, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep037-cuop-dep-trai")
TAKE = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep037-dub/sh060-whole-b.wav")
WORK = EP / "edit" / "build-dub"
SR = 48000
ONSET = 0.42
TEMPO = 1.10

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd)); print(r.stderr[-2000:])
        raise SystemExit(1)
    return r

def read_f32(p, ch=1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", str(ch),
                        "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch == 2 else d.copy()

def write_wav_f32(p, data):
    import struct
    raw = np.clip(data, -1, 1).astype("<f4").tobytes()
    hdr = b"RIFF" + struct.pack("<I", 36 + len(raw)) + b"WAVE"
    hdr += b"fmt " + struct.pack("<IHHIIHH", 16, 3, 2, SR, SR * 8, 8, 32)
    hdr += b"data" + struct.pack("<I", len(raw))
    pathlib.Path(p).write_bytes(hdr + raw)
    assert pathlib.Path(p).read_bytes()[20:22] == (3).to_bytes(2, "little")

WORK.mkdir(parents=True, exist_ok=True)
# tempo-adjust whole phrase via ffmpeg atempo, decode f32
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(TAKE),
                    "-af", f"atempo={TEMPO}", "-ac", "1", "-ar", str(SR),
                    "-f", "f32le", "-"], capture_output=True, check=True)
a = np.frombuffer(r.stdout, dtype=np.float32).copy()
n = int(0.02 * SR)
env = np.array([np.sqrt(np.mean(a[i:i + n] ** 2))
                for i in range(0, len(a) - n, n)])
idx = np.where(env > 0.03)[0]
s = max(0, idx.min() * n - int(0.03 * SR))
e = min(len(a), (idx.max() + 1) * n + int(0.08 * SR))
seg = a[s:e].copy()
sp = seg[int(0.03 * SR):len(seg) - int(0.08 * SR)]
rms = float(np.sqrt(np.mean(sp ** 2)))
g = 0.11 / rms
if np.max(np.abs(seg)) * g > 0.89:
    g = 0.89 / float(np.max(np.abs(seg)))
seg *= g
f = int(0.01 * SR)
seg[:f] *= np.linspace(0, 1, f, dtype=np.float32)
seg[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
mix = np.zeros((8 * SR, 2), dtype=np.float32)
o = int(ONSET * SR) - int(0.03 * SR)
mix[o:o + len(seg)] += seg[:, None]
speech_end = ONSET + (len(seg) - int(0.11 * SR)) / SR
print(f"sh060 whole-b atempo {TEMPO} onset {ONSET} speech_end {speech_end:.2f} gain x{g:.2f}")
wav = WORK / "sh060-dubbed.wav"
write_wav_f32(wav, mix)
probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_name", "-of", "csv=p=0", str(wav)],
                       capture_output=True, text=True).stdout.strip()
assert "pcm_s32le" not in probe, probe
rb = read_f32(wav, ch=2)
diff = float(np.max(np.abs(rb[:len(mix)] - mix)))
corr_rb = float(np.corrcoef(rb[:, 0], mix[:, 0])[0, 1])
assert diff < 0.01 and corr_rb > 0.999, (diff, corr_rb)
out = EP / "generated" / "sh060-take001-dub.mp4"
run(["ffmpeg", "-y", "-v", "error",
     "-i", str(EP / "generated" / "sh060-take001.mp4"),
     "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
     "-t", "8.00", str(out)])
orig = read_f32(EP / "generated" / "sh060-take001.mp4", ch=2)
corrs = []
for ch in range(2):
    x = mix[:len(orig), ch].astype(np.float64)
    y = orig[:, ch].astype(np.float64)
    corrs.append(round(float(np.corrcoef(x, y)[0, 1]), 4))
print(f"per-channel corr vs native (must be ~0, mute): {corrs}")
assert all(abs(c) < 0.2 for c in corrs)
report = {"shot": "sh060", "take": "sh060-whole-b.wav", "onset": ONSET,
          "atempo": TEMPO, "speech_end": round(speech_end, 2),
          "gain": round(g, 3), "corr_vs_native": corrs,
          "file": str(out),
          "sha256": hashlib.sha256(out.read_bytes()).hexdigest()}
(WORK / "dub-report.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=1))
