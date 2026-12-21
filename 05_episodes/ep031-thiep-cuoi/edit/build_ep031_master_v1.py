#!/usr/bin/env python3
"""Build ep031 master v1 (nocap) — "Thiệp Cưới" talking-head 1 angle.

Richard approved all clips+voices 12/12; order: cut ~1s dead tail per
clip, natural hard-cut transitions. Voices: native sh010/sh020, clone
ThaoMyVeo dubs sh030-sh060 (native muted in dub track).
Video: 1080p Flow upscale files. Audio: native from 1080p (sh010/020),
dub audio muxed onto 1080p video (sh030-060).

Trims (clip-local s; heads trimmed where onset silence was long):
- sh010 0.00-6.50 (speech 0-5.12, phone lowers ~7s)
- sh020 0.45-5.75 (onset 0.82 -> 0.37 lead; speech ends 5.30)
- sh030 0.00-6.80 (dub ends 6.60; ghost dissolve from 7.25)
- sh040 0.55-6.35 (dub onset 0.90 -> 0.35 lead; dub ends ~6.08)
- sh050 0.00-5.50 (speech 0-4.72; laugh lands in tail hold)
- sh060 0.00-5.00 + 3.0s freeze of last frame (question hold;
  native outro after 5.3s excluded, dub ends 4.61)
Total ~37.9s.

Sparkle AI mark + "Veo" text bottom-right (measured x771-1079,
y1583-1919, worst sh050): per-frame OpenCV inpaint on crop region
x700-1080/y1500-1920, mask = bright pixels (gray>150 below y1600,
>210 in y1540-1605 band) dilated + Veo corner box. Delogo streaked,
mirrored floor strip carried a ghost arm — inpaint chosen (tested
on sh050 frame: sparkle gone, rug edge slight blur, Bao intact).

RUN: PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages \
     python3 edit/build_ep031_master_v1.py
OUT: edit/master-v1-nocap.mp4 + edit/build-v1/ intermediates + report
"""
import hashlib, json, pathlib, re, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import cv2
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep031-thiep-cuoi")
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000
FREEZE_S = 3.0

# (shot, video_src, audio_src, trim_in, trim_out)
SEGMENTS = [
    ("sh010", "generated/sh010/sh010-take001-1080p.mp4",
     "generated/sh010/sh010-take001-1080p.mp4", 0.00, 6.50),
    ("sh020", "generated/sh020/sh020-take001-1080p.mp4",
     "generated/sh020/sh020-take001-1080p.mp4", 0.45, 5.75),
    ("sh030", "generated/sh030/sh030-take001-1080p.mp4",
     "generated/sh030/sh030-take001-dubbed.mp4", 0.00, 6.80),
    ("sh040", "generated/sh040/sh040-take001-1080p.mp4",
     "generated/sh040/sh040-take001-dubbed.mp4", 0.55, 6.35),
    ("sh050", "generated/sh050/sh050-take001-1080p.mp4",
     "generated/sh050/sh050-take001-dubbed.mp4", 0.00, 5.50),
    ("sh060", "generated/sh060/sh060-take001-1080p.mp4",
     "generated/sh060/sh060-take001-dubbed.mp4", 0.00, 5.00),
]
DIALOGUE_SPANS = {  # clip-local
    "sh010": (0.05, 5.12), "sh020": (0.82, 5.30), "sh030": (0.04, 6.60),
    "sh040": (0.90, 6.08), "sh050": (0.04, 4.72), "sh060": (0.10, 4.61),
}
GAINS = {"sh010": 0.68, "sh020": 0.66, "sh030": 1.56,
         "sh040": 1.30, "sh050": 1.39, "sh060": 1.56}
LAUGH_SLICE = (0.30, 0.85)
LAUGH_GAP = 0.05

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

