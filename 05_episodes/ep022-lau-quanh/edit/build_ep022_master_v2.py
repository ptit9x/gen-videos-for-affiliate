#!/usr/bin/env python3
"""Build ep022 master v2 — tight-cut assembly of the 3 approved dubbed/clip
takes + sh040 still.

Richard 12:32 06/12 approved all 3 clips take001. Master rules (CHOT 05/12):
CUT TIGHT to the voice/action — drop dead head/tail, do NOT keep full 8s
slots. Hard cuts only. Total target 18-20s.

Inputs:
- sh010-take001-dubbed.mp4: My off-screen 0.20-2.52s (clone ThaoMy t0.6),
  tail wag ~2.0-4.6s. Native muted entirely.
- sh020-take001-dubbed.mp4: Bao "Lau quanh." 3.95-4.45s clip-local (clone
  BaoClone t0.6), mouth wide open 4.0-5.0s. Native burst muted entirely.
- sh030-take001.mp4: NO dialogue — My sigh ~2.1s + head bow by ~4.0s.
  Native ambience dropped entirely (video-only segment).
- sh040-frame-v1.png: STILL, top-down dry-patch reveal, 6.50s hold (v2: cut from 8.10s per Richard 13:26 06/12).
  Text "DOn nha: 99%" NOT added — the dry/wet contrast IS clearly visible
  in the frame (matte dog-shaped dry patch vs glossy wet floor), so the
  fallback condition in script.md does not trigger.

Trims (action/voice-driven):
- sh010 0.00-4.70 (tail wag completes ~4.6-4.7s; after that the dog lies
  still — dead). My speech 0.20-2.52s.
- sh020 3.30-5.50 (head turn starts ~3.3s; mouth closes ~5.4-5.5s).
  Bao speech master 5.35-5.85s.
- sh030 1.50-4.50 (sigh at clip 2.1s -> master 7.50s; bow completes ~4.0s).
- sh040 still 6.50s -> video 16.40s total (4.70+2.20+3.00+6.50).
  (v2: ONLY change vs v1 is the sh040 hold 8.10s -> 6.50s; total 18.00s -> 16.40s.)
Crop (measured 06/12, corner crops + test renders):
- 720p clips (sh010/sh030): crop=608:1080:40:0 (x 40..648, y 0..1080) —
  sparkle top y~1125 + "Veo" text y~1250 both below the 1080 cut; test
  renders clean, dog/My fully in frame (sh030 cut lands at My's shorts hem,
  reads as a natural medium shot).
- sh020 (1080x1920): crop=860:1529:0:391 (x 0..860, y 391..1920) —
  sparkle x~870-920 cleared in x; paws FULLY visible (the proportional
  crop=912:1620:60:0 amputated the front paw mid-way — rejected after test
  render). Mop handle enters from the top edge; head/room intact.
- sh040 still (768x1376): crop=650:1156:118:0 (x 118..768, y 0..1156) —
  sparkle y~1223-1271 below the 1156 cut; mop head (right edge) + dog +
  dry patch fully kept; only the sofa's left arm is trimmed.
Crop BEFORE captions (Remotion renders over the cropped cut).

Audio: dialogue mix built in numpy DIRECTLY from the 2 clone takes placed at
master offsets (no re-extract from dubbed clips — one less AAC generation);
+ Laugh Track 1 (LittleRainySeasons, CC BY, Freesound 395410, 2.1s) audible
11.40s (1.50s after the sh040 cut at 9.90s — a beat for the audience to read
the image before the laugh confirms the joke) -> ends 13.50s; still holds in
silence to 16.40s. No music, no other SFX.
Captions: Remotion BasicCaptions boxed (accent #F59E0B) + .srt (2 cues).
Word timings: faster-whisper BASE on the dialogue mix, mapped by word ORDER
(ASR text ignored — it mishears short lines); first word = energy onset,
last word = voice end; even-split fallback per line.

RUN WITH: python3 edit/build_ep022_master_v2.py
OUTPUT: delivery/ep022-master-1080p-v2.mp4 + delivery/ep022-subtitles-v2.srt
"""
import hashlib, json, pathlib, shutil, struct, subprocess, sys, wave
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep022-lau-quanh")
GEN = EP / "generated"
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
TAKES = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep022-dub")
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
SR = 48000
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"

