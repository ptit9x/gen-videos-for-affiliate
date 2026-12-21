#!/usr/bin/env python3
"""Build ep024 master v1 — tight-cut assembly of 8 approved dubbed takes.

Richard approved all 8 dubbed shots (sh010/sh030 take003 13:13 07/12 +
6 take001 09:13 07/12) and ordered the master ("duyệt, lồng giọng cho khớp"
-> dub done -> master).

Template: ep023 master v3 (build_ep023_master_v3.py) — same crop, laugh
track, loudnorm. Differences vs ep023:
- Output 720x1280 (per task spec), NOT 1080x1920. Source clips are 720x1280,
  so crop 608:1080:40:0 then scale 720:1280 (same 9:16 ratio).
- NO Remotion captions / SRT in v1 (task spec does not call for them;
  manifest says crop BEFORE the subtitle layer "if one exists" — none
  exists in v1). Flagged in the build report for a possible v1.1.
- SFX at the sh080 punchline: sad trombone (Freesound 73581, Benboncan,
  CC BY 4.0) right after Bao's last line, then Laugh Track 1 over the
  reaction beats. No bark SFX here (ep023's bark was a direct order for
  that episode's 'Bà ơi!' only).

Master rules (CHOT 05/12): CUT TIGHT to the voice/action — drop dead
head/tail, hard cuts only. sh010 keeps exactly 5.92s (Richard 13:02:
cut the last 2s of the 7.92s clip).

Inputs (all dubbed, native muted, SHA-verified in STEP 0):
- sh010-take003-dubbed.mp4 (My, 13w): speech 0.80-4.55s
- sh020-take001-dubbed.mp4 (Bao, 8w): speech 0.30-1.85s
- sh030-take003-dubbed.mp4 (My, 5w): speech 1.10-3.00s
- sh040-take001-dubbed.mp4 (Bao, 12w): speech 1.30-4.70s
- sh050-take001-dubbed.mp4 (My, 7w): speech 2.00-5.70s
- sh060-take001-dubbed.mp4 (Bao, 10w): speech 1.30-3.90s
- sh070-take001-dubbed.mp4 (My, 10w): speech 1.40-4.75s
- sh080-take001-dubbed.mp4 (Bao, 9w): speech 1.70-4.45s
Speech spans measured from the mix WAVs (50ms energy envelope, thr 0.02).

Trims (in = onset - 0.15s, out = end + 0.30s; sh010 per Richard's order):
- sh010 0.00-5.92, sh020 0.15-2.15, sh030 0.95-3.30, sh040 1.15-5.00,
  sh050 1.85-6.00, sh060 1.15-4.20, sh070 1.25-5.05, sh080 1.55-4.75,
  sh090 (tail sh070) 5.05-6.55, sh100 (tail sh080) 4.75-6.25.
  Video total 31.32s.
Crop: crop=608:1080:40:0 (x 40..648, y 0..1080) on ALL shots (ep021 standard,
Richard chốt crop chuẩn). Scale 720x1280 lanczos, fps 30.
Audio: dialogue mix in numpy from edit/dub-qc-ep024/mixes/ (the same mixes
the dubbed files were muxed from — no extra AAC round-trip);
+ sad trombone SFX after the sh080 punchline + Laugh Track 1 at the end.
Loudnorm I=-15.5:TP=-1.0:LRA=11.

RUN WITH: python3 edit/build_ep024_master_v1.py
OUTPUT: edit/ep024-master-v1.mp4
"""
import hashlib, json, pathlib, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep024-ai-bay")
GEN = EP / "generated"
MIXES = EP / "edit" / "dub-qc-ep024" / "mixes"
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
TROMBONE = EP / "edit" / "sfx" / "sad-trombone-benboncan-73581.mp3"
SR = 48000