def read_f32(path, sr=SR, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn",
                        "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch > 1 else d

def wav_write_f32(p, d, sr):
    d = np.clip(d, -1.5, 1.5).astype(np.float32)
    ch = d.shape[1] if d.ndim == 2 else 1
    data = d.tobytes()
    header = struct.pack("<4sI4s4sIHHIIHH4sI",
                         b"RIFF", 36 + len(data), b"WAVE",
                         b"fmt ", 16, 3, ch, sr, sr * ch * 4, ch * 4, 32,
                         b"data", len(data))
    pathlib.Path(p).write_bytes(header + data)

def wav_read_f32(p):
    raw = pathlib.Path(p).read_bytes()
    pos, fmt, data = 12, None, None
    while pos + 8 <= len(raw):
        cid, size = struct.unpack("<4sI", raw[pos:pos + 8])
        body = raw[pos + 8:pos + 8 + size]
        if cid == b"fmt ":
            fmt = struct.unpack("<HHIIHH", body[:16])
        elif cid == b"data":
            data = body
        pos += 8 + size + (size % 2)
    tag, ch, sr, _br, _ba, bits = fmt
    assert tag == 3 and bits == 32, f"wav tag {tag} bits {bits}"
    d = np.frombuffer(data, dtype=np.float32).astype(np.float32)
    return d.reshape(-1, ch) if ch > 1 else d

def region_stats(mono_max, t0, t1):
    seg = mono_max[int(t0 * SR):int(t1 * SR)]
    return float(seg.max()), float(np.sqrt(np.mean(seg ** 2)))

# ---- sparkle inpaint on crop region ----
CX, CY = 700, 1500  # crop origin; region 380x420
K25 = np.ones((25, 25), np.uint8)
K9 = np.ones((9, 9), np.uint8)
def clean_frame(bgr):
    # inpaint at half res (floor patch is blurry anyway; full-res was
    # ~1.2s/frame, half-res ~0.15s)
    crop = bgr[CY:, CX:]
    small = cv2.resize(crop, (crop.shape[1] // 2, crop.shape[0] // 2),
                       interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype(int)
    mask = np.zeros(small.shape[:2], dtype=np.uint8)
    mask[50:, :] = (gray[50:, :] > 150).astype(np.uint8) * 255  # y>1600
    mask = cv2.dilate(mask, np.ones((13, 13), np.uint8))
    top = np.zeros(small.shape[:2], dtype=np.uint8)
    top[20:53, :] = (gray[20:53, :] > 210).astype(np.uint8) * 255  # y1540-1605
    top = cv2.dilate(top, np.ones((5, 5), np.uint8))
    mask = np.maximum(mask, top)
    mask[170:, 125:] = 255  # Veo text corner (y>1840, x>950)
    fixed = cv2.inpaint(small, mask, 12, cv2.INPAINT_TELEA)
    fixed = cv2.resize(fixed, (crop.shape[1], crop.shape[0]),
                       interpolation=cv2.INTER_LINEAR)
    # blend only the masked zone back, keep original pixels elsewhere
    alpha = cv2.resize(mask, (crop.shape[1], crop.shape[0]),
                       interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
    alpha = cv2.GaussianBlur(alpha, (0, 0), 6)[..., None]
    bgr[CY:, CX:] = (fixed * alpha + crop * (1 - alpha)).astype(np.uint8)
    return bgr

def build_segment(shot, vsrc, a, b, freeze_s=0.0):
    """Decode trim at 30fps rawvideo, inpaint, encode. Optional freeze tail."""
    out = WORK / f"seg-{shot}.mp4"
    dur = b - a
    if out.exists():
        got = float(probe(out)["format"]["duration"])
        if abs(got - (dur + freeze_s)) < 0.05:
            print(f"  {shot}: cached {got:.4f}s")
            return out, got
    dec = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-i", str(EP / vsrc),
         "-t", f"{dur:.2f}", "-vf", "fps=30,setsar=1",
         "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
        stdout=subprocess.PIPE)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
         "-s", "1080x1920", "-r", "30", "-i", "-",
         "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)],
        stdin=subprocess.PIPE)
    frame_bytes = 1080 * 1920 * 3
    n, last = 0, None
    while True:
        buf = dec.stdout.read(frame_bytes)
        if len(buf) < frame_bytes:
            break
        fr = np.frombuffer(buf, dtype=np.uint8).reshape(1920, 1080, 3).copy()
        fr = clean_frame(fr)
        enc.stdin.write(fr.tobytes())
        last, n = fr, n + 1
    dec.wait()
    if freeze_s > 0 and last is not None:
        for _ in range(int(round(freeze_s * 30))):
            enc.stdin.write(last.tobytes())
            n += 1
    enc.stdin.close(); enc.wait()
    assert enc.returncode == 0, f"encode {shot} failed"
    got = float(probe(out)["format"]["duration"])
    print(f"  {shot}: {n} frames, {got:.4f}s (trim {dur:.2f}s + freeze {freeze_s:.1f}s)")
    return out, got

print("=== STEP 0: verify inputs ===")
WORK.mkdir(parents=True, exist_ok=True)
for shot, vsrc, asrc, a, b in SEGMENTS:
    for rel in {vsrc, asrc}:
        p = EP / rel
        assert p.exists(), f"MISSING {p}"
        print(f"  {rel}: sha {sha(p)[:8]}")
assert LAUGH1.exists()

print("=== STEP A: segments (trim + sparkle inpaint + fps30) ===")
seg_inputs, SEG_DUR = [], {}
for shot, vsrc, _asrc, a, b in SEGMENTS:
    out, got = build_segment(shot, vsrc, a, b,
                             freeze_s=FREEZE_S if shot == "sh060" else 0.0)
    seg_inputs.append(out); SEG_DUR[shot] = got

print("=== STEP A2: concat filter ===")
inputs = []
for p in seg_inputs:
    inputs += ["-i", str(p)]
fc = "".join(f"[{i}:v]" for i in range(len(seg_inputs))) + \
     f"concat=n={len(seg_inputs)}:v=1:a=0[v]"
cut = WORK / "cut.mp4"
run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", fc, "-map", "[v]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium",
     "-pix_fmt", "yuv420p", str(cut)])
