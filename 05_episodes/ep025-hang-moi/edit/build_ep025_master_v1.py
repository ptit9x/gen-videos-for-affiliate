#!/usr/bin/env python3
"""Build ep025 master v1 — tight-cut assembly of 10 approved takes + laughs.

Richard approved all 10 takes + all 9 dubs (21:26 07/12) and ordered:
"ghép lồng tiếng cười vào những chỗ buồn cười nhé" — laughs after EVERY
Bao line (new rule, replaces the old laugh-only-at-the-end rule).

Template: ep024 master v1 (build_ep024_master_v1.py) — same crop
608:1080:40:0, scale 720x1280, fps 30, hard cuts, numpy dialogue mix from
the dub mixes (no extra AAC round-trip), loudnorm I=-15.5:TP=-1.0:LRA=11.
Differences vs ep024:
- Output 720x1280 (ep024 practice; source clips are 720x1280). episode.yaml
  export says 1080x1920 but no 2K sources exist for this episode and ep024
  (the template) built 720p — do NOT upscale.
- sh010 is NATIVE (not dubbed): dialogue taken by decoding
  generated/sh010-take002.mp4 directly.
- Laugh Track 1 after EVERY Bao line (5 spots), not just the end:
  L1-L4 are 0.70s bursts (track 0.20-0.90s, the attack+peak; 20ms fade-in,
  0.15s fade-out) because the inter-line gaps are only 0.78-0.87s — a full
  2.1s laugh would step on the next line. L5 (final, after sh100) is the
  FULL 2.1s track, running to the end over the black tail.
- SFX at the sh100 punchline: cartoon boing (Freesound 731262,
  sdroliasnick, CC0, preview HQ mp3 2.095s) right after the last line,
  then the final laugh. Boing mono-ized, gain 0.45 (peak 1.30 -> ~0.59).
- Captions: NOT in this script — v1 here is the uncaptioned master
  (edit/build-v1/cut.mp4 + full audio -> edit/build-v1/master-v1-nocap.mp4);
  Remotion Boxed captions + SRT are added in a second step (like ep024
  v1.1) and the captioned file becomes edit/master-v1.mp4.

Trims (in/out = dub-QC window + 0.3-0.5s head/tail for rhythm, per task):
- sh010 2.00-5.60 (native speech 2.50-5.26; 0.5s smile+point hook kept)
- sh020 0.00-1.40 (MANDATORY out <=1.40: Veo repeats "em lam" at 1.54s,
  silent in the dub — longer would show a mouth moving with no sound)
- sh030 0.20-2.85 (head extended 0.50->0.20 to make room for laugh L1)
- sh040 0.85-2.40, sh050 0.15-3.70, sh060 0.50-3.90, sh070 1.10-4.40
- sh080 0.50-2.60 (out extended 2.30->2.60 to make room for laugh L4;
  dog just stares, native mouth closed in this window)
- sh090 0.00-2.30, sh100 0.50-3.50 (out NOT extended: native mouth starts
  moving at 3.28s — longer would show silent mouth movement)
Video total 26.85s. TOTAL audio 29.25s (boing + final laugh over black
tail 2.40s).

RUN WITH: python3 edit/build_ep025_master_v1.py
OUTPUT: edit/build-v1/master-v1-nocap.mp4 (+ cut.mp4, full-audio-v1.wav)
"""
import hashlib, json, pathlib, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep025-hang-moi")
GEN = EP / "generated"
DUBBED = EP / "edit" / "dubbed"
MIXES = EP / "edit" / "dub-qc" / "mixes"
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
BOING = EP / "edit" / "sfx" / "boing-sdroliasnick-731262.mp3"
SR = 48000

EXPECTED_SHA = {
    "generated/sh010-take002.mp4": "ff67a709",
    "edit/dubbed/sh020-dubbed.mp4": "12e1d324",
    "edit/dubbed/sh030-dubbed.mp4": "f5176e91",
    "edit/dubbed/sh040-dubbed.mp4": "36c78a16",
    "edit/dubbed/sh050-dubbed.mp4": "c6a02ef3",
    "edit/dubbed/sh060-dubbed.mp4": "fc01a188",
    "edit/dubbed/sh070-dubbed.mp4": "f8c514a2",
    "edit/dubbed/sh080-dubbed.mp4": "7ac3c845",
    "edit/dubbed/sh090-dubbed.mp4": "6e1e18dc",
    "edit/dubbed/sh100-dubbed.mp4": "8c62e75b",
}

