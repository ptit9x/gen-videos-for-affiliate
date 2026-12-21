#!/usr/bin/env python3
"""Build ep032 master v1 (nocap): trim + crop + concat filter + audio mix.

Crop: source 720x1280. Sparkle sh060 core measured x561-643 y1112-1223,
Veo watermark bottom-right y~1240+. Uniform crop 582x1036 @x=69,y=0
(bottom 1036 clears sparkle top 1112 and watermark; crop centre x=360
= frame centre, face stays centred), lanczos upscale 1080x1920.
No inpaint/patch (Richard 12/12 crop-not-patch).

Audio: numpy placement (no adelay), per-shot gain to speech rms ~0.11,
Laugh Track 1 burst after sh060 twist line, loudnorm I=-15.5 TP=-1.0.
"""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep032-rua-bat-ra-mat")
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
CROP_X, CROP_W, CROP_H = 69, 582, 1036
FREEZE_S = 2.7
SR = 48000
# shot, src, trim_in, trim_out, speech (clip-local onset, end)
SEGMENTS = [
    ("sh010", "generated/sh010/sh010-take001-dubbed.mp4", 0.00, 5.40, (0.15, 5.10)),
    ("sh020", "generated/sh020/sh020-take001.mp4",        0.45, 4.75, (0.84, 4.40)),
    ("sh030", "generated/sh030/sh030-take001.mp4",        0.10, 5.00, (0.50, 4.66)),
    ("sh040", "generated/sh040/sh040-take001.mp4",        0.00, 5.30, (0.00, 5.02)),
    ("sh050", "generated/sh050/sh050-take002.mp4",        0.25, 6.45, (0.58, 6.10)),
    ("sh060", "generated/sh060/sh060-take001.mp4",        0.40, 6.30, (0.72, 5.64)),
    ("sh070", "generated/sh070/sh070-take001.mp4",        0.00, 5.00, (0.35, 4.66)),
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
    import wave
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(4); w.setframerate(SR)
        # IEEE float tag 3 patch after write (wave writes tag 1)
        w.writeframes(np.clip(data, -1, 1).astype(np.float32).tobytes())
    b = bytearray(pathlib.Path(p).read_bytes())
    b[20:22] = (3).to_bytes(2, "little")
    pathlib.Path(p).write_bytes(bytes(b))

WORK.mkdir(parents=True, exist_ok=True)
offsets, t = {}, 0.0
for shot, _s, a, b, _sp in SEGMENTS:
    offsets[shot] = round(t, 2); t += b - a
TOTAL = round(t + FREEZE_S, 2)
FRAMES = int(round(TOTAL * 30))
print(f"offsets {offsets} freeze@{t:.2f} total {TOTAL}s {FRAMES} frames")

print("=== STEP A: segments (trim + crop + lanczos upscale + fps30) ===")
seg_inputs = []
for shot, src, a, b, _sp in SEGMENTS:
    frames = int(round((b - a) * 30))
    out = WORK / f"seg-{shot}.mp4"
    if out.exists() and abs(float(probe(out)["format"]["duration"]) - (b - a)) < 0.05:
        print(f"  {shot}: cached", flush=True); seg_inputs.append(out); continue
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.2f}", "-i", str(EP / src),
         "-vf", f"crop={CROP_W}:{CROP_H}:{CROP_X}:0,"
                f"scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-frames:v", str(frames), "-an",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    print(f"  {shot}: {frames} frames {float(probe(out)['format']['duration']):.3f}s")
    seg_inputs.append(out)
last_png = WORK / "sh070-last.png"
run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.1",
     "-i", str(WORK / "seg-sh070.mp4"), "-frames:v", "1", str(last_png)])
freeze = WORK / "seg-freeze.mp4"
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30",
     "-i", str(last_png), "-frames:v", str(int(FREEZE_S * 30)), "-an",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(freeze)])
seg_inputs.append(freeze)

print("=== STEP A2: concat FILTER ===")
inputs = []
for p in seg_inputs:
    inputs += ["-i", str(p)]
fc = "".join(f"[{i}:v]" for i in range(len(seg_inputs))) + \
     f"concat=n={len(seg_inputs)}:v=1:a=0[v]"
