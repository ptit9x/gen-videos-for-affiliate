#!/usr/bin/env python3
"""ep036 sh010+sh030 ThaoMy clone dub: mute native, phrase-placed (numpy).
Onsets energy-verified 18/12: sh010 0.76, sh030 p1 0.80 / p2 2.80."""
import hashlib, json, pathlib, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep036-thuong-tet-hai-tram")
TAKES = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep036-dub")
WORK = EP / "edit" / "build-dub"
SR = 48000
PLAN = {
    "sh010": [("sh010-whole-e.wav", 0.76, 1.00)],
    "sh030": [("sh030-p1-a.wav", 0.80, 1.00), ("sh030-p2-a.wav", 2.80, 1.00)],
}

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd)); print(r.stderr[-2000:])
        raise SystemExit(1)
    return r

def read_f32(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1",
                        "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()

def write_wav_f32(p, data):
    import wave
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(4); w.setframerate(SR)
        w.writeframes(np.clip(data, -1, 1).astype(np.float32).tobytes())
    b = bytearray(pathlib.Path(p).read_bytes())
    b[20:22] = (3).to_bytes(2, "little")
    pathlib.Path(p).write_bytes(bytes(b))
    assert pathlib.Path(p).read_bytes()[20:22] == (3).to_bytes(2, "little")

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

WORK.mkdir(parents=True, exist_ok=True)
report = {}
for shot, phrases in PLAN.items():
    mix = np.zeros((8 * SR, 2), dtype=np.float32)
    placed = []
    for fname, onset, tempo in phrases:
        a = read_f32(TAKES / fname)
        n = int(0.02 * SR)
        env = np.array([np.sqrt(np.mean(a[i:i + n] ** 2))
                        for i in range(0, len(a) - n, n)])
        idx = np.where(env > 0.03)[0]
        s = max(0, idx.min() * n - int(0.03 * SR))
        e = min(len(a), (idx.max() + 1) * n + int(0.05 * SR))
        seg = a[s:e].copy()
        sp = seg[int(0.03 * SR):len(seg) - int(0.05 * SR)]
        rms = float(np.sqrt(np.mean(sp ** 2)))
        g = 0.11 / rms
        if np.max(np.abs(seg)) * g > 0.89:
            g = 0.89 / float(np.max(np.abs(seg)))
        seg *= g
        f = int(0.01 * SR)
        seg[:f] *= np.linspace(0, 1, f, dtype=np.float32)
        seg[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
        o = int(onset * SR) - int(0.03 * SR)
        mix[o:o + len(seg)] += seg[:, None]
        placed.append({"take": fname, "onset": onset, "atempo": tempo,
                       "speech_end": round(onset + (len(seg) - int(0.08 * SR)) / SR, 2),
                       "gain": round(g, 3)})
        print(f"{shot} {fname} onset {onset} tempo {tempo} "
              f"end {placed[-1]['speech_end']} gain x{g:.2f}")
    wav = WORK / f"{shot}-dubbed.wav"
    write_wav_f32(wav, mix)
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "stream=codec_name", "-of", "csv=p=0", str(wav)],
                           capture_output=True, text=True).stdout.strip()
    assert "pcm_s32le" not in probe, probe
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "2",
                          "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    rb = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)
    diff = float(np.max(np.abs(rb[:len(mix)] - mix)))
    corr_rb = float(np.corrcoef(rb[:, 0], mix[:, 0])[0, 1])
    assert diff < 0.01 and corr_rb > 0.999, (diff, corr_rb)
    out = EP / "generated" / f"{shot}-take001-dub.mp4"
    run(["ffmpeg", "-y", "-v", "error",
         "-i", str(EP / "generated" / f"{shot}-take001.mp4"),
         "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-t", "8.00", str(out)])
    orig = subprocess.run(["ffmpeg", "-v", "error", "-i",
                           str(EP / "generated" / f"{shot}-take001.mp4"),
                           "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                          capture_output=True, check=True).stdout
    orig = np.frombuffer(orig, dtype=np.float32).reshape(-1, 2)
    corrs = []
    for ch in range(2):
        x = mix[:len(orig), ch].astype(np.float64)
        y = orig[:, ch].astype(np.float64)
        corrs.append(round(float(np.corrcoef(x, y)[0, 1]), 4))
    report[shot] = {"phrases": placed, "corr_vs_native": corrs,
                    "wav_codec": probe, "readback_diff": diff,
                    "file": f"generated/{shot}-take001-dub.mp4",
                    "sha256": sha(out)}
    print(f"  -> {out.name} sha {sha(out)[:16]} corr_native {corrs} codec {probe}")

(WORK / "dub-report.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("report edit/build-dub/dub-report.json")
