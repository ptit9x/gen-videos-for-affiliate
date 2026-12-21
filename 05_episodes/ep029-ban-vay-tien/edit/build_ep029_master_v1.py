#!/usr/bin/env python3
"""Build ep029 master v1 — "Ban Vay Tiền" (talking-head, 1 fixed angle).

Richard approved sh020 dub v2 by ear 22:10 11/12 ("ok dung di") + ordered:
cut a bit more head off sh020 so it is less empty (trim-in 1.7 -> 1.9s).
sh050 dub approved 21:35 ("ok" on the 5.5s trimmed preview).
Voices: native sh010/sh030/sh040/sh060-take002, clone ThaoMy sh020 (dub v2)
and sh050. No background music. One laugh burst after the sh050 twist.

Template: ep027 edit/build_ep027_master_v2.py (numpy audio mix from AAC,
loudnorm I=-15.5:TP=-1.0:LRA=11, concat filter, laugh burst after twist).

Trims (clip-local seconds; onsets from energy envelopes + Whisper word
timestamps + dub alignment; Whisper first-word 0.00 is smear in all 4
native takes — replaced by measured onsets):
- sh010 0.00-6.30 (speech 0.03-6.14; outro "De khong bo lo..." starts ~6.5)
- sh020 1.90-7.00 (dub 2.08-6.89; mouth opens 2.50; 0.18s lead after trim;
  Richard: trim-in 1.9 not 1.7, less empty head; NEVER cut past 1.9)
- sh030 0.40-6.90 (speech 0.70-6.70; "Toi" onset ~0.70, trim 0.40 is safe)
- sh040 0.00-6.00 (speech 0.45-6.00; outro "subscribe Ghien Mi Go" ~6.0)
- sh050 0.00-5.50 (dub 0.10-4.97; 0.53s frozen hold after the line, the
  laugh burst lands in this hold window)
- sh060 0.00-6.50 (speech 0.29-4.92; take002, comma fix; arms crossed hold)

Crop (all 6 shots): crop=598:1064:56:0 then scale 1080:1920 lanczos.
Measured on disk (t=0.5..6.0, all shots): white sparkle core top y~1120,
visible star top ~1110; "Veo" text y 1255-1262. Crop bottom 1064 leaves
~46px margin above the sparkle and removes the Veo mark. Same crop as
ep027 v2 (accepted). Verified on test stills: face centred, both elbows
in frame (sh060 arms crossed fully visible), dog's head fully visible.

RUN WITH: python3 edit/build_ep029_master_v1.py
OUTPUT: edit/master-v1-nocap.mp4 (clean master) + edit/build-v1/ intermediates
"""
import hashlib, json, pathlib, struct, subprocess, sys
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep029-ban-vay-tien")
GEN = EP / "generated"
WORK = EP / "edit" / "build-v1"
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000

EXPECTED_SHA = {
    "generated/sh010/sh010-take001.mp4": "8ef0d00e",
    "generated/sh020/sh020-take001-dubbed-v2.mp4": "be4be256",
    "generated/sh030/sh030-take001.mp4": "ad6133a9",
    "generated/sh040/sh040-take001.mp4": "40be5740",
    "generated/sh050/sh050-take001-dubbed.mp4": "40359d6d",
    "generated/sh060/sh060-take002.mp4": "38804302",
}

# (shot, source, trim_in, trim_out, crop) — clip-local seconds
CROP = "crop=598:1064:56:0"
SEGMENTS = [
    ("sh010", "generated/sh010/sh010-take001.mp4", 0.00, 6.30, CROP),
    ("sh020", "generated/sh020/sh020-take001-dubbed-v2.mp4", 1.90, 7.00, CROP),
    ("sh030", "generated/sh030/sh030-take001.mp4", 0.40, 6.90, CROP),
    ("sh040", "generated/sh040/sh040-take001.mp4", 0.00, 6.00, CROP),
    ("sh050", "generated/sh050/sh050-take001-dubbed.mp4", 0.00, 5.50, CROP),
    ("sh060", "generated/sh060/sh060-take002.mp4", 0.00, 6.50, CROP),
]
# dialogue spans in CLIP-LOCAL seconds (energy onsets + Whisper word times;
# sh020/sh050 from the dub alignments)
DIALOGUE_SPANS = {
    "sh010": (0.03, 6.14), "sh020": (2.08, 6.89), "sh030": (0.70, 6.70),
    "sh040": (0.45, 6.00), "sh050": (0.10, 4.97), "sh060": (0.29, 4.92),
}
# laugh burst: slice of Laugh Track 1, stem = sh050 line end + 0.05 (timeline)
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
for shot, fn, a, b, _c in SEGMENTS:
    print(f"  {shot}: {fn} trim [{a:.2f}-{b:.2f}] = {b - a:.2f}s")
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s "
      f"{lp['streams'][0]['sample_rate']}Hz {lp['streams'][0]['channels']}ch")

