#!/usr/bin/env python3
"""Build ep023 master v2 — tight-cut assembly of 5 approved takes.

Richard 22:58 06/12 approved sh030 v3 ('chấp nhận đc') + ordered master v2.
Changes vs v1:
- sh030: DUBBED V3 (sha 38cad13d, no atempo, block placement) — trim
  1.35-5.22 (voice 1.51-4.92 measured on sh030-mix-v3.wav), NOT v1/v2 timings.
- sh020: take002 dubbed KEPT — Richard saw clean take003 but CHOSE to go
  back to take002 (22:34 'ko ổn bằng lồng'), i.e. ACCEPTED the fake Veo
  text '....đậng : huội lấ quờ lệy nhứm....' at the bottom of sh020.
  Recorded as known/accepted — NO blur/delogo, NO re-gen.
- sh040: + DOG BARK SFX (Freesound 277058 'Single Dog Bark' by kwahmah_02,
  CC0) placed TWICE just before the 'Bà ơi!' clone (dog turns -> barks ->
  speaks). Segment opens earlier (3.90s) to fit the barks.
  NOTE: repo AGENTS.md allows SFX only at the final twist — the sh040 bark
  is a DIRECT ORDER from Richard (22:14 'Giữ lời nói, thêm tiếng sủa'),
  recorded as a deliberate deviation in manifest + work-log.
- Laugh Track 1 at the final twist (sh050) kept as in v1.

Master rules (CHOT 05/12): CUT TIGHT to the voice/action — drop dead
head/tail, do NOT keep full 8s slots. Hard cuts only.

Inputs:
- sh010-take001.mp4 (NATIVE kept, Richard 13:42): My 1.36-4.32s.
  Strange dog head bottom-right t~2-5s KEPT — Richard chốt crop chuẩn.
- sh020-take002-dubbed.mp4: Bao "Giữ bí mật có bánh không?" clone 3.91-5.24s.
- sh030-take001-dubbed.mp4 (V3): My clone 1.51-4.92s (energy, mix v3).
- sh040-take001-dubbed.mp4: Bao "Bà ơi!" clone 4.54-4.99s + bark SFX
  at clip-local ~4.05s and ~4.30s (before the line).
- sh050-take002-dubbed.mp4: My clone 0.89-2.25s.

Trims (in = onset - 0.15s, out = end + 0.30s):
- sh010 0.00-4.50, sh020 3.76-5.54, sh030 1.35-5.22, sh040 3.90-5.30,
  sh050 0.74-2.55. Video total 13.36s.
Crop: crop=608:1080:40:0 (x 40..648, y 0..1080) on ALL shots (ep021 standard,
Richard chốt crop chuẩn 14:32). Scale 1080x1920 lanczos, fps 30.
Audio: dialogue mix in numpy — sh010 native extracted from the clip +
4 clone mixes from edit/dub-qc-ep023/mixes/ (sh030 uses sh030-mix-v3.wav);
+ bark SFX x2 before 'Bà ơi!' + Laugh Track 1 at the final twist.
Captions: Remotion BasicCaptions boxed (accent #F59E0B) + .srt (5 cues).
Word timings: faster-whisper BASE on the dialogue mix, mapped by word ORDER.
Loudnorm I=-15.5:TP=-1.0:LRA=11.

RUN WITH: python3 edit/build_ep023_master_v2.py
OUTPUT: delivery/ep023-master-1080p-v2.mp4 + delivery/ep023-subtitles-v2.srt
"""
import hashlib, json, pathlib, shutil, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep023-phi-giu-bi-mat")
GEN = EP / "generated"
MIXES = EP / "edit" / "dub-qc-ep023" / "mixes"
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
SR = 48000
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
BARK = EP / "edit" / "bark-sfx" / "dog-bark-single-cc0.mp3"
BARK_GAIN = 0.55  # bark file peak 1.099 (mp3 overshoot); -> peak ~0.60 in mix
BARK_LEN = 0.22  # audible part of the bark file (energy 0.01-0.17s + decay)
# bark placements, MASTER seconds (clip-local sh040 4.05s and 4.30s):
# computed after OFFSETS below; filled in STEP C.
BARK_CLIP_LOCAL = (4.05, 4.30)
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"

# (shot, source, trim_in, trim_out, crop) — clip-local seconds
SEGMENTS = [
    ("sh010", "sh010-take001.mp4", 0.00, 4.50, "crop=608:1080:40:0"),
    ("sh020", "sh020-take002-dubbed.mp4", 3.76, 5.54, "crop=608:1080:40:0"),
    ("sh030", "sh030-take001-dubbed.mp4", 1.35, 5.22, "crop=608:1080:40:0"),
    ("sh040", "sh040-take001-dubbed.mp4", 3.90, 5.30, "crop=608:1080:40:0"),
    ("sh050", "sh050-take002-dubbed.mp4", 0.74, 2.55, "crop=608:1080:40:0"),
]
OFFSETS = {}
_t = 0.0
for shot, _f, a, b, _c in SEGMENTS:
    OFFSETS[shot] = _t
    _t += b - a
TOTAL_VIDEO = _t  # 13.36
LAUGH_AUDIBLE = 13.16  # 0.10s after sh050 line ends (13.06s)
# bark placements in MASTER seconds (sh040 offset + clip-local - trim_in)
BARK_MASTER = tuple(OFFSETS["sh040"] + (c - SEGMENTS[3][2]) for c in BARK_CLIP_LOCAL)