cut_dur = float(probe(cut)["format"]["duration"])
OFFSETS, _t = {}, 0.0
for shot, _v, _a2, a, b in SEGMENTS:
    OFFSETS[shot] = _t; _t += SEG_DUR[shot]
TOTAL_VIDEO = _t
TRIM_IN = {shot: a for shot, _v, _a2, a, b in SEGMENTS}
VOICE_SPANS = {
    f"My {shot}": (OFFSETS[shot] + DIALOGUE_SPANS[shot][0] - TRIM_IN[shot],
                    OFFSETS[shot] + DIALOGUE_SPANS[shot][1] - TRIM_IN[shot])
    for shot, _v, _a2, _a, _b in SEGMENTS
}
LAUGH_STEM = VOICE_SPANS["My sh050"][1] + LAUGH_GAP
LAUGH_LEN = LAUGH_SLICE[1] - LAUGH_SLICE[0]
print(f"  cut.mp4 {cut_dur:.3f}s sum-segs {TOTAL_VIDEO:.3f}s")
assert abs(cut_dur - TOTAL_VIDEO) < 0.10
print(f"  offsets: {{ {', '.join(f'{k}:{v:.2f}' for k, v in OFFSETS.items())} }}")
print(f"  voice: {{ {', '.join(f'{k}:{v[0]:.2f}-{v[1]:.2f}' for k, v in VOICE_SPANS.items())} }}")
print(f"  laugh {LAUGH_STEM:.2f}-{LAUGH_STEM + LAUGH_LEN:.2f}; sh060 starts "
      f"{OFFSETS['sh060']:.2f}, line {VOICE_SPANS['My sh060'][0]:.2f}")
assert LAUGH_STEM + LAUGH_LEN < OFFSETS["sh060"], "laugh crosses into sh060!"

print("=== STEP B: dialogue mix (numpy placement) ===")
mix = np.zeros((int(np.ceil(TOTAL_VIDEO * SR)), 2), dtype=np.float32)
for shot, _v, asrc, a, b in SEGMENTS:
    d = read_f32(EP / asrc)
    seg = d[int(a * SR):int(b * SR)].copy()  # freeze tail stays silent
    seg *= GAINS[shot]
    st = int(round(OFFSETS[shot] * SR)); en = st + len(seg)
    assert en <= len(mix)
    mix[st:en] += seg
    print(f"  {shot}: {OFFSETS[shot]:.2f}-{OFFSETS[shot] + (b - a):.2f}s "
          f"peak {float(np.max(np.abs(seg))):.3f}")
dialogue_wav = WORK / "dialogue-v1.wav"
wav_write_f32(dialogue_wav, mix, SR)
diff = float(np.max(np.abs(wav_read_f32(dialogue_wav) - read_f32(dialogue_wav))))
print(f"  wav tag check diff {diff:.5f}"); assert diff < 0.001
mono_max = np.max(np.abs(mix), axis=1)
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  speech {label:10s} {t0:5.2f}-{t1:5.2f}s max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03, label

