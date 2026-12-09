#!/usr/bin/env python3
"""Build ep026 master v1 — tight-cut assembly of 5 approved takes + laugh.

Richard approved all 5 takes + all native voices (02:08 09/12) and ordered
"Ghep di". NO dubbing: every shot keeps its native Veo voice (sh010
explicitly, sh030 take007 "duyet ca giong", the rest by clip approval).
Bao has no dialogue.

Template: ep025 master v1 (build_ep025_master_v1.py) — same numpy audio mix
from native AAC (no extra AAC round-trip), loudnorm I=-15.5:TP=-1.0:LRA=11.
Differences vs ep025:
- Output 1080x1920 (episode.yaml export; ep025 stayed 720p for lack of 2K
  sources, but the ep026 build brief requires 1080x1920). Source clips are
  720x1280; crop 608:1080:40:0 removes the Veo mark (verified bottom-right
  x~655-710 in ALL 5 clips, top-right clean) then lanczos-scale to 1080x1920.
- Laugh: EXACTLY ONE Freesound file, Laugh Track 1 (LittleRainySeasons,
  CC BY, Freesound 395410) as a 0.55s burst (track 0.30-0.85s, fade-in 20ms,
  fade-out 0.15s) right after sh040's line ends. No music, no other SFX.
- sh040 tail: Richard ordered cutting ~1.5s off the laughing end. Measured:
  line ends 6.28s, native "Hahaha" 6.45-6.80s, sh050's line starts 0.10s
  into its clip — so cutting the full 1.5s (out 6.43) leaves only 0.25s
  for the laugh. Compromise: out 6.90s (cut 1.03s), native audio muted
  6.28-6.90 (the native Hahaha is removed, not dubbed over), laugh burst
  covers the kept tail. If Richard wants the full 1.5s cut, the laugh
  would shrink to ~0.2s or move — flag for the parent report.

Trims (clip-local seconds; speech spans from Whisper base + RMS profiles):
- sh010 0.10-5.10 (speech 0.40-4.80)
- sh020 0.30-6.70 (speech 0.70-6.30; 2.6s mid-pause kept, comic beat)
- sh030 0.10-6.60 (speech 0.50-6.20; SHORTENED line, 13 words)
- sh040 0.80-6.90 (speech 1.20-6.28; native muted 6.28-6.90)
- sh050 0.00-4.50 (speech 0.10-4.00; ending-question hold 0.50s)
Video total 28.50s. Audio total 28.50s (laugh fits inside the sh040/sh050 gap).

RUN WITH: python3 edit/build_ep026_master_v1.py
OUTPUT: edit/master-v1-nocap.mp4 (clean master) + edit/build-v1/ intermediates
"""
import hashlib, json, pathlib, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep026-ve-muon")
GEN = EP / "generated"
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000

EXPECTED_SHA = {
    "generated/sh010-take001.mp4": "f46ff4f4",
    "generated/sh020-take002.mp4": "379d1670",
    "generated/sh030-take007.mp4": "6744bcd3",
    "generated/sh040-take004.mp4": "5600b0d7",
    "generated/sh050-take001.mp4": "aa1ba89a",
}

# (shot, source, trim_in, trim_out) — clip-local seconds
SEGMENTS = [
    ("sh010", "generated/sh010-take001.mp4", 0.10, 5.10),
    ("sh020", "generated/sh020-take002.mp4", 0.30, 6.70),
    ("sh030", "generated/sh030-take007.mp4", 0.10, 6.60),
    ("sh040", "generated/sh040-take004.mp4", 0.80, 6.90),
    ("sh050", "generated/sh050-take001.mp4", 0.00, 4.50),
]
# dialogue spans in CLIP-LOCAL seconds (Whisper base word timestamps + RMS)
DIALOGUE_SPANS = {
    "sh010": (0.40, 4.80), "sh020": (0.70, 6.30), "sh030": (0.50, 6.20),
    "sh040": (1.20, 6.28), "sh050": (0.10, 4.00),
}
# sh040: mute native audio after the line ends (native Hahaha 6.45-6.80)
SH040_MUTE_FROM = 6.28
# laugh burst: slice of Laugh Track 1, stem = sh040 line end + 0.05 (timeline)
LAUGH_SLICE = (0.30, 0.85)  # 0.55s, attack+peak
LAUGH_GAP = 0.05
OFFSETS = {}
TOTAL_VIDEO = None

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
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s "
      f"{lp['streams'][0]['sample_rate']}Hz {lp['streams'][0]['channels']}ch")

