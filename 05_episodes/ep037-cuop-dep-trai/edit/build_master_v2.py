#!/usr/bin/env python3
"""ep037 master v2 (nocap): v1 timeline + sh065 Bao insert after sh060
twist (Richard chose candidate B ep020 sh020 00:42 20/12 because v1 felt
bland). Bao source audio muted entirely; clone whole-a placed by numpy
in both channels. Laugh Track 1 after Bao punchline, then 3.0s My freeze
+ question box. Crop 612x1088 x54 removes AI star/Veo text, scale
1080x1920, per-shot gain to speech RMS 0.11, loudnorm I=-15.5."""
import hashlib, json, pathlib, re, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep037-cuop-dep-trai")
WORK = EP / "edit" / "build-v2"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
BAO_SRC = EP.parent / "ep020-em-co-ten-roi" / "generated" / "sh020-take001.mp4"
BAO_VOICE = pathlib.Path("/home/hatch/workspace/your_files/ep037-master/bao-candidates/bao-voice-sh065-whole-a.wav")
BAO_TRIM = (1.20, 4.90)       # mouth opens/raises; final open aligns "Nhuc."
BAO_VOICE_OFFSET = 0.15       # within Bao segment
BAO_SPEECH = [(0.08, 2.12), (2.78, 2.98)]  # within clone wav
CROP_X, CROP_W, CROP_H = 54, 612, 1088
FREEZE_S = 3.0
SR = 48000
# (shot, src, trim_in, trim_out, speech_span_in_source)
SEGMENTS = [
    ("sh010", "generated/sh010-take002.mp4",     0.30, 5.00, (0.82, 3.94)),
    ("sh020", "generated/sh020-take001.mp4",     0.20, 2.80, (0.50, 1.56)),
    ("sh030", "generated/sh030-take001.mp4",     0.00, 2.60, (0.05, 0.55)),
    ("sh040", "generated/sh040-take001.mp4",     0.60, 5.60, (0.96, 5.02)),
    ("sh050", "generated/sh050-take002.mp4",     0.10, 4.80, (0.34, 2.92)),
    ("sh060", "generated/sh060-take001-dub.mp4", 0.10, 5.45, (0.42, 4.96)),
    ("sh065", BAO_SRC, BAO_TRIM[0], BAO_TRIM[1], (1.43, 4.33)),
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
         "-i", str(src if isinstance(src, pathlib.Path) else EP / src),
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
for shot, src, a, b, (s0, s1) in SEGMENTS[:6]:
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

print("=== STEP B2: Bao clone dub, source muted entirely ===")
bao_voice = read_f32(BAO_VOICE, ch=1)
active = np.concatenate([bao_voice[int(a*SR):int(b*SR)] for a, b in BAO_SPEECH])
bao_rms = float(np.sqrt(np.mean(active ** 2)))
bao_gain = 0.11 / bao_rms
bao_clone = np.repeat((bao_voice * bao_gain)[:, None], 2, axis=1).astype(np.float32)
bao_at = offsets["sh065"] + BAO_VOICE_OFFSET
o = int(round(bao_at * SR))
before = mix.copy()
mix[o:o + len(bao_clone)] += bao_clone[:len(mix) - o]
mask = np.ones(len(mix), bool); mask[o:o + len(bao_clone)] = False
assert float(np.max(np.abs(mix[mask] - before[mask]))) == 0.0
placed = mix[o:o + len(bao_clone)] - before[o:o + len(bao_clone)]
bao_lr_corr = float(np.corrcoef(placed[:, 0], placed[:, 1])[0, 1])
orig = read_f32(BAO_SRC)
orig_seg = orig[int((BAO_TRIM[0] + BAO_VOICE_OFFSET) * SR):
                int((BAO_TRIM[0] + BAO_VOICE_OFFSET) * SR) + len(placed)]
bao_orig_corr = [float(np.corrcoef(placed[:, c], orig_seg[:, c])[0, 1]) for c in range(2)]
gains["sh065"] = round(bao_gain, 3)
print(f"  sh065 clone at {bao_at:.2f}s speech rms {bao_rms:.3f} gain x{bao_gain:.2f} "
      f"L/R corr {bao_lr_corr:.3f} vs muted source corr {bao_orig_corr}")

print("=== STEP C: laugh burst after Bao punchline ===")
# Bao "Nhuc." ends 2.98 in clone wav; laugh 0.12s later, over Bao stare/freeze cut.
laugh_at = bao_at + BAO_SPEECH[-1][1] + 0.12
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
seg_l = mix[o:o + len(burst), 0] - before[o:o + len(burst), 0]
seg_r = mix[o:o + len(burst), 1] - before[o:o + len(burst), 1]
corr = float(np.corrcoef(seg_l, seg_r)[0, 1])
print(f"  laugh {laugh_at:.2f}-{laugh_at + len(burst)/SR:.2f}s "
      f"L/R rms {float(np.sqrt(np.mean(seg_l**2))):.4f}/"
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
    "episode": "ep037", "version": "v2-nocap",
    "crop": {"x": CROP_X, "y": 0, "w": CROP_W, "h": CROP_H,
             "out": "1080x1920 lanczos"},
    "trims": {s: [a, b] for s, _p, a, b, _sp in SEGMENTS},
    "speech": {s: list(sp) for s, _p, _a, _b, sp in SEGMENTS},
    "offsets": offsets, "freeze_s": FREEZE_S,
    "freeze_start": round(TOTAL - FREEZE_S, 2),
    "total_s": TOTAL, "frames": FRAMES,
    "transitions": "hard cuts",
    "gains": gains, "laugh_at": round(laugh_at, 2),
    "bao": {"source": str(BAO_SRC), "trim": list(BAO_TRIM),
            "voice": str(BAO_VOICE), "voice_offset_in_segment": BAO_VOICE_OFFSET,
            "voice_at": round(bao_at, 2), "speech_in_voice": BAO_SPEECH,
            "lr_corr": bao_lr_corr, "corr_vs_muted_source": bao_orig_corr},
    "loudness": loud, "sha256": sha(nocap),
}
(WORK / "build-report-v2.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("  report edit/build-v2/build-report-v2.json")
print(json.dumps({"offsets": offsets, "total": TOTAL, "frames": FRAMES,
                  "laugh_at": round(laugh_at, 2)}, indent=1))