EXPECTED_SHA = {
    "sh010-take003-dubbed.mp4": "98a982a6",
    "sh020-take001-dubbed.mp4": "1b9947c1",
    "sh030-take003-dubbed.mp4": "3fc490db",
    "sh040-take001-dubbed.mp4": "9f8c7835",
    "sh050-take001-dubbed.mp4": "87f6128b",
    "sh060-take001-dubbed.mp4": "da47fe3a",
    "sh070-take001-dubbed.mp4": "379573b3",
    "sh080-take001-dubbed.mp4": "dae8f856",
}

# (shot, source, trim_in, trim_out, crop) — clip-local seconds
SEGMENTS = [
    ("sh010", "sh010-take003-dubbed.mp4", 0.00, 5.92, "crop=608:1080:40:0"),
    ("sh020", "sh020-take001-dubbed.mp4", 0.15, 2.15, "crop=608:1080:40:0"),
    ("sh030", "sh030-take003-dubbed.mp4", 0.95, 3.30, "crop=608:1080:40:0"),
    ("sh040", "sh040-take001-dubbed.mp4", 1.15, 5.00, "crop=608:1080:40:0"),
    ("sh050", "sh050-take001-dubbed.mp4", 1.85, 6.00, "crop=608:1080:40:0"),
    ("sh060", "sh060-take001-dubbed.mp4", 1.15, 4.20, "crop=608:1080:40:0"),
    ("sh070", "sh070-take001-dubbed.mp4", 1.25, 5.05, "crop=608:1080:40:0"),
    ("sh080", "sh080-take001-dubbed.mp4", 1.55, 4.75, "crop=608:1080:40:0"),
    ("sh090", "sh070-take001-dubbed.mp4", 5.05, 6.55, "crop=608:1080:40:0"),
    ("sh100", "sh080-take001-dubbed.mp4", 4.75, 6.25, "crop=608:1080:40:0"),
]
# mix source per segment (reaction beats reuse the same clip's mix — silent tail)
MIX_SRC = {"sh010": "sh010-mix.wav", "sh020": "sh020-mix.wav",
           "sh030": "sh030-mix.wav", "sh040": "sh040-mix.wav",
           "sh050": "sh050-mix.wav", "sh060": "sh060-mix.wav",
           "sh070": "sh070-mix.wav", "sh080": "sh080-mix.wav",
           "sh090": "sh070-mix.wav", "sh100": "sh080-mix.wav"}
OFFSETS = {}
_t = 0.0
for shot, _f, a, b, _c in SEGMENTS:
    OFFSETS[shot] = _t
    _t += b - a
TOTAL_VIDEO = _t  # 31.32

# voice spans in MASTER seconds (clip-local speech + offset - trim_in)
VOICE_SPANS = {
    "My sh010": (0.80, 4.55),
    "Bao sh020": (OFFSETS["sh020"] + 0.15, OFFSETS["sh020"] + 1.70),
    "My sh030": (OFFSETS["sh030"] + 0.15, OFFSETS["sh030"] + 2.05),
    "Bao sh040": (OFFSETS["sh040"] + 0.15, OFFSETS["sh040"] + 3.55),
    "My sh050": (OFFSETS["sh050"] + 0.15, OFFSETS["sh050"] + 3.85),
    "Bao sh060": (OFFSETS["sh060"] + 0.15, OFFSETS["sh060"] + 2.75),
    "My sh070": (OFFSETS["sh070"] + 0.15, OFFSETS["sh070"] + 3.50),
    "Bao sh080": (OFFSETS["sh080"] + 0.15, OFFSETS["sh080"] + 2.90),
}
LINE_WORDS = {
    "My sh010": ["Báo,", "chị", "mới", "ra", "ngoài", "có", "năm", "phút", "mà", "ai", "bày", "ra", "đây?"],
    "Bao sh020": ["Chị", "muốn", "nghe", "tên", "hay", "nghe", "lý", "do?"],
    "My sh030": ["Rồi,", "lý", "do", "là", "gì?"],
    "Bao sh040": ["Chị", "vứt", "hộp", "gà", "không", "kiểm", "tra", "nên", "em", "sợ", "còn", "sót."],
    "My sh050": ["Thế", "kiểm", "tra", "xong", "sao", "không", "dọn?"],
    "Bao sh060": ["Em", "tìm", "thấy", "chổi", "rồi", "nên", "đợi", "chị", "về", "thôi."],
    "My sh070": ["Khoan,", "em", "bày", "mà", "chị", "dọn", "thì", "em", "làm", "gì?"],
    "Bao sh080": ["Em", "trông", "chị", "vì", "sợ", "chị", "lại", "vứt", "phí."],
}
# inter-line gaps that must be exactly silent in the dialogue mix
SILENCE_EXACT = [
    (4.55, 6.07), (7.62, 8.07), (9.97, 10.42), (13.82, 14.27),
    (17.97, 18.42), (21.02, 21.47), (24.82, 25.27),
]
TROMBONE_AUDIBLE = 28.12   # 0.10s after sh080 line ends (28.02)
LAUGH_AUDIBLE = TOTAL_VIDEO - 0.50  # 30.82s, over the last reaction beat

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

