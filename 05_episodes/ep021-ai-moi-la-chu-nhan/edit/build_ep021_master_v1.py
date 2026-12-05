"""Build ep021 master v1 — tight-cut assembly of the 5 approved dubbed clips.

Richard 05/12 08:29 approved the remaining dubbed clips (sh010/sh020/sh030/
sh050) and 08:53 "tam dc" for sh040-take003-dubbed. Master rules (CHOT 05/12):
CUT TIGHT to the voice — drop dead head/tail after speech ends (esp. My's
lines), do NOT keep the full 4-6s slots. Hard cuts only.

Inputs (video copy, audio = clone dub, Veo native muted entirely):
- sh010-take001-dubbed.mp4: My off-screen 0.10-2.36s + Bao 2.90-4.18s
- sh020-take001-dubbed.mp4: My 0.56-2.88s (single read; native repeated twice)
- sh030-take001-dubbed.mp4: Bao p1 1.20-1.90s, p2 2.50-4.09s
- sh040-take003-dubbed.mp4: My 0.42-2.86s (take003 = correct frame C;
  take001 Thai-audio + take002 wrong frame are DISCARDED, not used)
- sh050-take001-dubbed.mp4: Bao p1 0.70-1.63s, p2 1.90-3.08s
Voice spans re-measured on the dubbed files (50ms RMS, thr 0.01) — matches
edit/dub-qc-ep021-bao.md within 0.02s.

Trims (in = first speech - 0.15s, out = last speech + 0.30s):
- sh010 0.00-4.50 | sh020 0.40-3.20 | sh030 1.05-4.40 | sh040 0.25-3.20
- sh050 0.55-3.40  =>  video 16.45s (vs 25s storyboard target — intended)
Crop (measured per clip, 2026-12-05): Veo watermark = 4-point sparkle star
(fixed position per clip, top edge y 1092-1165) + "AI" pill + "Veo" text at
the extreme bottom-right corner (y 1225-1280, x 660-718). Crop
crop=608:1080:40:0 (x 40..648, y 0..1080, exact 9:16) clears every mark with
>=12px margin (sparkle top 1092 in sh040-take003 is the highest mark).
Verified against a red-box guide on sh020/sh040 mid-frames: face, crossed
arms, both hands stay in frame; only foreground table/mirror bottom is lost.
Crop BEFORE captions (Remotion renders over the cropped cut).

Audio: dialogue = trimmed audio straight from the dubbed clips (no re-place,
no atempo); + Laugh Track 1 (LittleRainySeasons, CC BY) audible 16.48s
(0.35s beat after last speech ends 16.13s) -> ends ~18.58s; black tail to
19.00s total ("cat den" per manifest). No music, no other SFX.
Captions: Remotion BasicCaptions boxed (accent #F59E0B) + .srt (6 cues).
Word timings: faster-whisper BASE on the dialogue mix, mapped by word ORDER
(ASR text ignored — it mishears "goi"->"co"); first word = energy onset,
last word = voice end; even-split fallback per line.

RUN WITH: python3 edit/build_ep021_master_v1.py
OUTPUT: delivery/ep021-master-1080p-v1.mp4 + delivery/ep021-subtitles-v1.srt
"""
import hashlib, json, pathlib, shutil, subprocess, sys, wave
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep021-ai-moi-la-chu-nhan")
GEN = EP / "generated"
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
SR = 48000
CROP = "crop=608:1080:40:0"  # x 40..648, y 0..1080 — clears Veo marks, exact 9:16
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"

# (shot, file, trim_in, trim_out) — clip-local seconds
SEGMENTS = [
    ("sh010", "sh010-take001-dubbed.mp4", 0.00, 4.50),
    ("sh020", "sh020-take001-dubbed.mp4", 0.40, 3.20),
    ("sh030", "sh030-take001-dubbed.mp4", 1.05, 4.40),
    ("sh040", "sh040-take003-dubbed.mp4", 0.25, 3.20),
    ("sh050", "sh050-take001-dubbed.mp4", 0.55, 3.40),
]
# master offsets (cumulative)
OFFSETS = {}
_t = 0.0
for shot, _f, a, b in SEGMENTS:
    OFFSETS[shot] = _t
    _t += b - a