# voice spans in MASTER seconds
VOICE_SPANS = {
    "My sh010": (1.36, 4.32),
    "Bao sh020": (4.65, 5.98),
    "My sh030": (6.44, 9.85),
    "Bao sh040": (10.79, 11.24),
    "My sh050": (11.70, 13.06),
}
SRT_CUES = [
    (["Mẹ chị sắp sang, cấm mách chị ngủ đến trưa đấy."], 1.36, 4.32),
    (["Giữ bí mật có bánh không?"], 4.65, 5.98),
    (["Không, chị có làm gì sai đâu mà phải giấu."], 6.44, 9.85),
    (["Bà ơi!"], 10.79, 11.24),
    (["Đây, bánh đây!"], 11.70, 13.06),
]
LINE_WORDS = {
    "My sh010": ["Mẹ", "chị", "sắp", "sang,", "cấm", "mách", "chị", "ngủ", "đến", "trưa", "đấy."],
    "Bao sh020": ["Giữ", "bí", "mật", "có", "bánh", "không?"],
    "My sh030": ["Không,", "chị", "có", "làm", "gì", "sai", "đâu", "mà", "phải", "giấu."],
    "Bao sh040": ["Bà", "ơi!"],
    "My sh050": ["Đây,", "bánh", "đây!"],
}
# inter-line gaps that must be exactly silent in the dialogue mix
# (4.32-4.65 sits inside sh010's native segment -> room tone, checked separately)
# NOTE v2: the sh030->sh040 gap holds the BARK (9.85-10.30 is silence before
# bark1; the bark zone itself is checked in E3d, not as silence).
SILENCE_EXACT = [(5.98, 6.44), (9.85, 10.30), (11.24, 11.70)]
ROOM_TONE_ZONE = (0.00, 1.36)  # sh010 native pre-speech room tone

def run(cmd, check=True, cwd=None):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd))
        print(r.stderr[-3000:])
        raise SystemExit(1)
    return r

def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def wav_read_f32(p):
    raw = pathlib.Path(p).read_bytes()
    assert raw[:4] == b"RIFF" and raw[8:12] == b"WAVE", f"not a WAV: {p}"
    pos, fmt, data = 12, None, None
    while pos + 8 <= len(raw):
        cid, size = struct.unpack("<4sI", raw[pos:pos + 8])
        body = raw[pos + 8:pos + 8 + size]
        if cid == b"fmt ":
            tag, ch, sr, _br, _ba, bits = struct.unpack("<HHIIHH", body[:16])
            fmt = (tag, ch, sr, bits)
        elif cid == b"data":
            data = body
        pos += 8 + size + (size % 2)
    assert fmt is not None and data is not None, f"bad WAV: {p}"
    tag, ch, sr, bits = fmt
    if tag == 3 and bits == 32:
        d = np.frombuffer(data, dtype=np.float32).astype(np.float32)
    elif tag == 1 and bits == 16:
        d = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
    elif tag == 1 and bits == 32:
        d = np.frombuffer(data, dtype=np.int32).astype(np.float32) / 2147483648.0
    else:
        raise ValueError(f"unsupported WAV {p}: tag {tag} bits {bits}")
    if ch > 1:
        d = d.reshape(-1, ch)
    return d, sr, ch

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

def region_stats(mono_max, t0, t1):
    seg = mono_max[int(t0 * SR):int(t1 * SR)]
    return float(seg.max()), float(np.sqrt(np.mean(seg ** 2)))

def silence_check(mono, t0, t1, thr=0.01):
    a = mono[int(t0 * SR):int(t1 * SR)]
    win = SR // 20
    rs = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    zone_rms = float(np.sqrt(np.mean(a ** 2)))
    worst = float(rs[1:].max()) if len(rs) > 1 else 0.0
    return zone_rms, worst

def frame_mean(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    return float(a.mean()) if len(a) else -1.0

# ============ STEP 0: verify inputs ============
print("=== STEP 0: verify inputs ===")
WORK.mkdir(parents=True, exist_ok=True)
DELIVERY.mkdir(parents=True, exist_ok=True)
for shot, fn, a, b, _c in SEGMENTS:
    p = GEN / fn
    assert p.exists(), f"MISSING input: {p}"
    print(f"  {shot}: {fn} trim [{a:.2f}-{b:.2f}] = {b - a:.2f}s")
MIX_FILES = {"sh020": "sh020-mix.wav", "sh030": "sh030-mix-v3.wav",
             "sh040": "sh040-mix.wav", "sh050": "sh050-mix.wav"}
for shot in ["sh020", "sh030", "sh040", "sh050"]:
    p = MIXES / MIX_FILES[shot]
    assert p.exists(), f"MISSING mix: {p}"
    d, sr, ch = wav_read_f32(p)
    print(f"  mix {shot}: {MIX_FILES[shot]} {d.shape} sr={sr} ch={ch} dur={len(d)/sr:.2f}s")
    assert sr == 48000 and ch == 2
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
assert BARK.exists(), f"MISSING bark SFX: {BARK}"
bp = probe(BARK)
print(f"  Bark SFX: {float(bp['format']['duration']):.3f}s "
      f"{bp['streams'][0]['sample_rate']}Hz {bp['streams'][0]['channels']}ch "
      f"gain {BARK_GAIN} -> 2 placements at master {BARK_MASTER[0]:.2f}s, {BARK_MASTER[1]:.2f}s")
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s "
      f"{lp['streams'][0]['sample_rate']}Hz {lp['streams'][0]['channels']}ch")
assert pathlib.Path(BROWSER).exists(), f"chrome-headless-shell missing: {BROWSER}"
print(f"  chrome-headless-shell OK; TOTAL_VIDEO={TOTAL_VIDEO:.2f}s")
print(f"  offsets: {OFFSETS}")