def onset_s(src, thresh=0.05, bucket_ms=10):
    a = read_f32(src, ch=1)
    win = int(SR * bucket_ms / 1000)
    rms = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    idx = int(np.argmax(rms > thresh))
    return idx * bucket_ms / 1000.0, float(np.max(np.abs(a)))

# ============ STEP 0: verify inputs ============
print("=== STEP 0: verify inputs (SHA) ===")
WORK.mkdir(parents=True, exist_ok=True)
for fn, want in EXPECTED_SHA.items():
    p = GEN / fn
    assert p.exists(), f"MISSING input: {p}"
    got = sha(p)[:8]
    assert got == want, f"SHA MISMATCH {fn}: got {got}, want {want}"
    print(f"  {fn}: sha {got} OK")
for shot, fn, a, b, _c in SEGMENTS:
    print(f"  {shot}: {fn} trim [{a:.2f}-{b:.2f}] = {b - a:.2f}s")
    assert (MIXES / MIX_SRC[shot]).exists(), f"MISSING mix: {MIX_SRC[shot]}"
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
assert TROMBONE.exists(), f"MISSING trombone SFX: {TROMBONE}"
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s "
      f"{lp['streams'][0]['sample_rate']}Hz {lp['streams'][0]['channels']}ch")
tp = probe(TROMBONE)
print(f"  Sad trombone: {float(tp['format']['duration']):.2f}s "
      f"{tp['streams'][0]['sample_rate']}Hz {tp['streams'][0]['channels']}ch")
print(f"  TOTAL_VIDEO={TOTAL_VIDEO:.2f}s offsets: {OFFSETS}")

# ============ STEP A: video segments (trim + crop + scale + fps 30) ============
print("=== STEP A: video segments (trim + crop 608:1080:40:0 + scale 720x1280 + fps 30) ===")
seg_inputs = []
for shot, fn, a, b, crop in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(GEN / fn),
         "-vf", f"trim=start={a:.2f}:end={b:.2f},setpts=PTS-STARTPTS,"
                f"{crop},scale=720:1280:flags=lanczos,fps=30,setsar=1",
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

# ============ STEP B: dialogue mix (numpy, from dub mixes) ============
print("=== STEP B: dialogue mix (8 clone mixes, sliced to trims) ===")
mix = np.zeros((int(TOTAL_VIDEO * SR), 2), dtype=np.float32)
for shot, fn, a, b, _c in SEGMENTS:
    d, sr, ch = wav_read_f32(MIXES / MIX_SRC[shot])
    assert sr == 48000 and ch == 2
    seg = d[int(a * SR):int(b * SR)]
    off = OFFSETS[shot]
    st = int(round(off * SR))
    en = st + len(seg)
    assert en <= len(mix), (shot, en, len(mix))
    mix[st:en] += seg
    print(f"  {shot} mix: placed {off:.2f}-{off + (b - a):.2f}s "
          f"peak {float(np.max(np.abs(seg))):.3f}")