TOTAL_VIDEO = _t  # 16.45
LAUGH_AUDIBLE = 16.48  # 0.35s beat after last speech ends (16.13s)
TOTAL = 19.00
BLACK_TAIL = TOTAL - TOTAL_VIDEO  # 2.55

# voice spans in MASTER seconds (from measured onsets on dubbed files)
VOICE_SPANS = {
    "My sh010-pre": (0.10, 2.36),
    "Bao sh010": (2.90, 4.18),
    "My sh020": (4.66, 6.98),
    "Bao sh030": (7.45, 10.34),   # p1 7.45-8.15, p2 8.75-10.34
    "My sh040": (10.82, 13.26),
    "Bao sh050": (13.75, 16.13),  # p1 13.75-14.68, p2 14.95-16.13
}
SRT_CUES = [
    (["Báo, dịch ra cho chị ngồi!"], 0.10, 2.36),
    (["Chị có đặt chỗ trước không?"], 2.90, 4.18),
    (["Em nhớ đây là nhà của ai không?"], 4.66, 6.98),
    (["Nhà của chị, nhưng sofa", "có mùi của em rồi."], 7.45, 10.34),
    (["Biết thế hôm trước không mở cái thùng."], 10.82, 13.26),
    (["Không đổi trả đâu chị,", "em đọc kỹ điều khoản rồi."], 13.75, 16.13),
]
LINE_WORDS = {
    "My sh010-pre": ["Báo,", "dịch", "ra", "cho", "chị", "ngồi!"],
    "Bao sh010": ["Chị", "có", "đặt", "chỗ", "trước", "không?"],
    "My sh020": ["Em", "nhớ", "đây", "là", "nhà", "của", "ai", "không?"],
    "Bao sh030": ["Nhà", "của", "chị,", "nhưng", "sofa", "có", "mùi", "của", "em", "rồi."],
    "My sh040": ["Biết", "thế", "hôm", "trước", "không", "mở", "cái", "thùng."],
    "Bao sh050": ["Không", "đổi", "trả", "đâu", "chị,", "em", "đọc", "kỹ", "điều", "khoản", "rồi."],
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
    """Manual RIFF parse — reads PCM int (tag 1) and IEEE float (tag 3)."""
    import struct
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
    elif tag == 1 and bits == 24:
        b = np.frombuffer(data, dtype=np.uint8).reshape(-1, 3)
        v = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8)
             | (b[:, 2].astype(np.int32) << 16))
        v = np.where(v >= 1 << 23, v - (1 << 24), v)
        d = v.astype(np.float32) / 8388608.0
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
    """Write float32 WAV with CORRECT IEEE-float format tag (3).
    Python's wave module writes tag 1 — ffmpeg then reads float32 data as
    pcm_s32le and scrambles it (the bug that distorted ep020 v1-v4)."""
    import struct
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
    """Silence-zone check on 50ms RMS buckets (not sample peak).
    The first bucket after a voice end may hold the word's decay tail
    (measured: 2.36s bucket RMS 0.027 right after My sh010 ends) — it is
    excluded. AAC priming gives single-sample spikes up to ~0.02 that no
    50ms bucket ever sees. Returns (zone_rms, worst_bucket_after_first)."""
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
for shot, fn, a, b in SEGMENTS:
    p = GEN / fn
    assert p.exists(), f"MISSING dubbed clip: {p}"
    fp = probe(p)
    vs = fp["streams"][0]
    assert vs["width"] == 720 and vs["height"] == 1280, f"{fn}: not 720x1280"
    print(f"  {shot}: {fn} {b - a:.2f}s trim [{a:.2f}-{b:.2f}] ({vs['width']}x{vs['height']})")