# ============ STEP A: video segments (trim + crop + scale + fps 30) ============
print("=== STEP A: video segments (trim + crop + scale 1080x1920 + fps 30) ===")
seg_inputs = []
for shot, fn, a, b, crop in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(GEN / fn),
         "-vf", f"trim=start={a:.2f}:end={b:.2f},setpts=PTS-STARTPTS,"
                f"{crop},scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    fp = probe(out)
    print(f"  {shot}: {fp['format']['duration']}s "
          f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
          f"{fp['streams'][0]['r_frame_rate']}fps")
    seg_inputs.append(out)

print("=== STEP A2: concat filter -> cut.mp4 ===")
inputs = []
for p in seg_inputs:
    inputs += ["-i", str(p)]
fc = "".join(f"[{i}:v]" for i in range(len(seg_inputs))) + f"concat=n={len(seg_inputs)}:v=1:a=0[v]"
cut = WORK / "cut.mp4"
run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", fc, "-map", "[v]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     str(cut)])
cp = probe(cut)
cut_dur = float(cp["format"]["duration"])
print(f"  cut.mp4: {cut_dur:.3f}s (target {TOTAL_VIDEO:.2f}s) "
      f"{cp['streams'][0]['width']}x{cp['streams'][0]['height']}")
assert abs(cut_dur - TOTAL_VIDEO) < 0.10, f"cut duration off: {cut_dur}"

# ============ STEP B: dialogue mix (numpy) ============
print("=== STEP B: dialogue mix (sh010 native + 4 clone mixes) ===")
# total length = video length for now; laugh tail extends TOTAL later
mix = np.zeros((int(TOTAL_VIDEO * SR), 2), dtype=np.float32)
# sh010 native audio from the clip
nat = read_f32(GEN / "sh010-take001.mp4")
s0, s1 = 0, int(4.50 * SR)
mix[s0:s1] += nat[s0:s1]
nat_peak = float(np.max(np.abs(nat[s0:s1])))
print(f"  sh010 native: placed 0.00-4.50s, peak {nat_peak:.3f}")
# clone mixes, sliced to segment windows, placed at master offsets
for shot, a, b in [("sh020", 3.76, 5.54), ("sh030", 1.35, 5.22),
                   ("sh040", 3.90, 5.30), ("sh050", 0.74, 2.55)]:
    d, sr, ch = wav_read_f32(MIXES / MIX_FILES[shot])
    seg = d[int(a * SR):int(b * SR)]
    off = OFFSETS[shot]
    st = int(round(off * SR))
    en = st + len(seg)
    assert en <= len(mix), (shot, en, len(mix))
    mix[st:en] += seg
    print(f"  {shot} mix: placed {off:.2f}-{off + (b - a):.2f}s "
          f"peak {float(np.max(np.abs(seg))):.3f}")
dialogue_wav = WORK / "dialogue-13.36s-v2.wav"
wav_write_f32(dialogue_wav, mix, SR)
d_py, _, _ = wav_read_f32(dialogue_wav)
d_ff = read_f32(dialogue_wav)
assert d_py.shape == d_ff.shape
tag_diff = float(np.max(np.abs(d_py - d_ff)))
print(f"  tag check: ffmpeg vs wave read-back max diff {tag_diff:.5f}")
assert tag_diff < 0.001, f"float32 wav tag bug: diff {tag_diff}"
d = d_ff
mono_max = np.max(np.abs(d), axis=1)
# L-R check per region (ep022 asserted global <0.01, but ep023's mix contains
# sh010 NATIVE stereo ambience: pre-speech room tone max|L-R| = 0.175, while
# the voice itself is dual-mono, RMS L 0.1667 vs R 0.1667). Clone mixes must
# be dual-mono (~0); sh010 speech window must be small; pre-speech ambience
# difference is expected Veo stereo, reported only.
print("  L-R diff per region (max|L-R|):")
for label, (t0, t1) in [("sh010 pre-speech (ambience)", (0.00, 1.36)),
                        ("sh010 speech", (1.36, 4.32)),
                        ("sh020 clone", (4.50, 6.28)),
                        ("sh030 clone", (6.28, 10.15)),
                        ("sh040 clone", (10.15, 11.55)),
                        ("sh050 clone", (11.55, 13.36))]:
    seg_lr = float(np.max(np.abs(d[int(t0 * SR):int(t1 * SR), 0]
                                  - d[int(t0 * SR):int(t1 * SR), 1])))
    print(f"    {label:28s} {t0:5.2f}-{t1:5.2f}s: {seg_lr:.5f}")
    if "clone" in label:
        assert seg_lr < 0.01, f"clone mix {label} not dual-mono: {seg_lr}"
    elif label == "sh010 speech":
        assert seg_lr < 0.10, f"sh010 speech L-R too big: {seg_lr}"
print("  exact-silence gaps (expect zone RMS <0.01, bucket <0.01):")
for t0, t1 in SILENCE_EXACT:
    mx, rms = region_stats(mono_max, t0, t1)
    zr, worst = silence_check(mono_max, t0, t1)
    print(f"    silence {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f} "
          f"zone_rms {zr:.4f} worst-bucket {worst:.4f}")
    assert zr < 0.01 and worst < 0.01, (f"silence zone {t0}-{t1} not clean: "
                                        f"zone_rms {zr:.4f} worst {worst:.4f}")
mx, rms = region_stats(mono_max, *ROOM_TONE_ZONE)
zr, worst = silence_check(mono_max, *ROOM_TONE_ZONE)
print(f"  room tone {ROOM_TONE_ZONE[0]:.2f}-{ROOM_TONE_ZONE[1]:.2f}s (sh010 native "
      f"pre-speech): max {mx:.4f} rms {rms:.4f} zone_rms {zr:.4f} worst {worst:.4f}")
# Approved native ambience: steady RMS ~0.03-0.05, one brief transient 0.24
# at ~0.95s (Veo ambience, not speech). Assert on RMS only, not peak.
assert zr < 0.06, f"room tone too loud: zone_rms {zr:.4f}"
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  speech {label:14s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03, f"speech window {label} too quiet"
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f}")