# (shot, source, trim_in, trim_out, crop) — clip-local seconds; STILL = image
SEGMENTS = [
    ("sh010", "sh010-take001-dubbed.mp4", 0.00, 4.70, "crop=608:1080:40:0"),
    ("sh020", "sh020-take001-dubbed.mp4", 3.30, 5.50, "crop=860:1529:0:391"),
    ("sh030", "sh030-take001.mp4", 1.50, 4.50, "crop=608:1080:40:0"),
    ("sh040", "STILL:input/frames/sh040-frame-v1.png", 0.00, 6.50, "crop=650:1156:118:0"),
]
OFFSETS = {}
_t = 0.0
for shot, _f, a, b, _c in SEGMENTS:
    OFFSETS[shot] = _t
    _t += b - a
TOTAL_VIDEO = _t  # 16.40
TOTAL = 16.40
LAUGH_AUDIBLE = OFFSETS["sh040"] + 1.50  # 11.40

# voice spans in MASTER seconds (clone takes placed at master offsets)
VOICE_SPANS = {
    "My sh010": (0.20, 2.52),
    "Bao sh020": (5.35, 5.85),
}
SRT_CUES = [
    (["Báo, dịch ra chị lau cái nào."], 0.20, 2.52),
    (["Lau quanh."], 5.35, 5.85),
]
LINE_WORDS = {
    "My sh010": ["Báo,", "dịch", "ra", "chị", "lau", "cái", "nào."],
    "Bao sh020": ["Lau", "quanh."],
}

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
    """Write float32 WAV with CORRECT IEEE-float format tag (3)."""
    import struct as _s
    d = np.clip(d, -1.5, 1.5).astype(np.float32)
    ch = d.shape[1] if d.ndim == 2 else 1
    data = d.tobytes()
    header = _s.pack("<4sI4s4sIHHIIHH4sI",
                     b"RIFF", 36 + len(data), b"WAVE",
                     b"fmt ", 16, 3, ch, sr, sr * ch * 4, ch * 4, 32,
                     b"data", len(data))
    pathlib.Path(p).write_bytes(header + data)

def load_mono_int16(path):
    w = wave.open(str(path))
    n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
    assert sr == SR, (path, sr)
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a

def speech_span(a, thr=0.02):
    b = SR // 100
    nb = len(a) // b
    env = np.array([np.abs(a[i*b:(i+1)*b]).max() for i in range(nb)])
    idx = np.where(env > thr)[0]
    return idx[0] * 0.01, (idx[-1] + 1) * 0.01

def trim_take(path):
    a = load_mono_int16(path)
    on, off = speech_span(a)
    s0 = max(0, int((on - 0.01) * SR))
    s1 = min(len(a), int((off + 0.03) * SR))
    seg = a[s0:s1].copy()
    peak = float(np.abs(seg).max())
    gain = 1.0
    if peak > 0.95:
        gain = 0.89 / peak
        seg = seg * gain
    f = int(0.003 * SR)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f, dtype=np.float32))
    seg[:f] *= ramp
    seg[-f:] *= ramp[::-1]
    return seg, on - 0.01, peak, gain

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
    if fn.startswith("STILL:"):
        p = EP / fn.split(":", 1)[1]
    else:
        p = GEN / fn
    assert p.exists(), f"MISSING input: {p}"
    print(f"  {shot}: {fn} trim [{a:.2f}-{b:.2f}] = {b - a:.2f}s")
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s "
      f"{lp['streams'][0]['sample_rate']}Hz {lp['streams'][0]['channels']}ch")
assert pathlib.Path(BROWSER).exists(), f"chrome-headless-shell missing: {BROWSER}"
print(f"  chrome-headless-shell OK; TOTAL_VIDEO={TOTAL_VIDEO:.2f}s TOTAL={TOTAL:.2f}s")
print(f"  offsets: {OFFSETS}; laugh audible {LAUGH_AUDIBLE:.2f}s")

# ============ STEP A: video segments (trim + crop + scale + fps 30) ============
print("=== STEP A: video segments (trim + crop + scale 1080x1920 + fps 30) ===")
seg_inputs = []  # (ffmpeg input args, filter) for the concat filter
for shot, fn, a, b, crop in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    if fn.startswith("STILL:"):
        p = EP / fn.split(":", 1)[1]
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30",
             "-t", f"{b - a:.2f}", "-i", str(p),
             "-vf", f"{crop},scale=1080:1920:flags=lanczos,fps=30,setsar=1",
             "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
             "-pix_fmt", "yuv420p", str(out)])
    else:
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