dialogue_wav = WORK / "dialogue-31.32s-v1.wav"
wav_write_f32(dialogue_wav, mix, SR)
d_py, _, _ = wav_read_f32(dialogue_wav)
d_ff = read_f32(dialogue_wav)
assert d_py.shape == d_ff.shape
tag_diff = float(np.max(np.abs(d_py - d_ff)))
print(f"  tag check: ffmpeg vs wave read-back max diff {tag_diff:.5f}")
assert tag_diff < 0.001, f"float32 wav tag bug: diff {tag_diff}"
d = d_ff
mono_max = np.max(np.abs(d), axis=1)
print("  L-R diff per region (max|L-R|, clone mixes must be ~0):")
for label, (t0, t1) in VOICE_SPANS.items():
    seg_lr = float(np.max(np.abs(d[int(t0 * SR):int(t1 * SR), 0]
                                  - d[int(t0 * SR):int(t1 * SR), 1])))
    print(f"    {label:14s} {t0:5.2f}-{t1:5.2f}s: {seg_lr:.5f}")
    assert seg_lr < 0.01, f"clone mix {label} not dual-mono: {seg_lr}"
print("  exact-silence gaps (expect zone RMS <0.01, bucket <0.01):")
for t0, t1 in SILENCE_EXACT:
    mx, rms = region_stats(mono_max, t0, t1)
    zr, worst = silence_check(mono_max, t0, t1)
    print(f"    silence {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f} "
          f"zone_rms {zr:.4f} worst-bucket {worst:.4f}")
    assert zr < 0.01 and worst < 0.01, (f"silence zone {t0}-{t1} not clean: "
                                        f"zone_rms {zr:.4f} worst {worst:.4f}")
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  speech {label:14s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03, f"speech window {label} too quiet"
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f}")

# ============ STEP C: full audio (trombone + laugh) ============
print("=== STEP C: full audio (sad trombone + Laugh Track 1) ===")
t_on, t_peak = onset_s(TROMBONE)
t_stem = TROMBONE_AUDIBLE - t_on
t_seg = read_f32(TROMBONE)
# mono-ize (mean of channels) + gain: trombone preview peak ~0.9; aim ~0.55
t_mono = (t_seg[:, 0].astype(np.float64) * 0.5 + t_seg[:, 1].astype(np.float64) * 0.5)
t_mono = t_mono.astype(np.float32)
t_gain = 0.60
print(f"  Trombone: onset {t_on:.2f}s peak {t_peak:.3f} -> stem {t_stem:.2f}s "
      f"audible {TROMBONE_AUDIBLE:.2f}-{(t_stem + len(t_mono) / SR):.2f}s gain {t_gain}")
l_on, l_peak = onset_s(LAUGH1)
l_stem = LAUGH_AUDIBLE - l_on
l_seg = read_f32(LAUGH1)
laugh_end = l_stem + len(l_seg) / SR
TOTAL = round(max(laugh_end, t_stem + len(t_mono) / SR) + 0.005, 2)
full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(mix)] = mix
s0t = int(round(t_stem * SR))
s1t = min(len(full), s0t + len(t_mono))
full[s0t:s1t, 0] += t_mono[:s1t - s0t] * t_gain
full[s0t:s1t, 1] += t_mono[:s1t - s0t] * t_gain
print(f"  Trombone placed {s0t / SR:.2f}-{s1t / SR:.2f}s "
      f"(peak in mix {float(np.max(np.abs(t_mono))) * t_gain:.3f})")