# ============ STEP C: full audio (dialogue + Laugh Track 1) ============
print("=== STEP C: full audio (Laugh Track 1 at final twist) ===")
def onset_s(src, thresh=0.05, bucket_ms=10):
    a = read_f32(src, ch=1)
    win = int(SR * bucket_ms / 1000)
    rms = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    idx = int(np.argmax(rms > thresh))
    return idx * bucket_ms / 1000.0, float(np.max(np.abs(a)))

l_on, l_peak = onset_s(LAUGH1)
l_stem = LAUGH_AUDIBLE - l_on
seg = read_f32(LAUGH1)
laugh_end = l_stem + len(seg) / SR
TOTAL = round(laugh_end + 0.005, 2)
full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(mix)] = mix
# --- dog bark SFX x2, just before the 'Bà ơi!' clone (Richard 22:14) ---
# Bark file: Freesound 277058 'Single Dog Bark' by kwahmah_02, CC0.
# Mono-ized (mean of channels), gain BARK_GAIN, dual-mono into both channels.
bark_st = read_f32(BARK)  # stereo 48kHz
bark_mono = bark_st[:, 0].astype(np.float64) * 0.5 + bark_st[:, 1].astype(np.float64) * 0.5
bark_mono = bark_mono[:int(BARK_LEN * SR)].astype(np.float32) * BARK_GAIN
print(f"  Bark SFX: {len(bark_mono) / SR:.2f}s mono peak {float(np.max(np.abs(bark_mono))):.3f}")
for i, bt in enumerate(BARK_MASTER):
    s0b = int(round(bt * SR))
    s1b = s0b + len(bark_mono)
    assert s1b <= len(full), (i, s1b, len(full))
    full[s0b:s1b, 0] += bark_mono
    full[s0b:s1b, 1] += bark_mono
    print(f"    bark {i + 1}: placed {bt:.2f}-{(s1b) / SR:.2f}s "
          f"(clip-local sh040 {BARK_CLIP_LOCAL[i]:.2f}s)")
print(f"    bark zone ends {(BARK_MASTER[1] + BARK_LEN):.2f}s; "
      f"'Bà ơi!' starts {VOICE_SPANS['Bao sh040'][0]:.2f}s "
      f"(gap {VOICE_SPANS['Bao sh040'][0] - (BARK_MASTER[1] + BARK_LEN):.2f}s)")
s0 = int(round(l_stem * SR))
s1 = min(len(full), s0 + len(seg))
full[s0:s1] += seg[:s1 - s0]
print(f"  Laugh Track 1 onset {l_on:.2f}s peak {l_peak:.3f} -> stem {l_stem:.2f}s "
      f"audible {s0 / SR:.2f}-{s1 / SR:.2f}s")
print(f"  TOTAL={TOTAL:.2f}s (video {TOTAL_VIDEO:.2f}s + black tail {TOTAL - TOTAL_VIDEO:.2f}s)")
full_wav = WORK / "full-audio-v2.wav"
wav_write_f32(full_wav, full, SR)
f_py, _, _ = wav_read_f32(full_wav)
f_ff = read_f32(full_wav)
assert f_py.shape == f_ff.shape
tag_diff2 = float(np.max(np.abs(f_py - f_ff)))
print(f"  tag check (full audio): {tag_diff2:.5f}")
assert tag_diff2 < 0.001
print(f"  full peak: {float(np.max(np.abs(full))):.3f}")