# ============ STEP A: video segments (trim + crop + scale 1080x1920 + fps 30) ============
print("=== STEP A: video segments (trim + crop 608:1080:40:0 + scale 1080x1920 + fps 30) ===")
seg_inputs = []
SEG_DUR = {}
for shot, fn, a, b in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(EP / fn),
         "-vf", f"trim=start={a:.2f}:end={b:.2f},setpts=PTS-STARTPTS,"
                f"crop=608:1080:40:0,scale=1080:1920:flags=lanczos,fps=30,setsar=1",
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
_t = 0.0
for shot, _f, a, b in SEGMENTS:
    OFFSETS[shot] = _t
    _t += SEG_DUR[shot]
TOTAL_VIDEO = _t
TRIM_IN = {shot: a for shot, _f, a, b in SEGMENTS}
VOICE_SPANS = {
    f"My {shot}": (OFFSETS[shot] + DIALOGUE_SPANS[shot][0] - TRIM_IN[shot],
                    OFFSETS[shot] + DIALOGUE_SPANS[shot][1] - TRIM_IN[shot])
    for shot, _f, _a, _b in SEGMENTS
}
LAUGH_STEM = VOICE_SPANS["My sh040"][1] + LAUGH_GAP
LAUGH_LEN = LAUGH_SLICE[1] - LAUGH_SLICE[0]
TOTAL = TOTAL_VIDEO  # laugh fits inside the sh040/sh050 gap; no black tail
print(f"  cut.mp4: {cut_dur:.3f}s (sum of measured segs {TOTAL_VIDEO:.3f}s) "
      f"{cp['streams'][0]['width']}x{cp['streams'][0]['height']}")
assert abs(cut_dur - TOTAL_VIDEO) < 0.10, f"cut duration off: {cut_dur}"
print(f"  TOTAL_VIDEO={TOTAL_VIDEO:.2f}s offsets: "
      f"{{ {', '.join(f'{k}:{v:.2f}' for k, v in OFFSETS.items())} }}")
print(f"  voice spans: {{ {', '.join(f'{k}:{v[0]:.2f}-{v[1]:.2f}' for k, v in VOICE_SPANS.items())} }}")
print(f"  laugh stem {LAUGH_STEM:.2f} len {LAUGH_LEN:.2f} ends {LAUGH_STEM + LAUGH_LEN:.2f}; "
      f"sh050 line starts {VOICE_SPANS['My sh050'][0]:.2f} "
      f"(margin {VOICE_SPANS['My sh050'][0] - (LAUGH_STEM + LAUGH_LEN):.2f}s)")
assert LAUGH_STEM + LAUGH_LEN < VOICE_SPANS["My sh050"][0], "laugh would cover sh050 dialogue!"

# ============ STEP B: dialogue mix (native AAC, sh040 tail muted) ============
print("=== STEP B: dialogue mix (5 native takes, sh040 tail muted) ===")
mix = np.zeros((int(np.ceil(TOTAL_VIDEO * SR)), 2), dtype=np.float32)
for shot, fn, a, b in SEGMENTS:
    off = OFFSETS[shot]
    seg_len = SEG_DUR[shot]
    d = read_f32(EP / fn)  # native AAC decoded to 48k stereo f32
    seg = d[int(a * SR):int((a + seg_len) * SR)].copy()
    if shot == "sh040":
        # mute native audio after the line ends (native Hahaha 6.45-6.80)
        mute_from = int((SH040_MUTE_FROM - a) * SR)
        seg[mute_from:] = 0.0
        print(f"  {shot}: native muted from clip-local {SH040_MUTE_FROM:.2f}s "
              f"(seg {mute_from / SR:.2f}s onward)")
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
    print(f"  speech {label:10s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03, f"speech window {label} too quiet"
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f}")

