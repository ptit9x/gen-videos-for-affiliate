#!/usr/bin/env python3
"""ep035 master v2 (nocap): v1 trims/crop + sh060 ThaoMy clone dub
(Richard 18/12: final shot also dubbed; sh050 native kept) +
0.30s crossfade between every pair of shots (Richard 18/12:
transitions too abrupt). Freeze joins sh060 hard (identical frame).
Speech spans checked clear of fade zones on both sides of every
join; audio crossfaded in numpy over the same overlap windows.
Laugh burst after sh050 twist, loudnorm I=-15.5."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep035-chi-noi-khong-lam")
WORK = EP / "edit" / "build-v2"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
CROP_X, CROP_W, CROP_H = 54, 612, 1088
FREEZE_S = 2.0
XFADE = 0.30
SR = 48000
# speech span sh060 = clone take whole-c placed 0.59, onset 0.65 end 4.59
SEGMENTS = [
    ("sh010", "generated/sh010-take003-dubbed.mp4", 0.45, 4.45, (0.90, 3.84)),
    ("sh020", "generated/sh020-take003-dubbed.mp4", 0.90, 4.35, (1.38, 3.68)),
    ("sh030", "generated/sh030-take003-dubbed.mp4", 0.10, 3.50, (0.45, 2.81)),
    ("sh040", "generated/sh040-take002-dubbed.mp4", 0.30, 3.85, (0.70, 3.20)),
    ("sh050", "generated/sh050-take003.mp4",        0.40, 4.85, (0.80, 3.90)),
    ("sh060", "generated/sh060-take001-dubbed.mp4", 0.25, 4.85, (0.65, 4.59)),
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
# offsets with crossfade overlap between consecutive shots
offsets, t = {}, 0.0
for i, (shot, _s, a, b, _sp) in enumerate(SEGMENTS):
    offsets[shot] = round(t, 2)
    t += (b - a) - (XFADE if i < len(SEGMENTS) - 1 else 0.0)
TOTAL = round(t + FREEZE_S, 2)
seg_frames = [int(round((b - a) * 30)) for _s, _p, a, b, _sp in SEGMENTS]
FRAMES = sum(seg_frames) - int(XFADE * 30) * (len(SEGMENTS) - 1) \
    + int(FREEZE_S * 30)
print(f"offsets {offsets} freeze@{t:.2f} total {TOTAL}s {FRAMES} frames")

# speech clear of fade zones?
for i, (shot, _s, a, b, (s0, s1)) in enumerate(SEGMENTS):
    if i > 0:
        assert s0 - a > XFADE, f"{shot} speech onset inside fade-in"
    if i < len(SEGMENTS) - 1:
        assert (b - a) - (s1 - a) > XFADE, f"{shot} speech end inside fade-out"
print("speech spans clear of all fade zones")

print("=== STEP A: segments ===")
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
last_png = WORK / "sh060-last.png"
run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.1",
     "-i", str(WORK / "seg-sh060.mp4"), "-frames:v", "1", str(last_png)])
freeze = WORK / "seg-freeze.mp4"
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30",
     "-i", str(last_png), "-frames:v", str(int(FREEZE_S * 30)), "-an",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(freeze)])

print("=== STEP A2: xfade chain 0.30s + freeze concat ===")
inputs = []
for p in seg_inputs + [freeze]:
    inputs += ["-i", str(p)]
# accumulated duration after joining k segments
acc = seg_frames[0] / 30
fc_parts = []
prev = "[0:v]"
for i in range(1, len(seg_inputs)):
    off = acc - XFADE
    label = f"[x{i}]"
    fc_parts.append(f"{prev}[{i}:v]xfade=transition=fade:"
                    f"duration={XFADE}:offset={off:.3f}{label}")
    acc = acc + seg_frames[i] / 30 - XFADE
    prev = label
fc_parts.append(f"{prev}[{len(seg_inputs)}:v]concat=n=2:v=1:a=0[v]")
fc = ";".join(fc_parts)
cut = WORK / "cut.mp4"
run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", fc, "-map", "[v]", "-r", "30",
     "-frames:v", str(FRAMES),
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(cut)])
cut_dur = float(probe(cut)["format"]["duration"])
print(f"  cut.mp4 {cut_dur:.3f}s expect {FRAMES/30:.3f}s")
assert abs(cut_dur - FRAMES / 30) < 0.05

print("=== STEP B: audio mix with crossfade windows ===")
mix = np.zeros((int(np.ceil(TOTAL * SR)), 2), dtype=np.float32)
gains = {}
for i, (shot, src, a, b, (s0, s1)) in enumerate(SEGMENTS):
    d = read_f32(EP / src)
    seg = d[int(a * SR):int(b * SR)].copy()
    sp = seg[int((s0 - a) * SR):int((s1 - a) * SR)]
    rms = float(np.sqrt(np.mean(sp ** 2)))
    g = 0.11 / rms if rms > 0 else 1.0
    gains[shot] = round(g, 3)
    seg *= g
    # micro fades at very start/end of whole master only via crossfade env
    env = np.ones(len(seg), dtype=np.float32)
    n = int(XFADE * SR)
    if i > 0:
        env[:n] *= np.linspace(0, 1, n, dtype=np.float32)
    if i < len(SEGMENTS) - 1:
        env[-n:] *= np.linspace(1, 0, n, dtype=np.float32)
    seg *= env[:, None]
    o = int(offsets[shot] * SR)
    mix[o:o + len(seg)] += seg[:len(mix) - o]
    print(f"  {shot}: speech rms {rms:.3f} gain x{g:.2f}")

print("=== STEP C: laugh burst after sh050 twist ===")
laugh_at = offsets["sh050"] + (3.90 - 0.40) + 0.08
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
assert laugh_at + len(burst) / SR < offsets["sh060"] + XFADE, "laugh into sh060 speech"
seg_l = mix[o:o + len(burst), 0] - before[o:o + len(burst), 0]
seg_r = mix[o:o + len(burst), 1] - before[o:o + len(burst), 1]
print(f"  laugh {laugh_at:.2f}-{laugh_at + len(burst)/SR:.2f}s "
      f"(sh060 starts {offsets['sh060']:.2f}) "
      f"L/R rms {float(np.sqrt(np.mean(seg_l**2))):.4f}/"
      f"{float(np.sqrt(np.mean(seg_r**2))):.4f}")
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
nocap = EP / "edit" / "master-v2-nocap.mp4"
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

transitions = []
shots = [s for s, *_ in SEGMENTS]
for i in range(len(shots) - 1):
    transitions.append({
        "join": f"{shots[i]}->{shots[i+1]}", "type": "crossfade",
        "duration_s": XFADE,
        "window_s": [round(offsets[shots[i+1]], 2),
                     round(offsets[shots[i+1]] + XFADE, 2)]})
transitions.append({"join": "sh060->freeze", "type": "hard cut (identical frame)",
                    "duration_s": 0.0})
report = {
    "episode": "ep035", "version": "v2-nocap",
    "crop": {"x": CROP_X, "y": 0, "w": CROP_W, "h": CROP_H,
             "out": "1080x1920 lanczos"},
    "trims": {s: [a, b] for s, _p, a, b, _sp in SEGMENTS},
    "speech": {s: list(sp) for s, _p, _a, _b, sp in SEGMENTS},
    "offsets": offsets, "freeze_s": FREEZE_S,
    "freeze_start": round(TOTAL - FREEZE_S, 2),
    "total_s": TOTAL, "frames": FRAMES,
    "transitions": transitions,
    "gains": gains, "laugh_at": round(laugh_at, 2),
    "loudness": loud, "sha256": sha(nocap),
}
(WORK / "build-report-v2.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("  report edit/build-v2/build-report-v2.json")
print(json.dumps({"offsets": offsets, "total": TOTAL, "frames": FRAMES,
                  "laugh_at": round(laugh_at, 2)}, indent=1))