# ============ STEP A: video segments (trim + per-shot crop + scale 1080x1920 + fps 30) ============
print("=== STEP A: video segments (trim + crop + scale 1080x1920 + fps 30) ===")
seg_inputs = []
SEG_DUR = {}
for shot, fn, a, b, crop in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(EP / fn),
         "-vf", f"trim=start={a:.2f}:end={b:.2f},setpts=PTS-STARTPTS,"
                f"{crop},scale=1080:1920:flags=lanczos,fps=30,setsar=1",
         "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    fp = probe(out)
    got_dur = float(fp["format"]["duration"])
    SEG_DUR[shot] = got_dur
    print(f"  {shot}: {got_dur:.4f}s (trim {b - a:.2f}s) "
          f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
          f"{fp['streams'][0]['r_frame_rate']}fps crop {crop}")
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
for shot, _f, a, b, _c in SEGMENTS:
    OFFSETS[shot] = _t
    _t += SEG_DUR[shot]
TOTAL_VIDEO = _t
TRIM_IN = {shot: a for shot, _f, a, b, _c in SEGMENTS}
VOICE_SPANS = {
    f"My {shot}": (OFFSETS[shot] + DIALOGUE_SPANS[shot][0] - TRIM_IN[shot],
                    OFFSETS[shot] + DIALOGUE_SPANS[shot][1] - TRIM_IN[shot])
    for shot, _f, _a, _b, _c in SEGMENTS
}
LAUGH_STEM = VOICE_SPANS["My sh050"][1] + LAUGH_GAP
LAUGH_LEN = LAUGH_SLICE[1] - LAUGH_SLICE[0]
TOTAL = TOTAL_VIDEO  # laugh fits inside the sh050/sh060 gap; no black tail
print(f"  cut.mp4: {cut_dur:.3f}s (sum of measured segs {TOTAL_VIDEO:.3f}s) "
      f"{cp['streams'][0]['width']}x{cp['streams'][0]['height']}")
assert abs(cut_dur - TOTAL_VIDEO) < 0.10, f"cut duration off: {cut_dur}"
print(f"  TOTAL_VIDEO={TOTAL_VIDEO:.2f}s offsets: "
      f"{{ {', '.join(f'{k}:{v:.2f}' for k, v in OFFSETS.items())} }}")
print(f"  voice spans: {{ {', '.join(f'{k}:{v[0]:.2f}-{v[1]:.2f}' for k, v in VOICE_SPANS.items())} }}")
print(f"  laugh stem {LAUGH_STEM:.2f} len {LAUGH_LEN:.2f} ends {LAUGH_STEM + LAUGH_LEN:.2f}; "
      f"sh060 line starts {VOICE_SPANS['My sh060'][0]:.2f} "
      f"(margin {VOICE_SPANS['My sh060'][0] - (LAUGH_STEM + LAUGH_LEN):.2f}s)")
assert LAUGH_STEM + LAUGH_LEN < VOICE_SPANS["My sh060"][0], "laugh would cover sh060 dialogue!"

# ============ STEP B: dialogue mix ============
print("=== STEP B: dialogue mix (4 native + sh020/sh050 dubbed clones) ===")
mix = np.zeros((int(np.ceil(TOTAL_VIDEO * SR)), 2), dtype=np.float32)
for shot, fn, a, b, _c in SEGMENTS:
    off = OFFSETS[shot]
    seg_len = SEG_DUR[shot]
    d = read_f32(EP / fn)  # AAC decoded to 48k stereo f32 (dubbed mono upmixed)
    seg = d[int(a * SR):int((a + seg_len) * SR)].copy()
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