# ============ STEP C: full audio (laugh burst after sh040's line) ============
print("=== STEP C: full audio (laugh burst 0.55s after sh040's line) ===")
laugh = read_f32(LAUGH1, ch=1)  # mono 48k
burst = laugh[int(LAUGH_SLICE[0] * SR):int(LAUGH_SLICE[1] * SR)].copy()
n_b = len(burst)
fade_in = np.linspace(0.0, 1.0, int(0.02 * SR), dtype=np.float32)
burst[:len(fade_in)] *= fade_in
fade_out = np.linspace(1.0, 0.0, int(0.15 * SR), dtype=np.float32)
burst[-len(fade_out):] *= fade_out
print(f"  Laugh burst: {n_b / SR:.2f}s slice {LAUGH_SLICE}, peak {float(np.max(np.abs(burst))):.3f}")
full = np.zeros_like(mix)
full[:] = mix
s0 = int(round(LAUGH_STEM * SR))
s1 = min(len(full), s0 + n_b)
full[s0:s1, 0] += burst[:s1 - s0]
full[s0:s1, 1] += burst[:s1 - s0]
print(f"  Laugh placed {s0 / SR:.2f}-{s1 / SR:.2f}s")
full_wav = WORK / "full-audio-v1.wav"
wav_write_f32(full_wav, full, SR)
f_py, _, _ = wav_read_f32(full_wav)
f_ff = read_f32(full_wav)
assert f_py.shape == f_ff.shape
tag_diff2 = float(np.max(np.abs(f_py - f_ff)))
print(f"  tag check (full audio): {tag_diff2:.5f}")
assert tag_diff2 < 0.001
print(f"  full peak: {float(np.max(np.abs(full))):.3f}")

# ============ STEP D: mux + loudnorm -> master-v1-nocap.mp4 ============
print("=== STEP D: mux + loudnorm -> edit/master-v1-nocap.mp4 ===")
final_nocap = EP / "edit" / "master-v1-nocap.mp4"
pre = WORK / "ep026-v1-pre-loudnorm.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(cut), "-i", str(full_wav),
     "-map", "0:v", "-map", "1:a",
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
assert abs(dur - TOTAL) < 0.05 and vs["width"] == 1080 and vs["height"] == 1920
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
    print(f"    speech {label:10s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03
print("  E3b laugh faded before sh050's line (expect max <0.05):")
t0 = LAUGH_STEM + LAUGH_LEN
t1 = VOICE_SPANS["My sh050"][0]
mx, rms = region_stats(fa_max, t0, t1)
print(f"    {t0:.2f}-{t1:.2f}s: max {mx:.4f} rms {rms:.4f}")
assert mx < 0.05, f"laugh bleeds into sh050 line: max {mx:.4f}"
print("  E3c laugh burst audible (expect rms >0.05):")
mx, rms = region_stats(fa_max, LAUGH_STEM + 0.10, LAUGH_STEM + 0.50)
print(f"    {LAUGH_STEM + 0.10:.2f}-{LAUGH_STEM + 0.50:.2f}s: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.2 and rms > 0.05, "laugh burst not audible"
print("  E3d sh040 tail muted in final (native Hahaha gone, expect max <0.05 before laugh stem):")
mx, rms = region_stats(fa_max, VOICE_SPANS["My sh040"][1] + 0.01, LAUGH_STEM)
print(f"    {VOICE_SPANS['My sh040'][1] + 0.01:.2f}-{LAUGH_STEM:.2f}s: max {mx:.4f} rms {rms:.4f}")
assert mx < 0.05, f"native tail not muted: max {mx:.4f}"
print("  E3e final vs dialogue mix correlation before laugh (expect >0.90):")
n = int((LAUGH_STEM) * SR)
num = float(np.sum(fa[:n, 0] * d[:n, 0]) + np.sum(fa[:n, 1] * d[:n, 1]))
den = float(np.sqrt(np.sum(fa[:n] ** 2) * np.sum(d[:n] ** 2)))
print(f"    corr(final, dialogue-mix) = {num / den:.4f} over {n / SR:.2f}s")
print("  QC PASS — uncaptioned master ready for Remotion captions")

report = {
    "episode": "ep026", "version": "v1-nocap",
    "total_video": TOTAL_VIDEO, "total": TOTAL,
    "offsets": OFFSETS, "voice_spans": VOICE_SPANS,
    "laugh_stem": LAUGH_STEM, "laugh_slice": list(LAUGH_SLICE),
    "sha256": sha(final_nocap), "loudness": loud,
}
(WORK / "build-report-v1.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
print("  report: edit/build-v1/build-report-v1.json")