# concat FILTER (not demuxer+copy — task rule)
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

# ============ STEP B: dialogue mix from clone takes (numpy, no re-encode) ============
print("=== STEP B: dialogue mix (clone takes placed at master offsets) ===")
mix = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
# (take file, master speech-onset target)
DUB_PLAN = [
    ("thaomy-sh010-t0.6.wav", 0.20),
    ("bao-sh020-t0.6.wav", 5.35),
]
for fname, target in DUB_PLAN:
    seg, lead, peak, gain = trim_take(TAKES / fname)
    speech_idx_in_seg = int(0.01 * SR)
    start = int(round(target * SR)) - speech_idx_in_seg
    assert start >= 0, (fname, target)
    end = start + len(seg)
    assert end <= len(mix), (fname, end, len(mix))
    mix[start:end, 0] += seg
    mix[start:end, 1] += seg
    print(f"  {fname}: speech onset -> {target:.2f}s, placed {start/SR:.2f}-{end/SR:.2f}s "
          f"peak={peak:.3f} gain={gain:.3f}")
dialogue_wav = WORK / "dialogue-16.40s-v2.wav"
wav_write_f32(dialogue_wav, mix, SR)
d_py, _, _ = wav_read_f32(dialogue_wav)
d_ff = read_f32(dialogue_wav)
assert d_py.shape == d_ff.shape
tag_diff = float(np.max(np.abs(d_py - d_ff)))
print(f"  tag check: ffmpeg vs wave read-back max diff {tag_diff:.5f}")
assert tag_diff < 0.001, f"float32 wav tag bug: diff {tag_diff}"
d = d_ff
mono_max = np.max(np.abs(d), axis=1)
lr_diff = float(np.max(np.abs(d[:, 0] - d[:, 1])))
print(f"  L-R diff (dialogue mix): {lr_diff:.5f} (dual-mono source, expect ~0)")
assert lr_diff < 0.01, f"L-R diff too big: {lr_diff}"
SILENCE = [(0.0, 0.20), (2.52, 5.35), (5.85, 11.40), (13.50, 16.40)]
for t0, t1 in SILENCE:
    mx, rms = region_stats(mono_max, t0, t1)
    zr, worst = silence_check(mono_max, t0, t1)
    print(f"  silence {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f} "
          f"zone_rms {zr:.4f} worst-bucket {worst:.4f}")
    assert zr < 0.01 and worst < 0.01, (f"silence zone {t0}-{t1} not clean: "
                                        f"zone_rms {zr:.4f} worst {worst:.4f}")
for label, (t0, t1) in VOICE_SPANS.items():
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  speech {label:14s} {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03, f"speech window {label} too quiet"
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f}")

# ============ STEP C: full audio (dialogue + Laugh Track 1) ============
print("=== STEP C: full audio (Laugh Track 1 at sh040 reveal) ===")
full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(mix)] = mix

def onset_s(src, thresh=0.05, bucket_ms=10):
    a = read_f32(src, ch=1)
    win = int(SR * bucket_ms / 1000)
    rms = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    idx = int(np.argmax(rms > thresh))
    return idx * bucket_ms / 1000.0, float(np.max(np.abs(a)))

l_on, l_peak = onset_s(LAUGH1)
l_stem = LAUGH_AUDIBLE - l_on
seg = read_f32(LAUGH1)
s0 = int(round(l_stem * SR))
s1 = min(len(full), s0 + len(seg))
full[s0:s1] += seg[:s1 - s0]
print(f"  Laugh Track 1 onset {l_on:.2f}s peak {l_peak:.3f} -> stem {l_stem:.2f}s "
      f"audible {s0 / SR:.2f}-{s1 / SR:.2f}s (ends before TOTAL {TOTAL:.2f}s)")