# ============ STEP D1: SRT v1 ============
print("=== STEP D1: SRT v2 ===")
def srt_ts(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{(ms // 60000) % 60:02d}:{(ms // 1000) % 60:02d},{ms % 1000:03d}"

srt_lines = []
for i, (lines, t0, t1) in enumerate(SRT_CUES, 1):
    srt_lines.append(str(i))
    srt_lines.append(f"{srt_ts(t0)} --> {srt_ts(t1)}")
    srt_lines.extend(lines)
    srt_lines.append("")
srt_text = "\n".join(srt_lines)
srt_path = DELIVERY / "ep023-subtitles-v2.srt"
srt_path.write_text(srt_text, encoding="utf-8")
print(srt_text)
assert srt_path.read_bytes()[:3] != b"\xef\xbb\xbf", "SRT must not have BOM"
prev_end = -1.0
for lines, t0, t1 in SRT_CUES:
    assert len(lines) <= 2, f"SRT cue >2 lines: {lines}"
    assert t0 < t1 and t0 >= prev_end and t1 <= TOTAL, f"SRT overlap/out-of-range: {t0}-{t1}"
    prev_end = t1
print(f"  SRT v2 validated (5 cues, <=2 lines, no overlap, inside {TOTAL:.2f}s)")

# ============ STEP D2: word timings via faster-whisper BASE ============
print("=== STEP D2: word timings (faster-whisper base, mapped by ORDER) ===")
backup_dir = REMO / "public-ep022-v2-backup"
if backup_dir.exists():
    n = 1
    while (REMO / f"public-ep022-v2-backup-{n}").exists():
        n += 1
    backup_dir = REMO / f"public-ep022-v2-backup-{n}"
backup_dir.mkdir(parents=True)
for f in ["captions.json", "cut.mp4", "meta.json"]:
    shutil.copy2(PUB / f, backup_dir / f)
print(f"  ep022 v2 Remotion inputs backed up to {backup_dir}")

from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8")
print("  Whisper base model loaded (local, CPU)")

a16 = read_f32(dialogue_wav, sr=16000, ch=1)
segments, _ = model.transcribe(a16.astype(np.float32), language="vi",
                               word_timestamps=True)
wt_all = []
for seg in segments:
    for w in (seg.words or []):
        wt_all.append((float(w.start), float(w.end)))
print(f"  Whisper: {len(wt_all)} words on dialogue mix "
      f"(expected {sum(len(v) for v in LINE_WORDS.values())})")

def map_words(script_words, wtimes, voice_start, voice_end):
    n = len(script_words)
    if len(wtimes) == n and n > 0:
        out = list(wtimes)
        out[0] = (voice_start, out[0][1])
        out[-1] = (out[-1][0], voice_end)
        fixed, prev_end = [], voice_start
        for s, e in out:
            s = max(s, prev_end)
            e = max(e, s + 0.04)
            e = min(e, voice_end)
            if e <= s:
                e = min(s + 0.04, voice_end)
            fixed.append((s, e))
            prev_end = e
        return fixed, "whisper"
    step = (voice_end - voice_start) / n
    return [(voice_start + i * step, voice_start + (i + 1) * step) for i in range(n)], "even-split"

word_rows = []
for key, words in LINE_WORDS.items():
    vs, ve = VOICE_SPANS[key]
    cand = [(s, e) for (s, e) in wt_all if vs - 0.10 <= (s + e) / 2 <= ve + 0.10]
    times, method = map_words(words, cand, vs, ve)
    print(f"  {key:14s}: Whisper {len(cand)} words (expected {len(words)}) -> {method}; "
          f"first {times[0][0]:.2f}s last {times[-1][1]:.2f}s")
    for w, (s, e) in zip(words, times):
        word_rows.append((w, int(round(s * 1000)), int(round(e * 1000)), method))
assert len(word_rows) == 32, f"word rows: {len(word_rows)} (expected 32)"
new_caps = [{"text": t, "startMs": s, "endMs": e, "timestampMs": s, "confidence": 0.0}
            for (t, s, e, _m) in word_rows]
(PUB / "captions.json").write_text(json.dumps(new_caps, ensure_ascii=False, indent=2))
shutil.copy2(cut, PUB / "cut.mp4")
meta = {"width": 1080, "height": 1920, "fps": 30, "duration": cut_dur, "src": "cut.mp4"}
(PUB / "meta.json").write_text(json.dumps(meta, indent=2))
print(f"  -> public/captions.json (32 words), cut.mp4 ({cut_dur:.3f}s), "
      f"meta.json (duration {cut_dur:.3f}s)")

# ============ STEP D3: Remotion Boxed render (chunked) ============
print("=== STEP D3: Remotion Boxed render (chunked, concurrency=1, crf 18) ===")
nframes = int(round(cut_dur * 30))
print(f"  total frames: {nframes} (0-{nframes - 1})")
chunks = [(0, 286), (287, nframes - 1)] if nframes > 287 else [(0, nframes - 1)]
boxed_v1 = WORK / "boxed-video-only-v2.mp4"
chunk_paths = []
for i, (f0, f1) in enumerate(chunks):
    out = REMO / "out" / f"ep023-boxed-1080p-v2-chunk{i}.mp4"
    chunk_paths.append(out)
    run(["npx", "remotion", "render", "Boxed", str(out),
         "--props", json.dumps({"accent": "#F59E0B"}),
         "--browser-executable", BROWSER,
         "--concurrency=1", "--crf=18", "--frames", f"{f0}-{f1}", "--muted"],
        cwd=str(REMO))
    p = probe(out)
    print(f"  chunk {i} frames {f0}-{f1}: {p['format']['duration']}s "
          f"{p['streams'][0]['width']}x{p['streams'][0]['height']}")
concat_b = WORK / "boxed-concat-v2.txt"
concat_b.write_text("".join(f"file '{c}'\n" for c in chunk_paths))
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
     "-i", str(concat_b), "-c", "copy", str(boxed_v1)])
bp = probe(boxed_v1)
bdur = float(bp["format"]["duration"])
print(f"  boxed-video-only-v2.mp4: {bdur:.2f}s "
      f"{bp['streams'][0]['width']}x{bp['streams'][0]['height']} "
      f"{bp['streams'][0]['r_frame_rate']}fps")
assert abs(bdur - cut_dur) < 0.10, f"boxed video duration {bdur} (expected ~{cut_dur:.2f}s)"

# ============ STEP D4: black tail (if needed) + mux + loudnorm ============
print("=== STEP D4: black tail + mux + loudnorm -> delivery v2 ===")
BLACK_TAIL = TOTAL - bdur
print(f"  boxed {bdur:.3f}s -> black tail {BLACK_TAIL:.3f}s (TOTAL {TOTAL:.2f}s)")
if BLACK_TAIL > 0.01:
    black = WORK / "black-tail.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
         "-i", f"color=black:1080x1920:r=30:d={BLACK_TAIL:.2f}",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         str(black)])
    pre = WORK / "ep023-v2-pre-loudnorm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(boxed_v1), "-i", str(black),
         "-i", str(full_wav),
         "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
         "-map", "[v]", "-map", "2:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
else:
    pre = WORK / "ep023-v2-pre-loudnorm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(boxed_v1),
         "-i", str(full_wav),
         "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
final_v1 = DELIVERY / "ep023-master-1080p-v2.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(pre),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), str(final_v1)])
fp = probe(final_v1)
print(f"  v2: {fp['format']['duration']}s "
      f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
      f"{fp['streams'][0]['r_frame_rate']}fps, audio "
      f"{fp['streams'][1]['codec_name']} {fp['streams'][1]['sample_rate']}Hz")
print(f"  sha256: {sha(final_v1)}")
print(f"  size: {final_v1.stat().st_size / 1e6:.1f} MB")

# ============ STEP E: QC ============
print("=== STEP E: QC ===")
fp = probe(final_v1)
vs = fp["streams"][0]; a_s = fp["streams"][1]
dur = float(fp["format"]["duration"])
print(f"  E1 ffprobe: {dur:.2f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']}fps "
      f"audio {a_s['codec_name']} {a_s['sample_rate']}Hz")