# (shot, source, trim_in, trim_out) — clip-local seconds
SEGMENTS = [
    ("sh010", "generated/sh010-take002.mp4", 2.00, 5.60),
    ("sh020", "edit/dubbed/sh020-dubbed.mp4", 0.00, 1.40),
    ("sh030", "edit/dubbed/sh030-dubbed.mp4", 0.20, 2.85),
    ("sh040", "edit/dubbed/sh040-dubbed.mp4", 0.85, 2.40),
    ("sh050", "edit/dubbed/sh050-dubbed.mp4", 0.15, 3.70),
    ("sh060", "edit/dubbed/sh060-dubbed.mp4", 0.50, 3.90),
    ("sh070", "edit/dubbed/sh070-dubbed.mp4", 1.10, 4.40),
    ("sh080", "edit/dubbed/sh080-dubbed.mp4", 0.50, 2.60),
    ("sh090", "edit/dubbed/sh090-dubbed.mp4", 0.00, 2.30),
    ("sh100", "edit/dubbed/sh100-dubbed.mp4", 0.50, 3.50),
]
MIX_SRC = {"sh020": "sh020-mix.wav", "sh030": "sh030-mix.wav",
           "sh040": "sh040-mix.wav", "sh050": "sh050-mix.wav",
           "sh060": "sh060-mix.wav", "sh070": "sh070-mix.wav",
           "sh080": "sh080-mix.wav", "sh090": "sh090-mix.wav",
           "sh100": "sh100-mix.wav"}
OFFSETS = {}  # filled in STEP A from measured segment durations
TOTAL_VIDEO = None  # filled in STEP A

# dialogue spans in CLIP-LOCAL seconds (placed dub / native speech, from dub QC)
DUB_SPANS = {
    "sh010": (2.50, 5.26), "sh020": (0.07, 1.34), "sh030": (0.94, 2.50),
    "sh040": (1.34, 2.03), "sh050": (0.58, 3.31), "sh060": (1.03, 3.59),
    "sh070": (1.57, 4.10), "sh080": (1.00, 1.94), "sh090": (0.21, 1.94),
    "sh100": (1.00, 3.41),
}
# laugh bursts: (label, after-shot) — stem = that shot's line end + 0.05s.
# Burst = 0.70s slice of Laugh Track 1 (track 0.20-0.90s); final laugh is
# the full 2.1s track. Boing stem = sh100 line end + 0.05; final laugh
# stem = boing stem + 0.34. TOTAL derived after STEP A.
LAUGH_BURST_LEN = 0.70
LAUGH_BURSTS = [("L1", "sh020"), ("L2", "sh040"), ("L3", "sh060"), ("L4", "sh080")]
BOING_GAP = 0.34  # boing stem -> final laugh stem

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

# ============ STEP 0: verify inputs ============
print("=== STEP 0: verify inputs (SHA) ===")
WORK.mkdir(parents=True, exist_ok=True)
for rel, want in EXPECTED_SHA.items():
    p = EP / rel
    assert p.exists(), f"MISSING input: {p}"
    got = sha(p)[:8]
    assert got == want, f"SHA MISMATCH {rel}: got {got}, want {want}"
    print(f"  {rel}: sha {got} OK")
for shot, fn, a, b in SEGMENTS:
    print(f"  {shot}: {fn} trim [{a:.2f}-{b:.2f}] = {b - a:.2f}s")
    if shot != "sh010":
        assert (MIXES / MIX_SRC[shot]).exists(), f"MISSING mix: {MIX_SRC[shot]}"
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
assert BOING.exists(), f"MISSING boing SFX: {BOING}"
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s")
bp = probe(BOING)
print(f"  Boing: {float(bp['format']['duration']):.2f}s "
      f"{bp['streams'][0]['sample_rate']}Hz {bp['streams'][0]['channels']}ch")
print("  (offsets/TOTAL computed in STEP A from measured segment durations)")