s0 = int(round(l_stem * SR))
s1 = min(len(full), s0 + len(l_seg))
full[s0:s1] += l_seg[:s1 - s0]
print(f"  Laugh Track 1 onset {l_on:.2f}s peak {l_peak:.3f} -> stem {l_stem:.2f}s "
      f"audible {s0 / SR:.2f}-{s1 / SR:.2f}s")
print(f"  TOTAL={TOTAL:.2f}s (video {TOTAL_VIDEO:.2f}s + black tail {TOTAL - TOTAL_VIDEO:.2f}s)")
full_wav = WORK / "full-audio-v1.wav"
wav_write_f32(full_wav, full, SR)
f_py, _, _ = wav_read_f32(full_wav)
f_ff = read_f32(full_wav)
assert f_py.shape == f_ff.shape
tag_diff2 = float(np.max(np.abs(f_py - f_ff)))
print(f"  tag check (full audio): {tag_diff2:.5f}")
assert tag_diff2 < 0.001
print(f"  full peak: {float(np.max(np.abs(full))):.3f}")

# ============ STEP D: black tail + mux + loudnorm ============
print("=== STEP D: black tail + mux + loudnorm -> edit/ep024-master-v1.mp4 ===")
BLACK_TAIL = TOTAL - cut_dur
print(f"  cut {cut_dur:.3f}s -> black tail {BLACK_TAIL:.3f}s (TOTAL {TOTAL:.2f}s)")
final_v1 = EP / "edit" / "ep024-master-v1.mp4"
if BLACK_TAIL > 0.01:
    black = WORK / "black-tail.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
         "-i", f"color=black:720x1280:r=30:d={BLACK_TAIL:.2f}",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         str(black)])
    pre = WORK / "ep024-v1-pre-loudnorm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(cut), "-i", str(black),
         "-i", str(full_wav),
         "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
         "-map", "[v]", "-map", "2:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
else:
    pre = WORK / "ep024-v1-pre-loudnorm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(cut),
         "-i", str(full_wav),
         "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