assert abs(dur - TOTAL) < 0.05 and vs["width"] == 1080 and vs["height"] == 1920
assert vs["r_frame_rate"] == "30/1" and a_s["codec_name"] == "aac" and a_s["sample_rate"] == "48000"
r = run(["ffmpeg", "-v", "info", "-i", str(final_v1), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
import re as _re
m = _re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr)
loud = json.loads(m.group(0)) if m else {}
print(f"  E2 loudness: I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} dBTP "
      f"LRA={loud.get('input_lra')} (target I=-15.5, TP<=-1.0)")
fa = read_f32(final_v1)
fa_max = np.max(np.abs(fa), axis=1)
print("  E3 final exact-silence gaps (expect <0.01):")
for t0, t1 in SILENCE_EXACT:
    mx, rms = region_stats(fa_max, t0, t1)
    zr, worst = silence_check(fa_max, t0, t1)
    print(f"    silence {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f} "
          f"zone_rms {zr:.4f} worst-bucket {worst:.4f}")
    assert zr < 0.01 and worst < 0.01, (f"final silence zone {t0}-{t1} not clean: "
                                        f"zone_rms {zr:.4f} worst {worst:.4f}")
print("  E3 final speech windows:")
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"    speech {label:14s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03
print("  E3b final vs dialogue mix correlation (expect >0.90):")
mix_mono = np.max(np.abs(mix), axis=1)
corr_rows = []
for label, (t0, t1) in VOICE_SPANS.items():
    x = fa_max[int(t0 * SR):int(t1 * SR)].astype(np.float64)
    y = mix_mono[int(t0 * SR):int(t1 * SR)].astype(np.float64)
    c = float(np.corrcoef(x, y)[0, 1])
    cs = float(np.corrcoef(x, np.sign(y))[0, 1])
    corr_rows.append((label, t0, t1, c, cs))
    print(f"    {label:14s} {t0:5.2f}-{t1:5.2f}s: corr={c:.3f} corr_vs_sign={cs:.3f}")
    assert c > 0.90, f"audio path scrambled in {label}: corr {c:.3f}"
print("  E3c final SFX zone (Laugh Track 1):")
mx, rms = region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)
print(f"    laugh: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.1, "Laugh Track 1 missing on final"
print("  E3d final bark zone (dog bark SFX x2, before 'Bà ơi!'):")
bark_rows = []
for i, bt in enumerate(BARK_MASTER):
    mx, rms = region_stats(fa_max, bt, bt + BARK_LEN)
    bark_rows.append((i + 1, bt, mx, rms))
    print(f"    bark {i + 1}: {bt:.2f}-{(bt + BARK_LEN):.2f}s max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2, f"bark {i + 1} missing on final (max {mx:.4f})"
# bark must not bleed into the 'Bà ơi!' line: gap between bark2 end and voice start
gap_end = VOICE_SPANS["Bao sh040"][0]
gap_mx, gap_rms = region_stats(fa_max, BARK_MASTER[1] + BARK_LEN, gap_end)
print(f"    gap bark2-end -> 'Bà ơi!' ({BARK_MASTER[1] + BARK_LEN:.2f}-{gap_end:.2f}s): "
      f"max {gap_mx:.4f} rms {gap_rms:.4f}")
assert gap_mx < 0.05, f"bark bleeds into 'Bà ơi!' (gap max {gap_mx:.4f})"
print("  E4 voice ends on final vs SRT cue ends (50ms envelope, thr 0.02):")
win = SR // 20
def env_end(t0, t1):
    a = fa_max[int(t0 * SR):int(min(t1, TOTAL) * SR)]
    rs = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    above = np.where(rs > 0.02)[0]
    if len(above) == 0:
        return None
    return t0 + (above[-1] + 1) * 0.05
voice_ends = []
for i, (lines, t0, t1) in enumerate(SRT_CUES, 1):
    e = env_end(t0, t1 + 0.05)
    voice_ends.append(e)
    print(f"    cue {i}: SRT end {t1:.2f}s, measured voice end "
          f"{e if e is None else round(e, 2)}s")
    assert e is not None and abs(e - t1) <= 0.15, f"cue {i} voice end mismatch: {e} vs {t1}"
print("  E5 frame means (mid-shot / cuts / voice-mid):")
grab_times = {"mid sh010": 2.25, "mid sh020": 5.39, "mid sh030": 8.21,
              "mid sh040": 10.85, "mid sh050": 12.46,
              "cut 4.4": 4.40, "cut 4.6": 4.60, "cut 6.2": 6.18, "cut 6.4": 6.38,
              "cut 10.1": 10.05, "cut 10.2": 10.25, "cut 11.5": 11.45, "cut 11.6": 11.65,
              "voice sh010": 2.80, "voice sh020": 5.30, "voice sh030": 8.10,
              "voice sh040": 11.00, "voice sh050": 12.35}
frame_means = {}
for name, t in grab_times.items():
    m = frame_mean(final_v1, t)
    frame_means[name] = m
    print(f"    {name:14s} t={t:5.2f}s mean {m:.1f}")
    assert m > 5.0, f"frame {name} at {t}s looks black (mean {m})"
print("  E6 contact sheet:")
sheet = Image.new("RGB", (216 * 5, 384 * 4), (0, 0, 0))
for i, (name, t) in enumerate(grab_times.items()):
    tmp = WORK / f"qc-frame-{i:02d}.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v1),
         "-frames:v", "1", str(tmp)])
    im = Image.open(tmp).resize((216, 384))
    sheet.paste(im, ((i % 5) * 216, (i // 5) * 384))
    tmp.unlink()
sheet_path = WORK / "qc-contact-sheet-v2.png"
sheet.save(sheet_path)
print(f"    -> {sheet_path} (grid order: {list(grab_times.keys())})")
print("  E7 bottom-edge check (last row mean, mid-shot frames):")
for name, t in [("sh010", 2.25), ("sh020", 5.39), ("sh030", 8.21), ("sh040", 10.85), ("sh050", 12.46)]:
    tmp = WORK / "qc-edge-tmp.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v1),
         "-frames:v", "1", str(tmp)])
    arr = np.asarray(Image.open(tmp).convert("L"))
    print(f"    {name}: last-row mean {float(arr[-1].mean()):.1f}, frame mean {float(arr.mean()):.1f}")
    tmp.unlink()
print("  E8 accent highlight (#F59E0B) at each cue tail (voice end - 0.05s):")
def accent_px(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v1),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8).reshape(-1, 1080, 3).astype(int)
    m = (np.abs(a[:, :, 0] - 245) < 40) & (np.abs(a[:, :, 1] - 158) < 40) & (np.abs(a[:, :, 2] - 11) < 40)
    return int(m.sum())
