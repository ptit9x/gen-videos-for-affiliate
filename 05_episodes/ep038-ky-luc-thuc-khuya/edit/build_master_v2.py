#!/usr/bin/env python3
"""ep038 master v2 nocap: 7 approved shots, hard cuts, crop bottom AI
star/Veo text (85% height window), duplicate-frame cover crops
(sh020 110% centered per Richard 21/12 22:25, sh050 105% right),
720p upscale lanczos, per-shot gain, notification SFX at sh050 start,
2.5s freeze after sh060, loudnorm I=-13.5.
v2 also: Laugh Track 1 (LittleRainySeasons CC BY) after Bao line sh055,
sh055 tail extended to 6.80s so laugh does not overlap sh060 question."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep038-ky-luc-thuc-khuya")
WORK = EP / "edit" / "build-v2"
FREEZE_S = 2.5
SR = 48000
# shot, src, trim_in, trim_out, speech_span_source, crop720 (x,w,h) 720x1280 equiv
SEGMENTS = [
    ("sh010", "generated/sh010-take001.mp4",        0.30, 5.70, (0.75, 5.25), (54, 612, 1088)),
    ("sh020", "generated/sh020-take002-dubbed.mp4", 0.30, 5.00, (0.30, 4.50), (82, 556, 989)),
    ("sh030", "generated/sh030-take001-dubbed.mp4", 0.20, 5.70, (0.50, 5.25), (54, 612, 1088)),
    ("sh040", "generated/sh040-take001-dubbed.mp4", 0.20, 6.50, (0.50, 4.75), (54, 612, 1088)),
    ("sh050", "generated/sh050-take002.mp4",        0.20, 6.40, (0.20, 6.00), (90, 583, 1036)),
    ("sh055", "generated/sh055-take001-dubbed.mp4", 0.00, 6.80, (0.10, 4.50), (54, 612, 1088)),
    ("sh060", "generated/sh060-take001.mp4",        0.50, 5.40, (0.75, 4.75), (54, 612, 1088)),
]

def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd)); print(r.stderr[-3000:])
        raise SystemExit(1)
    return r

def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def read_f32(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2",
                        "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2)

def write_wav_f32(p, data):
    import struct
    raw = np.clip(data, -1, 1).astype("<f4").tobytes()
    hdr = b"RIFF" + struct.pack("<I", 36 + len(raw)) + b"WAVE"
    hdr += b"fmt " + struct.pack("<IHHIIHH", 16, 3, 2, SR, SR * 8, 8, 32)
    hdr += b"data" + struct.pack("<I", len(raw))
    pathlib.Path(p).write_bytes(hdr + raw)

WORK.mkdir(parents=True, exist_ok=True)
offsets, t = {}, 0.0
for shot, _s, a, b, _sp, _c in SEGMENTS:
    offsets[shot] = round(t, 2); t += (b - a)
TOTAL = round(t + FREEZE_S, 2)
seg_frames = [int(round((b - a) * 30)) for _s, _p, a, b, _sp, _c in SEGMENTS]
FRAMES = sum(seg_frames) + int(FREEZE_S * 30)
print(f"offsets {offsets} freeze@{t:.2f} total {TOTAL}s {FRAMES} frames")

print("=== STEP A: segments ===")
seg_inputs = []
for (shot, src, a, b, _sp, (cx, cw, ch)), frames in zip(SEGMENTS, seg_frames):
    info = probe(EP / src)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    k = vs["width"] / 720.0
    x, w, h = int(round(cx * k)) // 2 * 2, int(round(cw * k)) // 2 * 2, int(round(ch * k)) // 2 * 2
    out = WORK / f"seg-{shot}.mp4"
    if out.exists() and shot != "sh055":
        print(f"  {shot}: reuse {out.name}")
        seg_inputs.append(out); continue
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.2f}", "-i", str(EP / src),
         "-vf", f"crop={w}:{h}:{x}:0,scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-frames:v", str(frames), "-an",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    print(f"  {shot}: src {vs['width']}x{vs['height']} crop {w}x{h}@{x} {frames} frames")
    seg_inputs.append(out)
last_png = WORK / "sh060-last.png"
run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.1",
     "-i", str(WORK / "seg-sh060.mp4"), "-frames:v", "1", str(last_png)])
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

print("=== STEP B: audio mix ===")
mix = np.zeros((int(np.ceil(TOTAL * SR)), 2), dtype=np.float32)
gains = {}
for shot, src, a, b, (s0, s1), _c in SEGMENTS:
    d = read_f32(EP / src)
    seg = d[int(a * SR):int(b * SR)].copy()
    sp = seg[int((s0 - a) * SR):int((s1 - a) * SR)]
    rms = float(np.sqrt(np.mean(sp ** 2)))
    g = 0.11 / rms if rms > 0 else 1.0
    gains[shot] = round(g, 3)
    seg *= g
    n = int(0.03 * SR)
    seg[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    seg[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]
    o = int(offsets[shot] * SR)
    mix[o:o + len(seg)] += seg[:len(mix) - o]
    print(f"  {shot}: speech rms {rms:.3f} gain x{g:.2f}")

print("=== STEP C: notification SFX at sh050 ===")
# synthesized two-tone ding (no external file/license), placed by numpy
sfx_at = offsets["sh050"] + 0.05
tt = np.arange(int(0.45 * SR)) / SR
ding = (np.sin(2 * np.pi * 1568 * tt) * np.exp(-tt * 18)
        + 0.6 * np.sin(2 * np.pi * 2093 * np.maximum(tt - 0.12, 0))
        * np.exp(-np.maximum(tt - 0.12, 0) * 16) * (tt >= 0.12))
ding = (ding * 0.18).astype(np.float32)
o = int(sfx_at * SR)
before = mix.copy()
mix[o:o + len(ding)] += ding[:, None]
mask = np.ones(len(mix), bool); mask[o:o + len(ding)] = False
assert float(np.max(np.abs(mix[mask] - before[mask]))) == 0.0
print(f"  sfx {sfx_at:.2f}s peak {float(np.max(np.abs(ding))):.3f} mix peak {float(np.max(np.abs(mix))):.3f}")
print("=== STEP C2: Laugh Track 1 after Bao line ===")
# Richard 21/12 22:26: v1 had no laugh. Place by numpy stem (silence pad),
# both channels explicit, no adelay. Bao clone ends ~4.40s source sh055.
laugh_src = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
laugh = read_f32(laugh_src) * 0.55
laugh_at = offsets["sh055"] + 4.50
o = int(laugh_at * SR)
before = mix.copy()
mix[o:o + len(laugh)] += laugh[:len(mix) - o]
mask = np.ones(len(mix), bool); mask[o:o + len(laugh)] = False
assert float(np.max(np.abs(mix[mask] - before[mask]))) == 0.0
win = mix[o:o + len(laugh)]
print(f"  laugh {laugh_at:.2f}-{laugh_at + len(laugh)/SR:.2f}s rms L/R "
      f"{float(np.sqrt(np.mean(win[:,0]**2))):.4f}/{float(np.sqrt(np.mean(win[:,1]**2))):.4f} "
      f"peak {float(np.max(np.abs(win))):.3f} sh060 speech at {offsets['sh060'] + 0.25:.2f}s")
mix_wav = WORK / "mix.wav"
write_wav_f32(mix_wav, mix)

print("=== STEP D: loudnorm + mux nocap ===")
r = run(["ffmpeg", "-v", "info", "-i", str(mix_wav), "-af",
         "loudnorm=I=-13.5:TP=-1.0:LRA=11:print_format=json",
         "-f", "null", "-"], check=False)
m = json.loads(re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr).group(0))
ln = (f"loudnorm=I=-13.5:TP=-1.0:LRA=11:measured_I={m['input_i']}"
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

report = {
    "episode": "ep038", "version": "v2-nocap",
    "trims": {s: [a, b] for s, _p, a, b, _sp, _c in SEGMENTS},
    "speech": {s: list(sp) for s, _p, _a, _b, sp, _c in SEGMENTS},
    "crops720": {s: list(c) for s, _p, _a, _b, _sp, c in SEGMENTS},
    "offsets": offsets, "freeze_s": FREEZE_S,
    "freeze_start": round(TOTAL - FREEZE_S, 2),
    "total_s": TOTAL, "frames": FRAMES, "gains": gains,
    "sfx_at": round(sfx_at, 2), "sfx": "synthesized two-tone ding, numpy placement",
    "laugh_at": round(laugh_at, 2), "laugh": "Laugh Track 1 LittleRainySeasons CC BY, gain 0.55, numpy stem both channels",
    "loudness": loud, "sha256": sha(nocap),
}
(WORK / "build-report-v2.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
print(json.dumps({"offsets": offsets, "total": TOTAL, "frames": FRAMES}, indent=1))