# ============ STEP A: video segments (trim + crop + scale + fps 30) ============
print("=== STEP A: video segments (trim + crop 608:1080:40:0 + scale 720x1280 + fps 30) ===")
seg_inputs = []
SEG_DUR = {}
for shot, fn, a, b in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(EP / fn),
         "-vf", f"trim=start={a:.2f}:end={b:.2f},setpts=PTS-STARTPTS,"
                f"crop=608:1080:40:0,scale=720:1280:flags=lanczos,fps=30,setsar=1",
         "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    fp = probe(out)
    got_dur = float(fp["format"]["duration"])
    SEG_DUR[shot] = got_dur
    print(f"  {shot}: {got_dur:.4f}s (trim {b - a:.2f}s) "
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
# offsets + voice spans + laugh/boing stems from MEASURED segment durations
_t = 0.0
for shot, _f, a, b in SEGMENTS:
    OFFSETS[shot] = _t
    _t += SEG_DUR[shot]
TOTAL_VIDEO = _t
TRIM_IN = {shot: a for shot, _f, a, b in SEGMENTS}
VOICE_SPANS = {
    "My sh010":  (OFFSETS["sh010"] + DUB_SPANS["sh010"][0] - TRIM_IN["sh010"],
                   OFFSETS["sh010"] + DUB_SPANS["sh010"][1] - TRIM_IN["sh010"]),
    "Bao sh020": (OFFSETS["sh020"] + DUB_SPANS["sh020"][0] - TRIM_IN["sh020"],
                   OFFSETS["sh020"] + DUB_SPANS["sh020"][1] - TRIM_IN["sh020"]),
    "My sh030":  (OFFSETS["sh030"] + DUB_SPANS["sh030"][0] - TRIM_IN["sh030"],
                   OFFSETS["sh030"] + DUB_SPANS["sh030"][1] - TRIM_IN["sh030"]),
    "Bao sh040": (OFFSETS["sh040"] + DUB_SPANS["sh040"][0] - TRIM_IN["sh040"],
                   OFFSETS["sh040"] + DUB_SPANS["sh040"][1] - TRIM_IN["sh040"]),
    "My sh050":  (OFFSETS["sh050"] + DUB_SPANS["sh050"][0] - TRIM_IN["sh050"],
                   OFFSETS["sh050"] + DUB_SPANS["sh050"][1] - TRIM_IN["sh050"]),
    "Bao sh060": (OFFSETS["sh060"] + DUB_SPANS["sh060"][0] - TRIM_IN["sh060"],
                   OFFSETS["sh060"] + DUB_SPANS["sh060"][1] - TRIM_IN["sh060"]),
    "My sh070":  (OFFSETS["sh070"] + DUB_SPANS["sh070"][0] - TRIM_IN["sh070"],
                   OFFSETS["sh070"] + DUB_SPANS["sh070"][1] - TRIM_IN["sh070"]),
    "Bao sh080": (OFFSETS["sh080"] + DUB_SPANS["sh080"][0] - TRIM_IN["sh080"],
                   OFFSETS["sh080"] + DUB_SPANS["sh080"][1] - TRIM_IN["sh080"]),
    "My sh090":  (OFFSETS["sh090"] + DUB_SPANS["sh090"][0] - TRIM_IN["sh090"],
                   OFFSETS["sh090"] + DUB_SPANS["sh090"][1] - TRIM_IN["sh090"]),
    "Bao sh100": (OFFSETS["sh100"] + DUB_SPANS["sh100"][0] - TRIM_IN["sh100"],
                   OFFSETS["sh100"] + DUB_SPANS["sh100"][1] - TRIM_IN["sh100"]),
}
BURST_STEMS = {label: VOICE_SPANS[{"L1": "Bao sh020", "L2": "Bao sh040",
                                    "L3": "Bao sh060", "L4": "Bao sh080"}[label]][1] + 0.05
               for label, _s in LAUGH_BURSTS}
BOING_STEM = VOICE_SPANS["Bao sh100"][1] + 0.05
LAUGH_FINAL_STEM = BOING_STEM + BOING_GAP
TOTAL = LAUGH_FINAL_STEM + 2.10
print(f"  cut.mp4: {cut_dur:.3f}s (sum of measured segs {TOTAL_VIDEO:.3f}s) "
      f"{cp['streams'][0]['width']}x{cp['streams'][0]['height']}")
assert abs(cut_dur - TOTAL_VIDEO) < 0.10, f"cut duration off: {cut_dur}"
print(f"  TOTAL_VIDEO={TOTAL_VIDEO:.2f}s TOTAL={TOTAL:.2f}s offsets: "
      f"{{ {', '.join(f'{k}:{v:.2f}' for k, v in OFFSETS.items())} }}")
print(f"  voice spans: {{ {', '.join(f'{k}:{v[0]:.2f}-{v[1]:.2f}' for k, v in VOICE_SPANS.items())} }}")
print(f"  laugh bursts: {BURST_STEMS} boing {BOING_STEM:.2f} final laugh {LAUGH_FINAL_STEM:.2f}")

# ============ STEP B: dialogue mix ============
print("=== STEP B: dialogue mix (9 clone mixes + sh010 native) ===")
mix = np.zeros((int(np.ceil(TOTAL_VIDEO * SR)), 2), dtype=np.float32)
for shot, fn, a, b in SEGMENTS:
    off = OFFSETS[shot]
    seg_len = SEG_DUR[shot]  # measured video segment length
    if shot == "sh010":
        d = read_f32(EP / fn)  # native AAC decoded to 48k stereo f32
        seg = d[int(a * SR):int((a + seg_len) * SR)]
    else:
        d, sr, ch = wav_read_f32(MIXES / MIX_SRC[shot])
        assert sr == 48000 and ch == 2
        seg = d[int(a * SR):int((a + seg_len) * SR)]
    st = int(round(off * SR))
    en = st + len(seg)
    assert en <= len(mix), (shot, en, len(mix))
    mix[st:en] += seg
    print(f"  {shot} mix: placed {off:.2f}-{off + (b - a):.2f}s "
          f"peak {float(np.max(np.abs(seg))):.3f}")
dialogue_wav = WORK / "dialogue-v1.wav"
wav_write_f32(dialogue_wav, mix, SR)
d_py, _, _ = wav_read_f32(dialogue_wav)
d_ff = read_f32(dialogue_wav)
assert d_py.shape == d_ff.shape
tag_diff = float(np.max(np.abs(d_py - d_ff)))
print(f"  tag check: ffmpeg vs wave read-back max diff {tag_diff:.5f}")
assert tag_diff < 0.001, f"float32 wav tag bug: diff {tag_diff}"
d = d_ff
mono_max = np.max(np.abs(d), axis=1)
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  speech {label:14s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03, f"speech window {label} too quiet"
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f}")

# ============ STEP C: full audio (laugh bursts + boing + final laugh) ============
print("=== STEP C: full audio (laugh bursts x4 + boing + final laugh) ===")
laugh = read_f32(LAUGH1, ch=1)  # mono 48k
# burst slice: track 0.20-0.90s, 20ms fade-in, 0.15s fade-out
burst = laugh[int(0.20 * SR):int(0.90 * SR)].copy()
n_b = len(burst)
fade_in = np.linspace(0.0, 1.0, int(0.02 * SR), dtype=np.float32)
burst[:len(fade_in)] *= fade_in
fade_out = np.linspace(1.0, 0.0, int(0.15 * SR), dtype=np.float32)
burst[-len(fade_out):] *= fade_out
print(f"  Laugh burst: {n_b / SR:.2f}s slice, peak {float(np.max(np.abs(burst))):.3f}")
full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(mix)] = mix
for label, _shot in LAUGH_BURSTS:
    stem = BURST_STEMS[label]
    s0 = int(round(stem * SR))
    s1 = min(len(full), s0 + n_b)
    full[s0:s1, 0] += burst[:s1 - s0]
    full[s0:s1, 1] += burst[:s1 - s0]
    print(f"  {label} burst placed {s0 / SR:.2f}-{s1 / SR:.2f}s "
          f"(peak in mix {float(np.max(np.abs(burst))):.3f})")
