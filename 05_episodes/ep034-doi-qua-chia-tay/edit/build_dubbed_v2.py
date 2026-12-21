#!/usr/bin/env python3
"""ep034 sh065 Bao clone dub v2: mute native, phrase-placed clone (numpy).
Ref bao-voice-sh050-netflix.wav (ep019 sh050). Native mouth window
2.20-5.30 (energy + whisper 16/12); p1 onset 2.20, p2 onset 3.40."""
import hashlib, json, pathlib, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep034-doi-qua-chia-tay")
TAKES = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep034-dub-bao")
WORK = EP / "edit" / "build-v2"
SR = 48000
# shot: [(take file, onset s, atempo)]
PLAN = {
    "sh065": [("sh065-p1-b.wav", 2.20, 1.00), ("sh065-p2-e.wav", 3.40, 1.00)],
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

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

WORK.mkdir(parents=True, exist_ok=True)
report = {}
for shot, phrases in PLAN.items():
    mix = np.zeros((8 * SR, 2), dtype=np.float32)
    placed = []
    for fname, onset, tempo in phrases:
        src = TAKES / fname
        if tempo != 1.0:
            tmp = WORK / f"tmp-{fname}"
            run(["ffmpeg", "-y", "-v", "error", "-i", str(src),
                 "-af", f"atempo={tempo}", "-ar", str(SR), str(tmp)])
            src = tmp
        a = read_f32(src)
        # trim silence head/tail (keep 30ms pad), no word-tail cut
        n = int(0.02 * SR)
        env = np.array([np.sqrt(np.mean(a[i:i + n] ** 2))
                        for i in range(0, len(a) - n, n)])
        idx = np.where(env > 0.03)[0]
        s = max(0, idx.min() * n - int(0.03 * SR))
        e = min(len(a), (idx.max() + 1) * n + int(0.05 * SR))
        seg = a[s:e].copy()
        # speech RMS -> 0.11, peak cap 0.89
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
    # verify read-back (stereo; mono downmix would sum channels)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "2",
                          "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    rb = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2)
    assert abs(float(np.max(np.abs(rb))) - float(np.max(np.abs(mix)))) < 0.01
    assert float(np.corrcoef(rb[:, 0], mix[:, 0])[0, 1]) > 0.999
    out = EP / "generated" / f"{shot}-take001-dubbed.mp4"
    run(["ffmpeg", "-y", "-v", "error",
         "-i", str(EP / "generated" / f"{shot}-take001.mp4"),
         "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-t", "8.00", str(out)])
    # native-leak check: per-channel correlation vs original audio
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
                    "file": f"generated/{shot}-take001-dubbed.mp4",
                    "sha256": sha(out)}
    print(f"  -> {out.name} sha {sha(out)[:16]} corr {corrs}")

(WORK / "dub-report-v2.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("report edit/build-v2/dub-report-v2.json")