# ============ STEP C: full audio (laugh burst after sh050's line) ============
print("=== STEP C: full audio (laugh burst 0.55s after sh050's line) ===")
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
# Guard: the burst occupies [s0:s1) only — the gap after it must be
# bit-identical to the dialogue mix (laugh adds nothing past its end).
_gap0 = int(round((LAUGH_STEM + LAUGH_LEN) * SR))
_gap1 = int(round(VOICE_SPANS["My sh060"][0] * SR))
_gap_full = float(np.max(np.abs(full[_gap0:_gap1])))
_gap_mix = float(np.max(np.abs(mix[_gap0:_gap1])))
print(f"  Gap after burst {LAUGH_STEM + LAUGH_LEN:.2f}-{VOICE_SPANS['My sh060'][0]:.2f}s: "
      f"full max {_gap_full:.4f} vs dialogue-only max {_gap_mix:.4f}")
assert abs(_gap_full - _gap_mix) < 1e-6, "laugh leaks past its end sample!"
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
pre = WORK / "ep029-v1-pre-loudnorm.mp4"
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
print("  E3b laugh faded before sh060's line (gap must stay quiet):")
t0 = LAUGH_STEM + LAUGH_LEN
t1 = VOICE_SPANS["My sh060"][0]
mx, rms = region_stats(fa_max, t0, t1)
d_gap_max, d_gap_rms = region_stats(mono_max, t0, t1)  # dialogue-only, no laugh
print(f"    {t0:.2f}-{t1:.2f}s: final max {mx:.4f} rms {rms:.4f} "
      f"(dialogue-only max {d_gap_max:.4f} rms {d_gap_rms:.4f} — the max is a "
      f"lip transient in sh060's own head at ~29.61s, present with no laugh)")
# No absolute 0.05 cap here: sh060's head transient alone reaches 0.075.
# The rigorous proof is the STEP C guard (gap bit-identical with/without
# laugh); here we only require the gap to stay quiet overall.
assert rms < 0.03, f"gap too loud: rms {rms:.4f}"
assert mx < d_gap_max + 0.02, f"laugh bleeds into sh060 line: final {mx:.4f} vs dialogue-only {d_gap_max:.4f}"
print("  E3c laugh burst audible (expect rms >0.05):")
mx, rms = region_stats(fa_max, LAUGH_STEM + 0.10, LAUGH_STEM + 0.50)
print(f"    {LAUGH_STEM + 0.10:.2f}-{LAUGH_STEM + 0.50:.2f}s: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.2 and rms > 0.05, "laugh burst not audible"
print("  E3d outro-whisper check: audio in the 0.3s before each cut (report only):")
for shot, _f, a, b, _c in SEGMENTS:
    t1 = OFFSETS[shot] + (b - a)
    t0 = t1 - 0.30
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"    {shot} tail {t0:.2f}-{t1:.2f}s: max {mx:.4f} rms {rms:.4f}")
print("  E3e final vs dialogue mix correlation before laugh (expect >0.90):")
n = int((LAUGH_STEM) * SR)
num = float(np.sum(fa[:n, 0] * d[:n, 0]) + np.sum(fa[:n, 1] * d[:n, 1]))
den = float(np.sqrt(np.sum(fa[:n] ** 2) * np.sum(d[:n] ** 2)))
print(f"    corr(final, dialogue-mix) = {num / den:.4f} over {n / SR:.2f}s")
print("  QC PASS — uncaptioned master v1 ready for Remotion captions")

report = {
    "episode": "ep029", "version": "v1-nocap",
    "total_video": TOTAL_VIDEO, "total": TOTAL,
    "offsets": OFFSETS, "voice_spans": VOICE_SPANS,
    "laugh_stem": LAUGH_STEM, "laugh_slice": list(LAUGH_SLICE),
    "sha256": sha(final_nocap), "loudness": loud,
    "trims": {shot: [a, b] for shot, _f, a, b, _c in SEGMENTS},
    "crop": {shot: "crop=598:1064:56:0 (sparkle + Veo mark removed)" for shot, _f, _a, _b, _c in SEGMENTS},
    "laugh_license": "Laugh Track 1, Freesound 395410, LittleRainySeasons, CC BY — attribution in caption/credits when posting, NOT burned into video (Richard 11/12: drop public attribution).",
}
(WORK / "build-report-v1.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
print("  report: edit/build-v1/build-report-v1.json")