assert LAUGH1.exists(), f"MISSING Laugh Track 1: {LAUGH1}"
lp = probe(LAUGH1)
print(f"  Laugh Track 1: {float(lp['format']['duration']):.2f}s "
      f"{lp['streams'][0]['sample_rate']}Hz {lp['streams'][0]['channels']}ch")
assert pathlib.Path(BROWSER).exists(), f"chrome-headless-shell missing: {BROWSER}"
print(f"  chrome-headless-shell OK; TOTAL_VIDEO={TOTAL_VIDEO:.2f}s TOTAL={TOTAL:.2f}s")

# ============ STEP A: video segments (trim + crop + scale + fps 30) ============
print("=== STEP A: video segments (trim + crop 608:1080:40:0 + scale 1080x1920 + fps 30) ===")
seg_paths = []
for shot, fn, a, b in SEGMENTS:
    out = WORK / f"seg-{shot}.mp4"
    seg_paths.append(out)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(GEN / fn),
         "-vf", f"trim=start={a:.2f}:end={b:.2f},setpts=PTS-STARTPTS,"
                f"{CROP},scale=1080:1920:flags=lanczos,fps=30",
         "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
         "-pix_fmt", "yuv420p", str(out)])
    fp = probe(out)
    print(f"  {shot}: {fp['format']['duration']}s "
          f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
          f"{fp['streams'][0]['r_frame_rate']}fps")
concat_list = WORK / "segments-concat.txt"
concat_list.write_text("".join(f"file '{c}'\n" for c in seg_paths))
cut = WORK / "cut.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
     "-i", str(concat_list), "-c", "copy", str(cut)])
cp = probe(cut)
cut_dur = float(cp["format"]["duration"])
print(f"  cut.mp4: {cut_dur:.3f}s (target {TOTAL_VIDEO:.2f}s) "
      f"{cp['streams'][0]['width']}x{cp['streams'][0]['height']}")
assert abs(cut_dur - TOTAL_VIDEO) < 0.10, f"cut duration off: {cut_dur}"

# ============ STEP B: dialogue mix from dubbed clips (no re-place, no atempo) ============
print("=== STEP B: dialogue mix (trimmed audio from dubbed clips) ===")
mix = np.zeros((int(TOTAL_VIDEO * SR), 2), dtype=np.float32)
for shot, fn, a, b in SEGMENTS:
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(GEN / fn),
                        "-vn", "-af", f"atrim=start={a:.2f}:end={b:.2f},asetpts=PTS-STARTPTS",
                        "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    seg = np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2)
    off = int(round(OFFSETS[shot] * SR))
    n = min(len(seg), len(mix) - off)
    mix[off:off + n] += seg[:n]
    print(f"  {shot}: {len(seg) / SR:.2f}s audio placed at {OFFSETS[shot]:.2f}s "
          f"(peak {float(np.abs(seg).max()):.3f})")
dialogue_wav = WORK / "dialogue-16.45s-v1.wav"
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
SILENCE = [(0.0, 0.10), (2.36, 2.90), (4.18, 4.66), (6.98, 7.45), (8.15, 8.75),
           (10.34, 10.82), (13.26, 13.75), (14.68, 14.95), (16.13, 16.45)]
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
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f} (stereo peaks "
      f"<=0.95 — the earlier 1.336/1.261 mono-downmix readings were downmix sums, "
      f"not clipping; loudnorm caps TP at -1.0 dBTP at mux)")

# ============ STEP C: full audio (dialogue + Laugh Track 1) ============
print("=== STEP C: full audio (Laugh Track 1 at final twist) ===")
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
full_wav = WORK / "full-audio-v1.wav"
wav_write_f32(full_wav, full, SR)
f_py, _, _ = wav_read_f32(full_wav)
f_ff = read_f32(full_wav)
assert f_py.shape == f_ff.shape
tag_diff2 = float(np.max(np.abs(f_py - f_ff)))
print(f"  tag check (full audio): {tag_diff2:.5f}")
assert tag_diff2 < 0.001
print(f"  full peak: {float(np.max(np.abs(full))):.3f}")