accent_rows = []
for i, (lines, t0, t1) in enumerate(SRT_CUES, 1):
    n = accent_px(t1 - 0.05)
    accent_rows.append((i, t1 - 0.05, n))
    print(f"    cue {i} tail t={t1 - 0.05:.2f}s: accent px {n}")
    assert n > 1000, f"cue {i}: no accent highlight at tail (px {n})"
print("  QC E1-E8 PASSED")

# ============ STEP F: report ============
print("=== STEP F: report ===")
v1_sha = sha(final_v1)
v1_size_mb = final_v1.stat().st_size / 1e6
loud_i = loud.get("input_i", "?")
loud_tp = loud.get("input_tp", "?")
from collections import Counter
methods = Counter(m for _, _, _, m in word_rows)

report = f"""# ep023 master v2 — build report (2026-12-06)

## Lệnh dựng
Richard duyệt sh030 v3 (22:58 06/12 'chấp nhận đc') + lệnh dựng master v2.
Luật cắt sát 05/12: bỏ khoảng thừa sau khi thoại/hành động dứt, không giữ slot 8s.
Thay đổi so với v1: sh030 lồng V3 (không atempo); sh020 giữ take002 đã lồng
(Richard xem take003 sạch nhưng CHỌN quay lại take002 22:34 — CHẤP NHẬN chữ
giả Veo); sh040 thêm tiếng sủa SFX x2 trước 'Bà ơi!' (lệnh trực tiếp 22:14).

## Cắt sát (trim theo tiếng nói, đo trên clip gốc)
| Shot | File | Trim (clip-local) | Thoại (master) | Đoạn video |
|---|---|---|---|---|
| sh010 | sh010-take001.mp4 (native) | 0.00-4.50 | My 1.36-4.32 | 4.50s |
| sh020 | sh020-take002-dubbed.mp4 | 3.76-5.54 | Báo 4.65-5.98 | 1.78s |
| sh030 | sh030-take001-dubbed.mp4 (V3) | 1.35-5.22 | My 6.44-9.85 | 3.87s |
| sh040 | sh040-take001-dubbed.mp4 | 3.90-5.30 | Báo 10.79-11.24 (+ sủa 10.30, 10.55) | 1.40s |
| sh050 | sh050-take002-dubbed.mp4 | 0.74-2.55 | My 11.70-13.06 | 1.81s |
Video {TOTAL_VIDEO:.2f}s, hard cut. Không giữ slot 8s/clip.

## Crop watermark Veo
- Tất cả 5 shot (720p): crop=608:1080:40:0 (x 40..648, y 0..1080) — chuẩn
  ep021, Richard chốt crop chuẩn 14:32 ('ổn, để vậy ok' — nhìn cân hơn).
  Mõm chó lạ ở góc phải dưới sh010 CỨ GIỮ theo chốt (không crop rộng).
- Scale 1080x1920 lanczos, fps 30, libx264 crf 18. Crop TRƯỚC lớp phụ đề.
- Nối clip bằng concat FILTER (không dùng demuxer+copy).

## Audio
- Dialogue mix numpy: sh010 native trích từ clip (0.00-4.50s, peak
  {nat_peak:.3f}) + 4 mix clone từ
  edit/dub-qc-ep023/mixes/ (sh030 dùng sh030-mix-v3.wav; không trích lại từ
  clip dubbed — bớt 1 vòng AAC). 0 atempo. Mix tag 3 IEEE float; read-back
  diff {tag_diff:.5f}; L-R per region (xem log STEP B). peak mix {float(np.max(np.abs(mix))):.3f}.
- TẮT HẲN tiếng Veo gốc ở 4 shot lồng (mute, không ducking). sh010 giữ
  tiếng gốc (nữ miền Bắc, Richard chốt 13:42).
- Dog bark SFX x2 `edit/bark-sfx/dog-bark-single-cc0.mp3` (Freesound 277058
  'Single Dog Bark' by kwahmah_02, CC0, https://freesound.org/people/kwahmah_02/sounds/277058/):
  mono-ized, gain {BARK_GAIN}, 0.22s mỗi tiếng, đặt ở master {BARK_MASTER[0]:.2f}s
  và {BARK_MASTER[1]:.2f}s (clip-local sh040 {BARK_CLIP_LOCAL[0]:.2f}s, {BARK_CLIP_LOCAL[1]:.2f}s),
  ngay trước câu 'Bà ơi!' ({VOICE_SPANS['Bao sh040'][0]:.2f}s), không đè lên câu nói.
  LỆCH LUẬT REPO (ghi rõ): AGENTS.md chỉ cho SFX ở cú twist cuối tập — tiếng
  sủa sh040 là LỆNH TRỰC TIẾP của Richard (22:14 'Giữ lời nói, thêm tiếng sủa').
- Laugh Track 1 `laugh-track-1-ccby.mp3` (LittleRainySeasons, CC BY,
  Freesound 395410, https://freesound.org/s/395410/): onset {l_on:.2f}s,
  peak {l_peak:.3f}, stem {l_stem:.2f}s, nghe {s0 / SR:.2f}-{s1 / SR:.2f}s
  (ngay sau câu 'Đây, bánh đây!' — cú twist cuối sh050).
  Không nhạc nền, không SFX khác ngoài tiếng sủa sh040 + laugh cuối tập.
- Full audio `edit/build1080p/full-audio-v2.wav` (tag 3, read-back {tag_diff2:.5f}).

## SRT v2 — `delivery/ep023-subtitles-v2.srt` (5 cue)
"""
for i, (lines, t0, t1) in enumerate(SRT_CUES, 1):
    report += f"{i}. {t0:.2f}–{t1:.2f}s — {' / '.join(lines)}\n"