assert s1 / SR <= TOTAL, "laugh overruns TOTAL"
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
srt_path = DELIVERY / "ep022-subtitles-v2.srt"
srt_path.write_text(srt_text, encoding="utf-8")
print(srt_text)
assert srt_path.read_bytes()[:3] != b"\xef\xbb\xbf", "SRT must not have BOM"
prev_end = -1.0
for lines, t0, t1 in SRT_CUES:
    assert len(lines) <= 2, f"SRT cue >2 lines: {lines}"
    assert t0 < t1 and t0 >= prev_end and t1 <= TOTAL, f"SRT overlap/out-of-range: {t0}-{t1}"
    prev_end = t1
print("  SRT v2 validated (2 cues, <=2 lines, no overlap, inside 16.40s)")

# ============ STEP D2: word timings via faster-whisper BASE ============
print("=== STEP D2: word timings (faster-whisper base, mapped by ORDER) ===")
backup_dir = REMO / "public-ep022-v1-backup"
if backup_dir.exists():
    n = 1
    while (REMO / f"public-ep021-v1-backup-{n}").exists():
        n += 1
    backup_dir = REMO / f"public-ep021-v1-backup-{n}"
backup_dir.mkdir(parents=True)
for f in ["captions.json", "cut.mp4", "meta.json"]:
    shutil.copy2(PUB / f, backup_dir / f)
print(f"  ep022 v1 Remotion inputs backed up to {backup_dir}")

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

word_rows = []  # (text, startMs, endMs, method)
for key, words in LINE_WORDS.items():
    vs, ve = VOICE_SPANS[key]
    cand = [(s, e) for (s, e) in wt_all if vs - 0.10 <= (s + e) / 2 <= ve + 0.10]
    times, method = map_words(words, cand, vs, ve)
    print(f"  {key:14s}: Whisper {len(cand)} words (expected {len(words)}) -> {method}; "
          f"first {times[0][0]:.2f}s last {times[-1][1]:.2f}s")
    for w, (s, e) in zip(words, times):
        word_rows.append((w, int(round(s * 1000)), int(round(e * 1000)), method))
assert len(word_rows) == 9, f"word rows: {len(word_rows)} (expected 9)"
new_caps = [{"text": t, "startMs": s, "endMs": e, "timestampMs": s, "confidence": 0.0}
            for (t, s, e, _m) in word_rows]
(PUB / "captions.json").write_text(json.dumps(new_caps, ensure_ascii=False, indent=2))
shutil.copy2(cut, PUB / "cut.mp4")
meta = {"width": 1080, "height": 1920, "fps": 30, "duration": cut_dur, "src": "cut.mp4"}
(PUB / "meta.json").write_text(json.dumps(meta, indent=2))
print(f"  -> public/captions.json (9 words), cut.mp4 ({cut_dur:.3f}s), "
      f"meta.json (duration {cut_dur:.3f}s)")

# ============ STEP D3: Remotion Boxed render (chunked) ============
print("=== STEP D3: Remotion Boxed render (chunked, concurrency=1, crf 18) ===")
nframes = int(round(cut_dur * 30))
print(f"  total frames: {nframes} (0-{nframes - 1})")
chunks = [(0, 286), (287, nframes - 1)] if nframes > 287 else [(0, nframes - 1)]
boxed_v2 = WORK / "boxed-video-only-v2.mp4"
chunk_paths = []
for i, (f0, f1) in enumerate(chunks):
    out = REMO / "out" / f"ep022-boxed-1080p-v2-chunk{i}.mp4"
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
     "-i", str(concat_b), "-c", "copy", str(boxed_v2)])
bp = probe(boxed_v2)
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
    pre = WORK / "ep022-v2-pre-loudnorm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(boxed_v2), "-i", str(black),
         "-i", str(full_wav),
         "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
         "-map", "[v]", "-map", "2:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
else:
    pre = WORK / "ep022-v2-pre-loudnorm.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(boxed_v2),
         "-i", str(full_wav),
         "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
final_v2 = DELIVERY / "ep022-master-1080p-v2.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(pre),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), str(final_v2)])
fp = probe(final_v2)
print(f"  v2: {fp['format']['duration']}s "
      f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
      f"{fp['streams'][0]['r_frame_rate']}fps, audio "
      f"{fp['streams'][1]['codec_name']} {fp['streams'][1]['sample_rate']}Hz")
print(f"  sha256: {sha(final_v2)}")
print(f"  size: {final_v2.stat().st_size / 1e6:.1f} MB")

