#!/usr/bin/env python3
"""ep036 master v1 (nocap): hard cuts, crop 612x1088 x54 (removes AI
star + Veo text bottom-right), scale 1080x1920, per-shot gain to
speech RMS 0.11, Laugh Track 1 burst right after sh060 punchline,
loudnorm I=-15.5. Richard approved 7 clips + sh010/sh030 clone dubs
18/12; native kept sh020/040/050/060/070. Speech spans verified by
48kHz energy buckets 18/12."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep036-thuong-tet-hai-tram")
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
CROP_X, CROP_W, CROP_H = 54, 612, 1088
FREEZE_S = 2.0
SR = 48000
# (shot, src, trim_in, trim_out, speech_span_in_source)
SEGMENTS = [
    ("sh010", "generated/sh010-take001-dub.mp4", 0.30, 5.95, (0.76, 5.42)),
    ("sh020", "generated/sh020-take001.mp4",     0.30, 5.65, (0.70, 5.20)),
    ("sh030", "generated/sh030-take001-dub.mp4", 0.35, 6.55, (0.80, 6.10)),
    ("sh040", "generated/sh040-take001.mp4",     1.50, 6.95, (2.60, 6.50)),
    ("sh050", "generated/sh050-take001.mp4",     0.30, 4.75, (0.70, 4.30)),
    ("sh060", "generated/sh060-take001.mp4",     0.30, 4.25, (0.70, 3.80)),
    ("sh070", "generated/sh070-take001.mp4",     0.15, 5.45, (0.60, 5.00)),
]

def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd)); print(r.stderr[-3000:])
        raise SystemExit(1)
    return r

def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def read_f32(p, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", str(ch),
                        "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch == 2 else d

def write_wav_f32(p, data):
    import struct
    raw = np.clip(data, -1, 1).astype("<f4").tobytes()
    hdr = b"RIFF" + struct.pack("<I", 36 + len(raw)) + b"WAVE"
    hdr += b"fmt " + struct.pack("<IHHIIHH", 16, 3, 2, SR, SR * 8, 8, 32)
    hdr += b"data" + struct.pack("<I", len(raw))
    pathlib.Path(p).write_bytes(hdr + raw)

WORK.mkdir(parents=True, exist_ok=True)
offsets, t = {}, 0.0
for shot, _s, a, b, _sp in SEGMENTS:
    offsets[shot] = round(t, 2)
    t += (b - a)
TOTAL = round(t + FREEZE_S, 2)
seg_frames = [int(round((b - a) * 30)) for _s, _p, a, b, _sp in SEGMENTS]
FRAMES = sum(seg_frames) + int(FREEZE_S * 30)
print(f"offsets {offsets} freeze@{t:.2f} total {TOTAL}s {FRAMES} frames")

print("=== STEP A: segments (hard cut) ===")
seg_inputs = []
for (shot, src, a, b, _sp), frames in zip(SEGMENTS, seg_frames):
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.2f}",
         "-i", str(EP / src),
         "-vf", f"crop={CROP_W}:{CROP_H}:{CROP_X}:0,"
                f"scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-frames:v", str(frames), "-an",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    print(f"  {shot}: {frames} frames")
    seg_inputs.append(out)
last_png = WORK / "sh070-last.png"
run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.1",
     "-i", str(WORK / "seg-sh070.mp4"), "-frames:v", "1", str(last_png)])
freeze = WORK / "seg-freeze.mp4"
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30",
     "-i", str(last_png), "-frames:v", str(int(FREEZE_S * 30)), "-an",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(freeze)])

inputs = []
for p in seg_inputs + [freeze]:
    inputs += ["-i", str(p)]
fc = ("".join(f"[{i}:v]" for i in range(len(seg_inputs) + 1))
      + f"concat=n={len(seg_inputs) + 1}:v=1:a=0[v]")
cut = WORK / "cut.mp4"
run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", fc, "-map", "[v]", "-r", "30",
     "-frames:v", str(FRAMES),
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(cut)])
cut_dur = float(probe(cut)["format"]["duration"])
print(f"  cut.mp4 {cut_dur:.3f}s expect {FRAMES/30:.3f}s")
assert abs(cut_dur - FRAMES / 30) < 0.05

print("=== STEP B: audio mix (numpy placement, per-shot gain) ===")
mix = np.zeros((int(np.ceil(TOTAL * SR)), 2), dtype=np.float32)
gains = {}
for shot, src, a, b, (s0, s1) in SEGMENTS:
    d = read_f32(EP / src)
    seg = d[int(a * SR):int(b * SR)].copy()
    sp = seg[int((s0 - a) * SR):int((s1 - a) * SR)]
    rms = float(np.sqrt(np.mean(sp ** 2)))
    g = 0.11 / rms if rms > 0 else 1.0
    gains[shot] = round(g, 3)
    seg *= g
    # 30ms micro fades at segment edges to avoid clicks on hard cuts
    n = int(0.03 * SR)
    seg[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    seg[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]
    o = int(offsets[shot] * SR)
    mix[o:o + len(seg)] += seg[:len(mix) - o]
    print(f"  {shot}: speech rms {rms:.3f} gain x{g:.2f}")

print("=== STEP C: laugh burst after sh060 punchline ===")
laugh_at = offsets["sh060"] + (3.80 - 0.30) + 0.08
laugh = read_f32(LAUGH1, ch=1)
burst = laugh[int(0.30 * SR):int(0.85 * SR)].copy()
burst[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR), dtype=np.float32)
burst[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR), dtype=np.float32)
burst *= 0.35 / max(1e-6, float(np.max(np.abs(burst))))
o = int(laugh_at * SR)
before = mix.copy()
mix[o:o + len(burst)] += burst[:, None]
mask = np.ones(len(mix), bool); mask[o:o + len(burst)] = False
assert float(np.max(np.abs(mix[mask] - before[mask]))) == 0.0
# laugh must end before sh070 speech onset in master timeline
sh070_speech = offsets["sh070"] + (0.60 - 0.15)
assert laugh_at + len(burst) / SR < sh070_speech, "laugh covers sh070 speech"
seg_l = mix[o:o + len(burst), 0] - before[o:o + len(burst), 0]
seg_r = mix[o:o + len(burst), 1] - before[o:o + len(burst), 1]
corr = float(np.corrcoef(seg_l, seg_r)[0, 1])
print(f"  laugh {laugh_at:.2f}-{laugh_at + len(burst)/SR:.2f}s "
      f"(sh070 speech {sh070_speech:.2f}) L/R rms "
      f"{float(np.sqrt(np.mean(seg_l**2))):.4f}/"
      f"{float(np.sqrt(np.mean(seg_r**2))):.4f} corr {corr:.3f}")
print(f"  mix peak {float(np.max(np.abs(mix))):.3f}")
mix_wav = WORK / "mix.wav"
write_wav_f32(mix_wav, mix)

print("=== STEP D: loudnorm 2-pass + mux nocap ===")
r = run(["ffmpeg", "-v", "info", "-i", str(mix_wav), "-af",
         "loudnorm=I=-15.5:TP=-1.0:LRA=11:print_format=json",
         "-f", "null", "-"], check=False)
m = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
ln = (f"loudnorm=I=-15.5:TP=-1.0:LRA=11:measured_I={m['input_i']}"
      f":measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
nocap = EP / "edit" / "master-v1-nocap.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(cut), "-i", str(mix_wav),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-af", ln, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
     "-t", f"{FRAMES / 30:.3f}", str(nocap)])
fp = probe(nocap)
print(f"  nocap {fp['format']['duration']}s sha {sha(nocap)[:16]}")
r = run(["ffmpeg", "-v", "info", "-i", str(nocap), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
loud = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
print(f"  loudness I={loud['input_i']} LUFS TP={loud['input_tp']}")

report = {
    "episode": "ep036", "version": "v1-nocap",
    "crop": {"x": CROP_X, "y": 0, "w": CROP_W, "h": CROP_H,
             "out": "1080x1920 lanczos"},
    "trims": {s: [a, b] for s, _p, a, b, _sp in SEGMENTS},
    "speech": {s: list(sp) for s, _p, _a, _b, sp in SEGMENTS},
    "offsets": offsets, "freeze_s": FREEZE_S,
    "freeze_start": round(TOTAL - FREEZE_S, 2),
    "total_s": TOTAL, "frames": FRAMES,
    "transitions": "hard cuts",
    "gains": gains, "laugh_at": round(laugh_at, 2),
    "loudness": loud, "sha256": sha(nocap),
}
(WORK / "build-report-v1.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("  report edit/build-v1/build-report-v1.json")
print(json.dumps({"offsets": offsets, "total": TOTAL, "frames": FRAMES,
                  "laugh_at": round(laugh_at, 2)}, indent=1))