cut = WORK / "cut.mp4"
run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", fc, "-map", "[v]", "-r", "30",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(cut)])
cut_dur = float(probe(cut)["format"]["duration"])
print(f"  cut.mp4 {cut_dur:.3f}s")
assert abs(cut_dur - TOTAL) < 0.05, (cut_dur, TOTAL)

print("=== STEP B: audio mix (numpy placement, gain balance) ===")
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
    # 10ms edge fades to avoid clicks at hard cuts
    n = int(0.01 * SR)
    seg[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    seg[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]
    o = int(offsets[shot] * SR)
    mix[o:o + len(seg)] += seg[:len(mix) - o]
    print(f"  {shot}: speech rms {rms:.3f} gain x{g:.2f} -> {rms*g:.3f}")

print("=== STEP C: laugh burst after sh060 twist ===")
# twist line ends master t = offset sh060 + (5.64-0.40); burst +0.05s
laugh_at = offsets["sh060"] + (5.64 - 0.40) + 0.05
laugh = read_f32(LAUGH1, ch=1)
burst = laugh[int(0.30 * SR):int(0.85 * SR)].copy()
burst[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR), dtype=np.float32)
burst[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR), dtype=np.float32)
# scale laugh peak to ~0.35 so it sits under dialogue level
burst *= 0.35 / max(1e-6, float(np.max(np.abs(burst))))
o = int(laugh_at * SR)
before = mix.copy()
mix[o:o + len(burst)] += burst[:, None]
# per-channel leak check: outside burst window both channels identical
mask = np.ones(len(mix), bool); mask[o:o + len(burst)] = False
assert float(np.max(np.abs(mix[mask] - before[mask]))) == 0.0
assert laugh_at + len(burst) / SR < offsets["sh070"], "laugh crosses sh070"
print(f"  laugh {laugh_at:.2f}-{laugh_at + len(burst)/SR:.2f}s "
      f"(sh070 starts {offsets['sh070']:.2f}) peak {float(np.max(np.abs(burst))):.3f}")
print(f"  mix peak {float(np.max(np.abs(mix))):.3f}")
mix_wav = WORK / "mix.wav"
write_wav_f32(mix_wav, mix)

print("=== STEP D: loudnorm 2-pass + mux nocap ===")
r = run(["ffmpeg", "-v", "info", "-i", str(mix_wav), "-af",
         "loudnorm=I=-15.5:TP=-1.0:LRA=11:print_format=json",
         "-f", "null", "-"], check=False)
m = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
print(f"  measured I={m['input_i']} TP={m['input_tp']} LRA={m['input_lra']}")
ln = (f"loudnorm=I=-15.5:TP=-1.0:LRA=11:measured_I={m['input_i']}"
      f":measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
nocap = EP / "edit" / "master-v1-nocap.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(cut), "-i", str(mix_wav),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-af", ln, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
     "-t", f"{TOTAL:.2f}", str(nocap)])
fp = probe(nocap)
print(f"  nocap {fp['format']['duration']}s sha {sha(nocap)[:16]} "
      f"{nocap.stat().st_size/1e6:.1f} MB")
r = run(["ffmpeg", "-v", "info", "-i", str(nocap), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
loud = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
print(f"  loudness I={loud['input_i']} LUFS TP={loud['input_tp']} LRA={loud['input_lra']}")

report = {
    "episode": "ep032", "version": "v1-nocap",
    "crop": {"x": CROP_X, "y": 0, "w": CROP_W, "h": CROP_H, "out": "1080x1920 lanczos"},
    "sparkle_measured": "sh060 core x561-643 y1112-1223 (720p); crop bottom 1036",
    "trims": {s: [a, b] for s, _p, a, b, _sp in SEGMENTS},
    "speech": {s: list(sp) for s, _p, _a, _b, sp in SEGMENTS},
    "offsets": offsets, "freeze_s": FREEZE_S,
    "freeze_start": round(TOTAL - FREEZE_S, 2),
    "total_s": TOTAL, "frames": FRAMES,
    "gains": gains, "laugh_at": round(laugh_at, 2),
    "loudness": loud, "sha256": sha(nocap),
}
(WORK / "build-report-v1.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("  report edit/build-v1/build-report-v1.json")