run(["ffmpeg", "-y", "-v", "error", "-i", str(pre),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), str(final_v1)])
fp = probe(final_v1)
print(f"  v1: {fp['format']['duration']}s "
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
assert abs(dur - TOTAL) < 0.05 and vs["width"] == 720 and vs["height"] == 1280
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
print("  E3c trombone SFX zone:")
t_end = t_stem + len(t_mono) / SR
mx, rms = region_stats(fa_max, TROMBONE_AUDIBLE, min(t_end, TOTAL))
print(f"    trombone {TROMBONE_AUDIBLE:.2f}-{min(t_end, TOTAL):.2f}s: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.1, "trombone SFX missing on final"
print("  E3d laugh zone:")
mx, rms = region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)
print(f"    laugh {LAUGH_AUDIBLE:.2f}-{LAUGH_AUDIBLE + 2.10:.2f}s: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.1, "Laugh Track 1 missing on final"
print("  E4 Whisper word-complete on final master audio (16kHz):")
from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8")
a16 = read_f32(final_v1, sr=16000, ch=1)
segments, _ = model.transcribe(a16.astype(np.float32), language="vi", word_timestamps=True)
wt_all = []
for seg in segments:
    for w in (seg.words or []):
        wt_all.append((float(w.start), float(w.end), w.word))
print(f"  Whisper: {len(wt_all)} words on final master "
      f"(expected {sum(len(v) for v in LINE_WORDS.values())})")
for seg in segments:
    print(f"    [{seg.start:.2f}-{seg.end:.2f}] {seg.text}")
print("  E5 frame means (mid-shot / cuts):")
grab_times = {}
for shot, a, b in [(s, OFFSETS[s], OFFSETS[s] + (e - st))
                   for s, _f, st, e, _c in SEGMENTS]:
    grab_times[f"mid {shot}"] = (a + b) / 2
for shot in ["sh020", "sh030", "sh040", "sh050", "sh060", "sh070", "sh080", "sh090", "sh100"]:
    o = OFFSETS[shot]
    grab_times[f"cut {shot}-0.05"] = o - 0.05
    grab_times[f"cut {shot}+0.05"] = o + 0.05
frame_means = {}
for name, t in grab_times.items():
    m = frame_mean(final_v1, t)
    frame_means[name] = m
    print(f"    {name:16s} t={t:5.2f}s mean {m:.1f}")
    assert m > 5.0, f"frame {name} at {t}s looks black (mean {m})"
print("  E6 contact sheet (1fps):")
sheet_times = [i + 0.5 for i in range(int(TOTAL_VIDEO))]
cols = 6
rows = (len(sheet_times) + cols - 1) // cols
sheet = Image.new("RGB", (180 * cols, 320 * rows), (0, 0, 0))
for i, t in enumerate(sheet_times):
    tmp = WORK / f"qc-frame-{i:02d}.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v1),
         "-frames:v", "1", str(tmp)])
    im = Image.open(tmp).resize((180, 320))
    sheet.paste(im, ((i % cols) * 180, (i // cols) * 320))
    tmp.unlink()
sheet_path = WORK / "qc-contact-sheet-v1.png"
sheet.save(sheet_path)
print(f"    -> {sheet_path} ({len(sheet_times)} frames @1fps, grid {cols}x{rows})")
print("  E7 bottom-right corner check (watermark zone, mid-shot frames):")
for name, t in [("sh010", 2.96), ("sh020", 6.92), ("sh030", 9.10), ("sh040", 12.20),
                ("sh050", 16.20), ("sh060", 19.80), ("sh070", 23.22), ("sh080", 26.72),
                ("sh090", 29.07), ("sh100", 30.57)]:
    tmp = WORK / "qc-edge-tmp.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v1),
         "-frames:v", "1", str(tmp)])
    arr = np.asarray(Image.open(tmp).convert("L"))
    br = arr[-80:, -120:]
    print(f"    {name}: frame mean {float(arr.mean()):.1f}, "
          f"bottom-right 120x80 mean {float(br.mean()):.1f} max {float(br.max()):.0f}, "
          f"last-row mean {float(arr[-1].mean()):.1f}")
    tmp.unlink()

# ============ STEP F: report ============
print("=== STEP F: report ===")
v1_sha = sha(final_v1)
v1_size_mb = final_v1.stat().st_size / 1e6
loud_i = loud.get("input_i", "?")
loud_tp = loud.get("input_tp", "?")
report = f"""# ep024 master v1 — build report (2026-12-07)

## Lệnh dựng
Richard duyệt cả 8 bản lồng (sh010/sh030 take003 13:13 + 6 take001 09:13
07/12) + lệnh dựng master. Luật cắt sát 05/12: bỏ khoảng thừa sau khi
thoại/hành động dứt, không giữ slot 8s. sh010 giữ đúng 5.92s theo lệnh
Richard 13:02 (cắt 2s cuối clip 7.92s).

## Cắt sát (trim theo tiếng nói, đo trên mix WAV)
| Shot | File | Trim (clip-local) | Thoại (master) | Đoạn video |
|---|---|---|---|---|
| sh010 | sh010-take003-dubbed.mp4 | 0.00-5.92 | My 0.80-4.55 | 5.92s |
| sh020 | sh020-take001-dubbed.mp4 | 0.15-2.15 | Báo 6.07-7.62 | 2.00s |
| sh030 | sh030-take003-dubbed.mp4 | 0.95-3.30 | My 8.07-9.97 | 2.35s |
| sh040 | sh040-take001-dubbed.mp4 | 1.15-5.00 | Báo 10.42-13.82 | 3.85s |
| sh050 | sh050-take001-dubbed.mp4 | 1.85-6.00 | My 14.27-17.97 | 4.15s |
| sh060 | sh060-take001-dubbed.mp4 | 1.15-4.20 | Báo 18.42-21.02 | 3.05s |
| sh070 | sh070-take001-dubbed.mp4 | 1.25-5.05 | My 21.47-24.82 | 3.80s |
| sh080 | sh080-take001-dubbed.mp4 | 1.55-4.75 | Báo 25.27-28.02 | 3.20s |
| sh090 | sh070-take001-dubbed.mp4 (đuôi) | 5.05-6.55 | không thoại | 1.50s |
| sh100 | sh080-take001-dubbed.mp4 (đuôi) | 4.75-6.25 | không thoại | 1.50s |
Video {TOTAL_VIDEO:.2f}s, hard cut. sh090: My dừng tay cầm chổi, nhìn về
phía Báo ngoài hình (đuôi sh070, đã soi frame 5.5/6.5/7.5s — tư thế giữ
nguyên, dùng được). sh100: Báo nằm yên, mắt lim dim (đuôi sh080, đã soi
frame 5.0/6.5/7.5s — nằm yên, mắt không nhắm hẳn như mô tả manifest nhưng
vẫn là nhịp nằm nghỉ, dùng được).

## Crop watermark Veo
- Tất cả 10 đoạn (720p): crop=608:1080:40:0 (x 40..648, y 0..1080) — chuẩn
  ep021, Richard chốt crop chuẩn. Scale 720x1280 lanczos, fps 30,
  libx264 crf 18. Crop TRƯỚC lớp phụ đề (v1 chưa có phụ đề).
- Nối clip bằng concat FILTER (không dùng demuxer+copy).

## Audio
- Dialogue mix numpy từ edit/dub-qc-ep024/mixes/ (đúng mix đã mux vào file
  dubbed — không trích lại từ clip, bớt 1 vòng AAC). 0 atempo thêm ở master.
  Mix tag 3 IEEE float; read-back diff {tag_diff:.5f}; L-R per region <0.01
  (dual-mono). peak mix {float(np.max(np.abs(mix))):.3f}.
- TẮT HẲN tiếng Veo gốc ở cả 8 shot (mute, không ducking — native không có
  đường vào file dubbed).
- Sad trombone SFX `edit/sfx/sad-trombone-benboncan-73581.mp3`
  (Freesound 73581 'Sad Trombone.wav' by Benboncan, CC BY 4.0,
  https://freesound.org/people/Benboncan/sounds/73581/):
  preview HQ mp3 3.86s, 44.1kHz stereo, mono-ized, gain {t_gain},
  onset {t_on:.2f}s, nghe {TROMBONE_AUDIBLE:.2f}-{(t_stem + len(t_mono) / SR):.2f}s
  — ngay sau câu chốt sh080 ('...lại vứt phí.' dứt 28.02s), trên nhịp sh090.
- Laugh Track 1 `laugh-track-1-ccby.mp3` (LittleRainySeasons, CC BY,
  Freesound 395410, https://freesound.org/s/395410/): onset {l_on:.2f}s,
  peak {l_peak:.3f}, stem {l_stem:.2f}s, nghe {s0 / SR:.2f}-{s1 / SR:.2f}s
  (trên nhịp sh100 + đuôi đen). Không nhạc nền, không SFX khác.
- Full audio `edit/build-v1/full-audio-v1.wav` (tag 3, read-back {tag_diff2:.5f}).

## File giao
- `edit/ep024-master-v1.mp4` — sha256 `{v1_sha}`, {v1_size_mb:.1f} MB,
  {TOTAL:.2f}s, 720x1280, 30fps, H.264 yuv420p, AAC 48kHz, loudness {loud_i} LUFS,
  TP {loud_tp} dBTP. Video {TOTAL_VIDEO:.2f}s + black tail {TOTAL - TOTAL_VIDEO:.2f}s.
- KHÔNG có phụ đề burn-in / SRT trong v1 (task spec không yêu cầu; pipeline
  repo mặc định có Remotion BasicCaptions + .srt — nếu Richard muốn thì làm
  v1.1 từ cut.mp4 đã có trong edit/build-v1/).

## QC (E1-E7, trong script; xem log)
- E1 ffprobe: {TOTAL:.2f}s 720x1280 30fps AAC 48kHz — PASS.
- E2 loudness: I={loud_i} LUFS TP={loud_tp} dBTP (target I=-15.5, TP<=-1.0).
- E3 vùng im trên final: zone RMS <0.01, 50ms bucket <0.01 (7 khoảng giữa
  câu); cửa thoại có tiếng; corr(final, mix) từng cửa thoại:
"""
for label, t0, t1, c, cs in corr_rows:
    report += f"  - {label}: corr={c:.3f} (vs sign={cs:.3f})\n"
report += f"""- E3c Sad trombone trên final: max {region_stats(fa_max, TROMBONE_AUDIBLE, min(t_end, TOTAL))[0]:.4f}
  (nghe {TROMBONE_AUDIBLE:.2f}-{min(t_end, TOTAL):.2f}s).
- E3d Laugh Track 1 trên final: max {region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)[0]:.4f}
  (nghe {LAUGH_AUDIBLE:.2f}-{LAUGH_AUDIBLE + 2.10:.2f}s); video hết {TOTAL_VIDEO:.2f}s,
  phần còn lại là black tail + laugh.
- E4 Whisper trên final: {len(wt_all)} từ (kỳ vọng {sum(len(v) for v in LINE_WORDS.values())}).
- E5 frame mean mid-shot/cut đều >5.0 (không frame đen).
- E6 contact sheet: `edit/build-v1/qc-contact-sheet-v1.png` ({len(sheet_times)} frame @1fps).
- E7 bottom-right corner check: xem log (mean/max vùng 120x80 góc phải dưới
  từng shot) + soi contact sheet để khẳng định không còn watermark/text.
"""
(WORK / "build-report-v1.md").write_text(report, encoding="utf-8")
print("  -> edit/build-v1/build-report-v1.md")

# save build log
log = {
    "episode": "ep024", "version": "v1", "date": "2026-12-07",
    "segments": [{"shot": s, "file": f, "trim": [a, b], "offset": OFFSETS[s]}
                 for s, f, a, b, _c in SEGMENTS],
    "total_video": TOTAL_VIDEO, "total": TOTAL,
    "voice_spans_master": {k: list(v) for k, v in VOICE_SPANS.items()},
    "trombone": {"file": "edit/sfx/sad-trombone-benboncan-73581.mp3",
                 "url": "https://freesound.org/people/Benboncan/sounds/73581/",
                 "license": "CC BY 4.0", "author": "Benboncan",
                 "onset": t_on, "gain": t_gain, "audible_start": TROMBONE_AUDIBLE},
    "laugh": {"file": "laugh-track-1-ccby.mp3",
              "url": "https://freesound.org/s/395410/",
              "license": "CC BY (LittleRainySeasons)",
              "onset": l_on, "audible_start": LAUGH_AUDIBLE},
    "loudnorm": {"I": loud.get("input_i"), "TP": loud.get("input_tp"),
                 "LRA": loud.get("input_lra")},
    "whisper_words": len(wt_all),
    "expected_words": sum(len(v) for v in LINE_WORDS.values()),
    "sha256": v1_sha, "size_mb": round(v1_size_mb, 1),
    "corr": [{"label": l, "corr": round(c, 3)} for l, _a, _b, c, _cs in corr_rows],
}
(WORK / "build-log-v1.json").write_text(json.dumps(log, ensure_ascii=False, indent=2))
print("  -> edit/build-v1/build-log-v1.json")
print(f"\nDONE: edit/ep024-master-v1.mp4 ({v1_size_mb:.1f} MB, sha {v1_sha})")