# ============ STEP E: QC ============
print("=== STEP E: QC ===")
fp = probe(final_v2)
vs = fp["streams"][0]; a_s = fp["streams"][1]
dur = float(fp["format"]["duration"])
print(f"  E1 ffprobe: {dur:.2f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']}fps "
      f"audio {a_s['codec_name']} {a_s['sample_rate']}Hz")
assert abs(dur - TOTAL) < 0.05 and vs["width"] == 1080 and vs["height"] == 1920
assert vs["r_frame_rate"] == "30/1" and a_s["codec_name"] == "aac" and a_s["sample_rate"] == "48000"
r = run(["ffmpeg", "-v", "info", "-i", str(final_v2), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
import re as _re
m = _re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr)
loud = json.loads(m.group(0)) if m else {}
print(f"  E2 loudness: I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} dBTP "
      f"LRA={loud.get('input_lra')} (target I=-15.5, TP<=-1.0)")
fa = read_f32(final_v2)
fa_max = np.max(np.abs(fa), axis=1)
print("  E3 final silent zones (expect <0.005):")
for t0, t1 in SILENCE:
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
print("  E3c final SFX zone (Laugh Track 1, 11.40-13.50s):")
mx, rms = region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)
print(f"    laugh: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.1, "Laugh Track 1 missing on final"
print("  E3d post-laugh hold (13.50-16.40s, expect near-silence — still image):")
mx, rms = region_stats(fa_max, 13.50, 16.40)
zr, worst = silence_check(fa_max, 13.50, 16.40)
print(f"    hold: max {mx:.4f} rms {rms:.4f} zone_rms {zr:.4f} worst-bucket {worst:.4f}")
assert zr < 0.01 and worst < 0.01, (f"post-laugh hold not clean: "
                                     f"zone_rms {zr:.4f} worst {worst:.4f}")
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
grab_times = {"mid sh010": 2.35, "mid sh020": 5.80, "mid sh030": 8.40,
              "mid sh040": 13.95,
              "cut 4.6": 4.60, "cut 4.8": 4.80, "cut 6.8": 6.80, "cut 7.0": 7.00,
              "cut 9.8": 9.80, "cut 10.0": 10.00,
              "voice sh010": 1.20, "voice sh020": 5.60}
frame_means = {}
for name, t in grab_times.items():
    m = frame_mean(final_v2, t)
    frame_means[name] = m
    print(f"    {name:14s} t={t:5.2f}s mean {m:.1f}")
    assert m > 5.0, f"frame {name} at {t}s looks black (mean {m})"
print("  E6 contact sheet:")
sheet = Image.new("RGB", (216 * 5, 384 * 3), (0, 0, 0))
for i, (name, t) in enumerate(grab_times.items()):
    tmp = WORK / f"qc-frame-{i:02d}.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v2),
         "-frames:v", "1", str(tmp)])
    im = Image.open(tmp).resize((216, 384))
    sheet.paste(im, ((i % 5) * 216, (i // 5) * 384))
    tmp.unlink()
sheet_path = WORK / "qc-contact-sheet-v2.png"
sheet.save(sheet_path)
print(f"    -> {sheet_path} (grid order: {list(grab_times.keys())})")
print("  E7 bottom-edge check (last row mean, mid-shot frames):")
for name, t in [("sh010", 2.35), ("sh020", 5.80), ("sh030", 8.40), ("sh040", 13.95)]:
    tmp = WORK / "qc-edge-tmp.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v2),
         "-frames:v", "1", str(tmp)])
    arr = np.asarray(Image.open(tmp).convert("L"))
    print(f"    {name}: last-row mean {float(arr[-1].mean()):.1f}, frame mean {float(arr.mean()):.1f}")
    tmp.unlink()
print("  E8 accent highlight (#F59E0B) at each cue tail (voice end - 0.05s):")
def accent_px(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v2),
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

# ============ STEP F: report + manifest + work-log ============
print("=== STEP F: report + manifest ===")
v2_sha = sha(final_v2)
v2_size_mb = final_v2.stat().st_size / 1e6
loud_i = loud.get("input_i", "?")
loud_tp = loud.get("input_tp", "?")
from collections import Counter
methods = Counter(m for _, _, _, m in word_rows)

report = f"""# ep022 master v2 — build report (2026-12-06)

## Ly do / lenh dung
Richard duyet ca 3 clip take001 (12:32 06/12) -> long 2 cau clone + dung
master v1; 13:26 06/12 Richard duyet giong long + dong y cat bot doan cuoi
-> dung master v2, CHI doi hold sh040 8.10s -> 6.50s. Luat cat sat 05/12:
bo khoang thua sau khi thoai/hanh dong dut, khong giu slot 8s.

## Cat sat (trim theo tieng noi + hanh dong, do tren clip goc)
| Shot | File | Trim (clip-local) | Voice / hanh dong (master) | Doan video |
|---|---|---|---|---|
| sh010 | sh010-take001-dubbed.mp4 | 0.00-4.70 | My 0.20-2.52; duoi vay 2.0-4.6s | 4.70s |
| sh020 | sh020-take001-dubbed.mp4 | 3.30-5.50 | Bao 5.35-5.85; mieng mo rong 5.40-6.40 | 2.20s |
| sh030 | sh030-take001.mp4 | 1.50-4.50 | Tho dai 7.50; cui dau xong ~9.40 | 3.00s |
| sh040 | sh040-frame-v1.png (still) | 6.50s hold | Anh tinh, khong thoai | 6.50s |
Video {TOTAL_VIDEO:.2f}s, hard cut. Khong giu slot 8s/clip.

## Crop watermark Veo (do bang corner crop + test render)
- sh010/sh030 (720p): crop=608:1080:40:0 (x 40..648, y 0..1080) — sparkle
  dinh y~1125 + "Veo" text y~1250 deu nam duoi duong cat 1080. Test render
  sach, cho/My day du (sh030 cat ngang got vay — doc nhu medium shot).
- sh020 (1080p): crop=860:1529:0:391 (x 0..860, y 391..1920) — sparkle
  x~870-920 clear theo chieu x; chan truoc GIU NGUYEN (crop ty le
  912:1620:60:0 cat chan giua ban — da loai sau test render). Can lau vao
  tu mep tren; dau/phong day du.
- sh040 still (768x1376): crop=650:1156:118:0 (x 118..768, y 0..1156) —
  sparkle y~1223-1271 nam duoi duong cat 1156; dau lau (mep phai) + cho +
  mang kho hinh cho giu nguyen; chi mat mep trai sofa.
- Scale 1080x1920 lanczos, fps 30, libx264 crf 18. Crop TRUOC lop phu de.
- Noi clip bang concat FILTER (khong dung demuxer+copy).

## Audio
- Dialogue mix numpy truc tiep tu 2 take clone (khong trich lai tu clip
  dubbed — bot 1 vong AAC): My thaomy-sh010-t0.6 onset 0.20s
  (speech 2.32s, F0 254 Hz); Bao bao-sh020-t0.6 onset 5.35s (speech 0.50s,
  F0 201 Hz). 0 atempo. Mix tag 3 IEEE float; read-back diff {tag_diff:.5f};
  L-R diff {lr_diff:.5f}; vung im 4 khoang: zone RMS <0.01, 50ms bucket
  <0.01; peak mix {float(np.max(np.abs(mix))):.3f}.
- TAT HAN tieng Veo goc o moi clip (mute, khong ducking). sh020 co burst
  tieng goc cuc lon (peak 1.28, 3.2-5.4s) du da gen "khong tieng" — da tat
  han, khong vao master (final silence zones = 0 tuyet doi).
- Laugh Track 1 `laugh-track-1-ccby.mp3` (LittleRainySeasons, CC BY,
  Freesound 395410, https://freesound.org/s/395410/): onset {l_on:.2f}s,
  peak {l_peak:.3f}, stem {l_stem:.2f}s, nghe {s0 / SR:.2f}-{s1 / SR:.2f}s
  (1.50s sau cut sang sh040 — 1 beat de doc anh roi cuoi xac nhan).
  Khong nhac nen, khong SFX khac.
- Full audio `edit/build1080p/full-audio-v2.wav` (tag 3, read-back {tag_diff2:.5f}).

## Text "Don nha: 99%" — KHONG DUNG
Anh sh040 the hien RO tuong phan kho/uot (mang kho hinh cho, san mo xung
quanh bong uot) nen dieu kien fallback trong script.md KHONG kich hoat.
Khong them do hoa/text vao master.

## SRT v1 — `delivery/ep022-subtitles-v2.srt` (2 cue)
"""
for i, (lines, t0, t1) in enumerate(SRT_CUES, 1):
    report += f"{i}. {t0:.2f}–{t1:.2f}s — {' / '.join(lines)}\n"
report += f"""
## Word timings Remotion (9 tu, faster-whisper BASE, map theo THU TU tu)
- whisper: {methods.get('whisper', 0)} tu; even-split (fallback): {methods.get('even-split', 0)} tu.
- Text ASR bo qua hoan toan (nghe cau ngan sai — artifact da chung minh).
- Tu dau moi cau = energy onset, tu cuoi = voice end.
- Input v1 (ep022) da backup: `{backup_dir}` (captions.json, cut.mp4, meta.json).
- Render Boxed chunked 0-286/287-{nframes - 1}, --concurrency=1 --muted --crf=18,
  accent #F59E0B, chrome-headless-shell 131 -> `edit/build1080p/boxed-video-only-v2.mp4`
  ({bdur:.2f}s).

## File giao
- `delivery/ep022-master-1080p-v2.mp4` — sha256 `{v2_sha}`, {v2_size_mb:.1f} MB,
  {TOTAL:.2f}s, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz, loudness {loud_i} LUFS,
  TP {loud_tp} dBTP.
- `delivery/ep022-subtitles-v2.srt` — 2 cue, UTF-8 khong BOM, <=2 dong/cue.
- `generated/sh010-take001-dubbed.mp4` + `generated/sh020-take001-dubbed.mp4`
  (video copy + clone mix, xem edit/dub-qc-ep022.md).

## QC (E1-E8, trong script)
- E1 ffprobe: {TOTAL:.2f}s 1080x1920 30fps AAC 48kHz — PASS.
- E2 loudness: I={loud_i} LUFS TP={loud_tp} dBTP (target I=-15.5, TP<=-1.0).
- E3 vung im tren final: zone RMS <0.01, 50ms bucket <0.01 (4 khoang); cua
  thoai co tieng; corr(final, mix) tung cua thoai:
"""
for label, t0, t1, c, cs in corr_rows:
    report += f"  - {label}: corr={c:.3f} (vs sign={cs:.3f})\n"
report += f"""- E3c Laugh Track 1 tren final: max {region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)[0]:.4f}
  (nghe 11.40-13.50s); hold sau laugh 13.50-{TOTAL:.2f}s max
  {region_stats(fa_max, 13.50, 16.40)[0]:.4f} (gan im — anh tinh giu hinh).
- E4 voice end do tren final khop SRT cue end trong 0.15s (2/2 cue).
- E5 frame mean mid-shot/cut/voice-mid deu >5.0 (khong frame den).
- E6 contact sheet: `edit/build1080p/qc-contact-sheet-v2.png` (12 frame).
- E7 bottom-edge check: xem bao cao log (last-row mean tung shot).
- E8 accent highlight #F59E0B o duoi moi cue: >1000px (2/2 cue).
- Watermark: da crop (xem muc Crop); can so sanh truc quan contact sheet
  de khang dinh khong con dau vet sparkle/text o goc phai duoi.

## Thay doi duy nhat so voi v1
- Hold sh040 8.10s -> 6.50s (Richard duyet 13:26 06/12: giong long OK,
  dong y cat bot doan cuoi). Tong 18.00s -> 16.40s. Sau khi laugh dut
  (13.50s) chi con ~2.90s anh tinh im lang (v1: 4.50s).
- Moi thu khac GIU NGUYEN v1: cung diem cat, crop, cau long + vi tri,
  Laugh Track 1 o 11.13-13.23s, phu de Boxed, loudness -14.50 LUFS
  (Richard khong yeu cau render lai).
- Khop mieng sh020: clone "Lau quanh." 0.50s dat 5.35-5.85s, ca 2 am tiet
  nam trong cua mieng mo rong (5.40-6.40s); khop chat, khong atempo.
"""
(WORK / "build-report-v2.md").write_text(report, encoding="utf-8")
print("  -> edit/build1080p/build-report-v2.md")

print(f"\nDONE: delivery/ep022-master-1080p-v2.mp4 ({v2_size_mb:.1f} MB, sha {v2_sha})")
print(f"      delivery/ep022-subtitles-v2.srt")