# boing: mono-ize + gain 0.45
b_seg = read_f32(BOING)  # stereo 48k
b_mono = (b_seg[:, 0].astype(np.float64) * 0.5 + b_seg[:, 1].astype(np.float64) * 0.5).astype(np.float32)
b_gain = 0.45
b0 = int(round(BOING_STEM * SR))
b1 = min(len(full), b0 + len(b_mono))
full[b0:b1, 0] += b_mono[:b1 - b0] * b_gain
full[b0:b1, 1] += b_mono[:b1 - b0] * b_gain
print(f"  Boing placed {b0 / SR:.2f}-{b1 / SR:.2f}s gain {b_gain} "
      f"(peak in mix {float(np.max(np.abs(b_mono))) * b_gain:.3f})")
# final laugh: full track, stem 27.15
l_full = laugh.copy()
l0 = int(round(LAUGH_FINAL_STEM * SR))
l1 = min(len(full), l0 + len(l_full))
full[l0:l1, 0] += l_full[:l1 - l0]
full[l0:l1, 1] += l_full[:l1 - l0]
print(f"  Final laugh placed {l0 / SR:.2f}-{l1 / SR:.2f}s (full 2.1s track)")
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
print("=== STEP D: black tail + mux + loudnorm -> master-v1-nocap.mp4 ===")
BLACK_TAIL = TOTAL - cut_dur
print(f"  cut {cut_dur:.3f}s -> black tail {BLACK_TAIL:.3f}s (TOTAL {TOTAL:.2f}s)")
final_nocap = WORK / "master-v1-nocap.mp4"
black = WORK / "black-tail.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
     "-i", f"color=black:720x1280:r=30:d={BLACK_TAIL:.2f}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     str(black)])