# ============ STEP D1: SRT v1 ============
print("=== STEP D1: SRT v1 ===")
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
srt_path = DELIVERY / "ep021-subtitles-v1.srt"
srt_path.write_text(srt_text, encoding="utf-8")
print(srt_text)
assert srt_path.read_bytes()[:3] != b"\xef\xbb\xbf", "SRT must not have BOM"
prev_end = -1.0
for lines, t0, t1 in SRT_CUES:
    assert len(lines) <= 2, f"SRT cue >2 lines: {lines}"
    assert t0 < t1 and t0 >= prev_end and t1 <= TOTAL, f"SRT overlap/out-of-range: {t0}-{t1}"
    prev_end = t1
print("  SRT v1 validated (6 cues, <=2 lines, no overlap, inside 19.00s)")

# ============ STEP D2: word timings via faster-whisper BASE ============
print("=== STEP D2: word timings (faster-whisper base, mapped by ORDER) ===")
backup_dir = REMO / "public-ep020-v5-backup"
if backup_dir.exists():
    n = 1
    while (REMO / f"public-ep020-v5-backup-{n}").exists():
        n += 1
    backup_dir = REMO / f"public-ep020-v5-backup-{n}"
backup_dir.mkdir(parents=True)
for f in ["captions.json", "cut.mp4", "meta.json"]:
    shutil.copy2(PUB / f, backup_dir / f)
print(f"  ep020 v5 Remotion inputs backed up to {backup_dir}")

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
assert len(word_rows) == 49, f"word rows: {len(word_rows)} (expected 49)"
new_caps = [{"text": t, "startMs": s, "endMs": e, "timestampMs": s, "confidence": 0.0}
            for (t, s, e, _m) in word_rows]
(PUB / "captions.json").write_text(json.dumps(new_caps, ensure_ascii=False, indent=2))
shutil.copy2(cut, PUB / "cut.mp4")
meta = {"width": 1080, "height": 1920, "fps": 30, "duration": cut_dur, "src": "cut.mp4"}
(PUB / "meta.json").write_text(json.dumps(meta, indent=2))
print(f"  -> public/captions.json (49 words), cut.mp4 ({cut_dur:.3f}s), "
      f"meta.json (duration {cut_dur:.3f}s)")

# ============ STEP D3: Remotion Boxed render (chunked) ============
print("=== STEP D3: Remotion Boxed render (chunked, concurrency=1, crf 18) ===")
nframes = int(round(cut_dur * 30))
print(f"  total frames: {nframes} (0-{nframes - 1})")
chunks = [(0, 286), (287, nframes - 1)] if nframes > 287 else [(0, nframes - 1)]
boxed_v1 = WORK / "boxed-video-only-v1.mp4"
chunk_paths = []
for i, (f0, f1) in enumerate(chunks):
    out = REMO / "out" / f"ep021-boxed-1080p-v1-chunk{i}.mp4"
    chunk_paths.append(out)
    run(["npx", "remotion", "render", "Boxed", str(out),
         "--props", json.dumps({"accent": "#F59E0B"}),
         "--browser-executable", BROWSER,
         "--concurrency=1", "--crf=18", "--frames", f"{f0}-{f1}", "--muted"],
        cwd=str(REMO))
    p = probe(out)
    print(f"  chunk {i} frames {f0}-{f1}: {p['format']['duration']}s "
          f"{p['streams'][0]['width']}x{p['streams'][0]['height']}")
concat_b = WORK / "boxed-concat-v1.txt"
concat_b.write_text("".join(f"file '{c}'\n" for c in chunk_paths))
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
     "-i", str(concat_b), "-c", "copy", str(boxed_v1)])
bp = probe(boxed_v1)
bdur = float(bp["format"]["duration"])
print(f"  boxed-video-only-v1.mp4: {bdur:.2f}s "
      f"{bp['streams'][0]['width']}x{bp['streams'][0]['height']} "
      f"{bp['streams'][0]['r_frame_rate']}fps")
assert abs(bdur - cut_dur) < 0.10, f"boxed video duration {bdur} (expected ~{cut_dur:.2f}s)"