print("=== STEP C: laugh burst after sh050 twist ===")
laugh = read_f32(LAUGH1, ch=1)
burst = laugh[int(LAUGH_SLICE[0] * SR):int(LAUGH_SLICE[1] * SR)].copy()
burst[:int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR), dtype=np.float32)
burst[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR), dtype=np.float32)
full = mix.copy()
s0 = int(round(LAUGH_STEM * SR)); s1 = min(len(full), s0 + len(burst))
full[s0:s1, 0] += burst[:s1 - s0]; full[s0:s1, 1] += burst[:s1 - s0]
g0, g1 = int(round((LAUGH_STEM + LAUGH_LEN) * SR)), int(round(OFFSETS["sh060"] * SR))
assert float(np.max(np.abs(full[g0:g1]))) == float(np.max(np.abs(mix[g0:g1]))), \
    "laugh leaks past its end"
print(f"  laugh {s0 / SR:.2f}-{s1 / SR:.2f}s peak {float(np.max(np.abs(burst))):.3f}; "
      f"gap to sh060 bit-identical")
full_wav = WORK / "full-audio-v1.wav"
wav_write_f32(full_wav, full, SR)
diff2 = float(np.max(np.abs(wav_read_f32(full_wav) - read_f32(full_wav))))
assert diff2 < 0.001
print(f"  full peak {float(np.max(np.abs(full))):.3f}")

print("=== STEP D: mux + loudnorm -> master-v1-nocap.mp4 ===")
final_nocap = EP / "edit" / "master-v1-nocap.mp4"
pre = WORK / "pre-loudnorm.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(cut), "-i", str(full_wav),
     "-map", "0:v", "-map", "1:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL_VIDEO), str(pre)])
run(["ffmpeg", "-y", "-v", "error", "-i", str(pre),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL_VIDEO), str(final_nocap)])
fp = probe(final_nocap)
print(f"  nocap {fp['format']['duration']}s sha {sha(final_nocap)[:16]} "
      f"{final_nocap.stat().st_size / 1e6:.1f} MB")

print("=== STEP E: QC ===")
vs, a_s = fp["streams"][0], fp["streams"][1]
dur = float(fp["format"]["duration"])
print(f"  E1 {dur:.2f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']} "
      f"{a_s['codec_name']} {a_s['sample_rate']}Hz")
assert abs(dur - TOTAL_VIDEO) < 0.05 and vs["width"] == 1080
assert vs["r_frame_rate"] == "30/1" and a_s["sample_rate"] == "48000"
r = run(["ffmpeg", "-v", "info", "-i", str(final_nocap), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
m = re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr)
loud = json.loads(m.group(0)) if m else {}
print(f"  E2 loudness I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} "
      f"LRA={loud.get('input_lra')}")
fa = read_f32(final_nocap); fa_max = np.max(np.abs(fa), axis=1)
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"  E3 speech {label:10s} {t0:5.2f}-{t1:5.2f}s max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03
mx, rms = region_stats(fa_max, LAUGH_STEM + 0.10, LAUGH_STEM + 0.50)
print(f"  E3 laugh audible max {mx:.4f} rms {rms:.4f}"); assert rms > 0.05
mx, rms = region_stats(fa_max, TOTAL_VIDEO - FREEZE_S + 0.3, TOTAL_VIDEO - 0.1)
print(f"  E3 freeze tail quiet max {mx:.4f} rms {rms:.4f}"); assert rms < 0.02
print("  QC PASS nocap")

report = {
    "episode": "ep031", "version": "v1-nocap",
    "total_video": TOTAL_VIDEO, "offsets": OFFSETS,
    "voice_spans": VOICE_SPANS, "laugh_stem": LAUGH_STEM,
    "laugh_slice": list(LAUGH_SLICE), "freeze_s": FREEZE_S,
    "trims": {s: [a, b] for s, _v, _a2, a, b in SEGMENTS},
    "sha256": sha(final_nocap), "loudness": loud,
    "sparkle": "per-frame cv2 inpaint crop x700-1080/y1500-1920, bright-pixel mask",
    "laugh_license": "Laugh Track 1, Freesound 395410, LittleRainySeasons, CC BY (internal note only).",
}
(WORK / "build-report-v1.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False))
print("  report edit/build-v1/build-report-v1.json")