report += f"""
## Word timings Remotion (32 từ, faster-whisper BASE, map theo THỨ TỰ từ)
- whisper: {methods.get('whisper', 0)} từ; even-split (fallback): {methods.get('even-split', 0)} từ.
- Text ASR bỏ qua hoàn toàn (nghe câu ngắn sai — artifact đã chứng minh).
- Từ đầu mỗi câu = energy onset, từ cuối = voice end.
- Input ep022 v2 đã backup: `{backup_dir}` (captions.json, cut.mp4, meta.json).
- Render Boxed chunked 0-286/287-{nframes - 1}, --concurrency=1 --muted --crf=18,
  accent #F59E0B, chrome-headless-shell 131 -> `edit/build1080p/boxed-video-only-v2.mp4`
  ({bdur:.2f}s).

## File giao
- `delivery/ep023-master-1080p-v2.mp4` — sha256 `{v1_sha}`, {v1_size_mb:.1f} MB,
  {TOTAL:.2f}s, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz, loudness {loud_i} LUFS,
  TP {loud_tp} dBTP.
- `delivery/ep023-subtitles-v2.srt` — 5 cue, UTF-8 không BOM, <=2 dòng/cue.

## QC (E1-E8, trong script)
- E1 ffprobe: {TOTAL:.2f}s 1080x1920 30fps AAC 48kHz — PASS.
- E2 loudness: I={loud_i} LUFS TP={loud_tp} dBTP (target I=-15.5, TP<=-1.0).
- E3 vùng im trên final: zone RMS <0.01, 50ms bucket <0.01 (3 khoảng giữa
  câu: 5.98-6.44, 9.85-10.30, 11.24-11.70); cửa thoại có tiếng; corr(final, mix)
  từng cửa thoại:
"""
for label, t0, t1, c, cs in corr_rows:
    report += f"  - {label}: corr={c:.3f} (vs sign={cs:.3f})\n"
report += f"""- E3c Laugh Track 1 trên final: max {region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)[0]:.4f}
  (nghe {LAUGH_AUDIBLE:.2f}-{LAUGH_AUDIBLE + 2.10:.2f}s); video hết {TOTAL_VIDEO:.2f}s,
  phần còn lại là black tail + laugh.
- E3d Dog bark SFX x2 trên final: """ + ", ".join(
    f"bark {i}: max {mx:.4f} rms {rms:.4f}" for i, _t, mx, rms in bark_rows) + f"""
  (đặt {BARK_MASTER[0]:.2f}s, {BARK_MASTER[1]:.2f}s, trước 'Bà ơi!' {VOICE_SPANS['Bao sh040'][0]:.2f}s,
  không đè lên câu nói; gap bark2-end -> voice max {gap_mx:.4f}).
- E4 voice end đo trên final khớp SRT cue end trong 0.15s (5/5 cue).
- E5 frame mean mid-shot/cut/voice-mid đều >5.0 (không frame đen).
- E6 contact sheet: `edit/build1080p/qc-contact-sheet-v2.png` ({len(grab_times)} frame).
- E7 bottom-edge check: xem báo cáo log (last-row mean từng shot).
- E8 accent highlight #F59E0B ở đuôi mỗi cue: >1000px (5/5 cue).
- Watermark: đã crop (xem mục Crop); cần so sánh trực quan contact sheet
  để khẳng định không còn dấu vết sparkle/text ở góc phải dưới.

## KHIẾM KHUYẾT ĐÃ BIẾT — chữ giả Veo ở sh020 (known, ACCEPTED by owner)
- sh020 take002 có chữ giả do Veo tự sinh: `....đậng : huội lấ quờ lệy nhứm....`
  (chữ trắng viền đen, vô nghĩa), hiện toàn bộ đoạn master dùng (master
  4.50–6.28s), vị trí x~150–980, y~1660–1740 (dưới caption, trên lông chó).
- Richard đã xem take003 SẠCH (không chữ giả, clip e74ccf33) nhưng CHỌN quay
  lại take002 đã lồng (22:34 'ko ổn bằng lồng') — tức CHẤP NHẬN chữ giả để
  giữ khẩu hình/giọng lồng của take002. KHÔNG thử blur/delogo, KHÔNG gen lại.
  Bằng chứng: edit/build1080p/qc-defect-sh020/ (từ v1).
"""
(WORK / "build-report-v2.md").write_text(report, encoding="utf-8")
print("  -> edit/build1080p/build-report-v2.md")

print(f"\nDONE: delivery/ep023-master-1080p-v2.mp4 ({v1_size_mb:.1f} MB, sha {v1_sha})")
print(f"      delivery/ep023-subtitles-v2.srt")