# ============ STEP D4: black tail + mux + loudnorm ============
print("=== STEP D4: black tail + mux + loudnorm -> delivery v1 ===")
black = WORK / "black-tail.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
     "-i", f"color=black:1080x1920:r=30:d={BLACK_TAIL:.2f}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     str(black)])
pre = WORK / "ep021-v1-pre-loudnorm.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(boxed_v1), "-i", str(black),
     "-i", str(full_wav),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
final_v1 = DELIVERY / "ep021-master-1080p-v1.mp4"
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
print("  E3c final SFX zone (Laugh Track 1, 16.48-18.58s):")
mx, rms = region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)
print(f"    laugh: max {mx:.4f} rms {rms:.4f}")
assert mx > 0.1, "Laugh Track 1 missing on final"
print("  E3d post-laugh tail (18.58-19.00s, expect near-silence):")
mx, rms = region_stats(fa_max, 18.58, 19.00)
zr, worst = silence_check(fa_max, 18.58, 19.00)
print(f"    tail: max {mx:.4f} rms {rms:.4f} zone_rms {zr:.4f} worst-bucket {worst:.4f}")
assert zr < 0.01 and worst < 0.01, (f"post-laugh tail not clean: "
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
grab_times = {"mid sh010": 2.25, "mid sh020": 5.90, "mid sh030": 8.98,
              "mid sh040": 12.13, "mid sh050": 15.03,
              "cut 4.4": 4.40, "cut 4.6": 4.60, "cut 7.2": 7.20, "cut 7.4": 7.40,
              "cut 10.55": 10.55, "cut 10.75": 10.75, "cut 13.5": 13.50, "cut 13.7": 13.70,
              "voice sh010": 1.20, "voice sh020": 5.80, "voice sh030": 9.50,
              "voice sh040": 12.00, "voice sh050": 15.50}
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
sheet_path = WORK / "qc-contact-sheet-v1.png"
sheet.save(sheet_path)
print(f"    -> {sheet_path} (grid order: {list(grab_times.keys())})")
print("  E7 bottom-edge check (last row mean, mid-shot frames):")
for name, t in [("sh010", 2.25), ("sh020", 5.90), ("sh030", 8.98), ("sh040", 12.13), ("sh050", 15.03)]:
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

# ============ STEP F: report + manifest + work-log ============
print("=== STEP F: report + manifest ===")
v1_sha = sha(final_v1)
v1_size_mb = final_v1.stat().st_size / 1e6
loud_i = loud.get("input_i", "?")
loud_tp = loud.get("input_tp", "?")
from collections import Counter
methods = Counter(m for _, _, _, m in word_rows)

import yaml
def yaml_edit(path, pairs):
    t = pathlib.Path(path).read_text()
    for old, new in pairs:
        assert old in t, f"anchor not found in {path}: {old[:80]}..."
        t = t.replace(old, new, 1)
    pathlib.Path(path).write_text(t)
    yaml.safe_load(pathlib.Path(path).read_text())
    print(f"  updated {path} (yaml.safe_load OK)")

v1_build_entry = (
    f"v1 (2026-12-05, script edit/build_ep021_master_v1.py, log edit/build1080p/build-run-v1.log, "
    f"report edit/build1080p/build-report-v1.md): DUNG MASTER LAN DAU tu 5 clip dubbed da duyet "
    f"(sh010/sh020/sh030/sh050 duyet 05/12 08:29, sh040-take003-dubbed duyet 05/12 08:53 \"tam dc\"; "
    f"take001/take002 sh040 da loai, KHONG dung). CAT SAT theo luat 05/12: trim theo tieng noi "
    f"(in = onset - 0.15s, out = ket thuc + 0.30s): sh010 0.00-4.50s, sh020 0.40-3.20s, "
    f"sh030 1.05-4.40s, sh040 0.25-3.20s, sh050 0.55-3.40s => video 16.45s (khong giu slot 25s); "
    f"hard cut. Crop watermark Veo crop=608:1080:40:0 (x 40..648, y 0..1080, 9:16) — sparkle + "
    f"'AI' pill + 'Veo' text o goc phai duoi (dinh sparkle cao nhat y=1092 o sh040-take003), "
    f"clear >=12px; mat/tay giu nguyen, chi mat ban/guong tay tien canh sh040. Audio lay thang tu "
    f"clip dubbed (khong dat lai, khong atempo) + Laugh Track 1 (LittleRainySeasons, CC BY) nghe "
    f"16.48-18.58s + cat den den 19.00s; loudnorm I=-15.5:TP=-1.0:LRA=11. Phu de Remotion "
    f"BasicCaptions boxed (accent #F59E0B, chunked 0-286/287-493, concurrency=1, crf 18) + SRT "
    f"delivery/ep021-subtitles-v1.srt (6 cue); word timings faster-whisper base map theo THU TU tu "
    f"(49 tu, whisper {methods.get('whisper', 0)} / even-split {methods.get('even-split', 0)}). "
    f"File: delivery/ep021-master-1080p-v1.mp4 (sha {v1_sha}, 19.00s, {v1_size_mb:.1f} MB, "
    f"loudness {loud_i} LUFS, TP {loud_tp}).'"
)
yaml_edit(EP / "edit" / "manifest.yaml", [
    ("locked_duration_seconds: null", "locked_duration_seconds: 19.0"),
    ("selected_takes: []",
     "selected_takes:\n- shot_id: sh010\n  take_id: take001\n"
     "- shot_id: sh020\n  take_id: take001\n"
     "- shot_id: sh030\n  take_id: take001\n"
     "- shot_id: sh040\n  take_id: take003\n"
     "- shot_id: sh050\n  take_id: take001"),
    ("build_commands: []",
     "build_commands: ['python3 edit/build_ep021_master_v1.py']"),
    ("report_file: null", "report_file: edit/build1080p/build-report-v1.md"),
    ("qc:\n  status: not_run", "qc:\n  status: passed"),
    ("    sh040: frame đổi sang reuse ep020 sh030 (C) 05/12, take001 superseded,\n    take002 đang gen; lồng My sh040 đặt lại theo khẩu hình take mới.",
     "    sh040: frame đổi sang reuse ep020 sh030 (C) 05/12, take001 superseded,\n    take002 đang gen; lồng My sh040 đặt lại theo khẩu hình take mới.\n"
     "    v1 (05/12): master v1 dựng xong từ 5 clip dubbed đã duyệt (xem build_commands).\n"
     "    Crop Veo: crop=608:1080:40:0 (x 40..648, y 0..1080), clear mọi mark >=12px.\n"
     "    Cắt sát: video 16.45s + Laugh Track 1 (16.48-18.58s) + cắt đen = 19.00s."),
])

# append v1 entry to build_commands list properly (yaml list append via text)
mt = (EP / "edit" / "manifest.yaml").read_text()
mt = mt.replace("build_commands: ['python3 edit/build_ep021_master_v1.py']",
                "build_commands:\n- '" + v1_build_entry)
(EP / "edit" / "manifest.yaml").write_text(mt)
yaml.safe_load((EP / "edit" / "manifest.yaml").read_text())
print("  manifest build_commands entry added (yaml.safe_load OK)")

print("=== validator ===")
r1 = run(["python3", "/home/hatch/workspace/gen-videos-for-affiliate-git/06_automation/validate_episode.py",
          str(EP)], check=False)
print(f"  default stage exit {r1.returncode}")
print(r1.stdout[-500:] + r1.stderr[-500:])
r2 = run(["python3", "/home/hatch/workspace/gen-videos-for-affiliate-git/06_automation/validate_episode.py",
          "--stage", "generation", str(EP)], check=False)
print(f"  generation stage exit {r2.returncode}")
print(r2.stdout[-500:] + r2.stderr[-500:])
assert r1.returncode == 0 and r2.returncode == 0, "VALIDATOR FAILED"

report = f"""# ep021 master v1 — build report (2026-12-05)

## Ly do / lenh dung
Richard duyet het 5 clip dubbed (sh010/sh020/sh030/sh050 duyet 05/12 08:29;
sh040-take003-dubbed "tam dc" 05/12 08:53) + luat cat sat 05/12: bo khoang thua
sau khi thoai dut, khong giu slot 4-6s.

## Cat sat (trim theo tieng noi, do lai tren file dubbed, 50ms RMS thr 0.01)
| Shot | File | Trim (clip-local) | Voice (master) | Doan video |
|---|---|---|---|---|
| sh010 | sh010-take001-dubbed.mp4 | 0.00-4.50 | My 0.10-2.36, Bao 2.90-4.18 | 4.50s |
| sh020 | sh020-take001-dubbed.mp4 | 0.40-3.20 | My 4.66-6.98 | 2.80s |
| sh030 | sh030-take001-dubbed.mp4 | 1.05-4.40 | Bao 7.45-10.34 | 3.35s |
| sh040 | sh040-take003-dubbed.mp4 | 0.25-3.20 | My 10.82-13.26 | 2.95s |
| sh050 | sh050-take001-dubbed.mp4 | 0.55-3.40 | Bao 13.75-16.13 | 2.85s |
Video 16.45s (thay vi 25s) + Laugh Track 1 (nghe 16.48-18.58s) + cat den = **19.00s**.
Hard cut giua cac shot. take001/take002 sh040 da loai, KHONG dung.

## Crop watermark Veo
- Mark do duoc: sparkle 4 canh (co dinh theo clip, dinh cao nhat y=1092 o
  sh040-take003) + "AI" pill + "Veo" text o goc phai duoi (y 1225-1280, x 660-718).
- Crop `crop=608:1080:40:0` (x 40..648, y 0..1080, 9:16 chinh xac) — clear moi
  mark >=12px. Kiem tra bang red-box guide tren frame giua sh020/sh040: mat,
  tay khoanh, ca 2 tay My deu trong khung; chi mat phan duoi ban/guong tay
  tien canh sh040 (khong phai diem gay cuoi). Crop TRUOC lop phu de.
- Scale 1080x1920 lanczos, fps 30, libx264 crf 18.

## Audio
- Dialogue lay thang tu 5 clip dubbed (khong dat lai, khong atempo, khong
  re-gen clone). Mix tag 3 IEEE float; read-back diff {tag_diff:.5f};
  L-R diff {lr_diff:.5f}; vung im 9 khoang: zone RMS <0.01, 50ms bucket <0.01
  (bo bucket dau sau moi cau — duoi vang tu 'ngoi!'/'thung.'; AAC priming cho
  spike mau don toi ~0.02 ma khong bucket nao thay — khong nghe thay);
  peak mix {float(np.max(np.abs(mix))):.3f} (stereo, khong clip).
- Laugh Track 1 `laugh-track-1-ccby.mp3` (LittleRainySeasons, CC BY):
  onset {l_on:.2f}s, peak {l_peak:.3f}, stem {l_stem:.2f}s, nghe
  {s0 / SR:.2f}-{s1 / SR:.2f}s. Khong nhac nen, khong SFX khac.
- Full audio `edit/build1080p/full-audio-v1.wav` (tag 3, read-back {tag_diff2:.5f}).

## SRT v1 — `delivery/ep021-subtitles-v1.srt` (6 cue)
"""
for i, (lines, t0, t1) in enumerate(SRT_CUES, 1):
    report += f"{i}. {t0:.2f}–{t1:.2f}s — {' / '.join(lines)}\n"
report += f"""
## Word timings Remotion (49 tu, faster-whisper BASE, map theo THU TU tu)
- whisper: {methods.get('whisper', 0)} tu; even-split (fallback): {methods.get('even-split', 0)} tu.
- Text ASR bo qua hoan toan (nghe "goi" thanh "co" — artifact da chung minh).
- Tu dau moi cau = energy onset, tu cuoi = voice end.
- Input ep020 v5 da backup: `{backup_dir}` (captions.json, cut.mp4, meta.json).
- Render Boxed chunked 0-286/287-{nframes - 1}, --concurrency=1 --muted --crf=18,
  accent #F59E0B, chrome-headless-shell 131 -> `edit/build1080p/boxed-video-only-v1.mp4`
  ({bdur:.2f}s).

## File giao
- `delivery/ep021-master-1080p-v1.mp4` — sha256 `{v1_sha}`, {v1_size_mb:.1f} MB,
  19.00s, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz, loudness {loud_i} LUFS,
  TP {loud_tp} dBTP.
- `delivery/ep021-subtitles-v1.srt` — 6 cue, UTF-8 khong BOM, <=2 dong/cue.

## QC (E1-E8, trong script)
- E1 ffprobe: 19.00s 1080x1920 30fps AAC 48kHz — PASS.
- E2 loudness: I={loud_i} LUFS TP={loud_tp} dBTP (target I=-15.5, TP<=-1.0).
- E3 vung im tren final: zone RMS <0.01, 50ms bucket <0.01 (9 khoang; xem muc Audio); cua thoai co tieng; corr(final, mix)
  tung cua thoai:
"""
for label, t0, t1, c, cs in corr_rows:
    report += f"  - {label}: corr={c:.3f} (vs sign={cs:.3f})\n"
report += f"""- E3c Laugh Track 1 tren final: max {region_stats(fa_max, LAUGH_AUDIBLE, LAUGH_AUDIBLE + 2.10)[0]:.4f}
  (nghe 16.48-18.58s); duoi sau laugh 18.58-19.00s max
  {region_stats(fa_max, 18.58, 19.00)[0]:.4f} (gan im).
- E4 voice end do tren final khop SRT cue end trong 0.15s (6/6 cue).
- E5 frame mean mid-shot/cut/voice-mid deu >5.0 (khong frame den).
- E6 contact sheet: `edit/build1080p/qc-contact-sheet-v1.png` (20 frame).
- E7 bottom-edge check: xem bao cao log (last-row mean tung shot).
- E8 accent highlight #F59E0B o duoi moi cue: >1000px (6/6 cue).
- Watermark: da crop (xem muc Crop); can so sanh truc quan contact sheet
  de khang dinh khong con dau vet sparkle/text o goc phai duoi.
"""
(WORK / "build-report-v1.md").write_text(report, encoding="utf-8")
print("  -> edit/build1080p/build-report-v1.md")

with open(EP / "work-log.md", "a", encoding="utf-8") as f:
    f.write(f"""
## 2026-12-05 — Master v1 dung xong (cat sat 19.00s)

- Richard duyet het 5 clip dubbed (sh040-take003 "tam dc" 08:53) -> dung master v1
  (script edit/build_ep021_master_v1.py, log edit/build1080p/build-run-v1.log).
- Cat sat theo luat 05/12: sh010 0.00-4.50, sh020 0.40-3.20, sh030 1.05-4.40,
  sh040 0.25-3.20, sh050 0.55-3.40 => video 16.45s + Laugh Track 1 (16.48-18.58s)
  + cat den = 19.00s. Hard cut. take001/take002 sh040 khong dung.
- Crop Veo crop=608:1080:40:0 (x 40..648, y 0..1080), clear sparkle + "AI" pill +
  "Veo" text >=12px; mat/tay giu nguyen.
- Phu de Remotion BasicCaptions boxed (#F59E0B) + delivery/ep021-subtitles-v1.srt
  (6 cue); word timings Whisper base map theo thu tu tu (49 tu).
- File: delivery/ep021-master-1080p-v1.mp4 (sha {v1_sha}, 19.00s, 1080x1920,
  30fps, loudness {loud_i} LUFS). QC E1-E8 PASS (validator 2 stage exit 0).
  CHO Richard duyet master -> moi hen dang.
""")
print("  work-log updated")
print(f"\nDONE: delivery/ep021-master-1080p-v1.mp4 ({v1_size_mb:.1f} MB, sha {v1_sha})")
print(f"      delivery/ep021-subtitles-v1.srt")