pre = WORK / "ep025-v1-pre-loudnorm.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(cut), "-i", str(black),
     "-i", str(full_wav),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
run(["ffmpeg", "-y", "-v", "error", "-i", str(pre),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), str(final_nocap)])
fp = probe(final_nocap)
print(f"  nocap: {fp['format']['duration']}s "
      f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
      f"{fp['streams'][0]['r_frame_rate']}fps, audio "
      f"{fp['streams'][1]['codec_name']} {fp['streams'][1]['sample_rate']}Hz")
print(f"  sha256: {sha(final_nocap)}")
print(f"  size: {final_nocap.stat().st_size / 1e6:.1f} MB")

# ============ STEP E: QC ============
print("=== STEP E: QC ===")
fp = probe(final_nocap)
vs = fp["streams"][0]; a_s = fp["streams"][1]
dur = float(fp["format"]["duration"])
print(f"  E1 ffprobe: {dur:.2f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']}fps "
      f"audio {a_s['codec_name']} {a_s['sample_rate']}Hz")
assert abs(dur - TOTAL) < 0.05 and vs["width"] == 720 and vs["height"] == 1280
assert vs["r_frame_rate"] == "30/1" and a_s["codec_name"] == "aac" and a_s["sample_rate"] == "48000"
import re as _re
r = run(["ffmpeg", "-v", "info", "-i", str(final_nocap), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
m = _re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr)
loud = json.loads(m.group(0)) if m else {}
print(f"  E2 loudness: I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} dBTP "
      f"LRA={loud.get('input_lra')} (target I=-15.5, TP<=-1.0)")
fa = read_f32(final_nocap)
fa_max = np.max(np.abs(fa), axis=1)
print("  E3 final speech windows:")
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"    speech {label:14s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03
print("  E3b laugh must have faded out before each next line (expect max <0.05):")
for label, next_line in [("before sh030", "My sh030"), ("before sh050", "My sh050"),
                        ("before sh070", "My sh070"), ("before sh090", "My sh090")]:
    burst_label = {"My sh030": "L1", "My sh050": "L2", "My sh070": "L3", "My sh090": "L4"}[next_line]
    t0 = BURST_STEMS[burst_label] + LAUGH_BURST_LEN
    t1 = VOICE_SPANS[next_line][0]
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"    {label} {t0:.2f}-{t1:.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx < 0.05, f"laugh bleeds into next line: {label} max {mx:.4f}"
print("  E3c laugh bursts + boing audible (expect rms >0.05):")
for label, (t0, t1) in [("L1", (BURST_STEMS["L1"] + 0.10, BURST_STEMS["L1"] + 0.50)),
                        ("L2", (BURST_STEMS["L2"] + 0.10, BURST_STEMS["L2"] + 0.50)),
                        ("L3", (BURST_STEMS["L3"] + 0.10, BURST_STEMS["L3"] + 0.50)),
                        ("L4", (BURST_STEMS["L4"] + 0.10, BURST_STEMS["L4"] + 0.50)),
                        ("L5 final", (LAUGH_FINAL_STEM + 0.45, LAUGH_FINAL_STEM + 1.45)),
                        ("boing", (BOING_STEM + 0.04, BOING_STEM + 0.29))]:
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"    {label:10s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.05, f"{label} not audible"
print("  E3d final vs dialogue mix correlation (expect >0.90):")
n = min(len(fa), len(d))
num = float(np.sum(fa[:n, 0] * d[:n, 0]) + np.sum(fa[:n, 1] * d[:n, 1]))
den = float(np.sqrt(np.sum(fa[:n] ** 2) * np.sum(d[:n] ** 2)))
print(f"    corr(final, dialogue-mix) = {num / den:.4f} over {n / SR:.2f}s")
print("  QC PASS — uncaptioned master ready for Whisper + Remotion captions")

report = {
    "episode": "ep025", "version": "v1-nocap",
    "total_video": TOTAL_VIDEO, "total": TOTAL,
    "offsets": OFFSETS, "voice_spans": VOICE_SPANS,
    "laugh_bursts": [{"label": l, "stem": BURST_STEMS[l]} for l, _s in LAUGH_BURSTS],
    "boing_stem": BOING_STEM, "laugh_final_stem": LAUGH_FINAL_STEM,
    "sha256": sha(final_nocap), "loudness": loud,
}
(WORK / "build-report-v1.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
print("  report: edit/build-v1/build-report-v1.json")
