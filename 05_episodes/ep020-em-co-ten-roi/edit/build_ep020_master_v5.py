"""Build ep020 master v5 — ALL-CLONE re-dub at NATURAL speed (NO atempo > 1.15x).

Richard 17:12 (heard v4): "Voice long tieng bi loi roi, lam lai di" — re-dub ALL
dialogue. DIAGNOSIS (confirmed by measurement): v3/v4 word-aligned clones with
atempo to fit the native mouth windows — "em" sh030 at 2.17x, pre-sh050 1.43x,
Bao sh050 1.30x, sh040 1.15-1.25x. Stretch >=1.3x is audible immediately
(fast-forward / warped / robot). Suspect #2 (unconfirmed): the Bao clone is
inherently weak (reference is only 2.8s of real speech).

v5 METHOD (new): re-gen ALL 8 lines fresh on Colab T4 session ep020-dub-v5
(VieNeu v3 Turbo, presets BaoClone/ThaoMyVeo as v1/v3; session stopped, slot
freed; NO v1/v3 clone files in the mix). FACT verified before running (vieneu
3.8.6 source): Vieneu.infer() has NO speed/rate parameter — duration levers
are (1) sampling variation across takes (temperature 0.6/0.8/1.0; 28 takes
generated, best-duration take picked per line) and (2) separate syntheses per
phrase part (removes inter-phrase pauses: ',' = 0.30s, sentence gap = 0.50s).

HARD RULE — NO atempo over 1.15x anywhere (line or word). Every v5 placement
uses atempo 1.00x (plain slice, natural speed) at the correct energy onset.
Where a line cannot fit its native mouth window within the cap, it is placed
at natural speed and the overrun/early-end is REPORTED (not forced):
- My sh010: clone 2.20s vs window 1.75s -> voice 0.65-2.85s (overrun +0.45s, inside shot)
- Bao sh020: clone 1.85s vs window 2.25s -> voice 6.70-8.55s (ends 0.40s early)
- My sh030: clone 2.15s vs window 1.60s -> voice 12.25-14.40s (overrun +0.55s, inside shot)
- Bao sh050: clone 1.50s vs window 1.72s -> voice 22.35-23.85s (ends 0.22s early)
- All other lines fit their windows at natural speed.
Lip sync is deliberately looser than v3 — natural voice wins over frame-perfect
mouth match (user order). 2 SFX keep v2-v4 position logic (chuckle after "sep."
ends, Laugh Track 1 at the final twist); stems re-measured on the new audio.

WHAT CHANGES vs v4 (ONLY the re-dub + its caption timings):
- Audio: NEW 27s all-clone dialogue mix (8 fresh clones, 0 native Veo audio)
  + chuckle + Laugh Track 1 -> full-audio-v5.wav; loudnorm I=-15.5:TP=-1.0:LRA=11.
- Captions: word timings re-measured from the NEW clone files (faster-whisper
  BASE word timestamps, mapped by word ORDER — ASR text is ignored, it
  mishears "goi"->"co" as proven; first-word start clamped to energy onset).
  SRT v5 (8 cues, new voice spans) + captions.json rebuilt (55 words).
  Remotion Boxed re-rendered chunked -> boxed-video-only-v5.mp4 (27.10s).
- Video segments + crop reused as v3/v4 (only audio + captions change).
- Manifest + episode.yaml -> revision 5; work-log updated.

RUN WITH: python3 edit/build_ep020_master_v5.py
OUTPUT: delivery/ep020-master-1080p-v5.mp4 + delivery/ep020-subtitles-v5.srt
(v1-v4 files are NOT overwritten/deleted)
"""
import hashlib, json, pathlib, shutil, subprocess, sys, time, wave
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep020-em-co-ten-roi")
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
CLONE5 = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep020-dub-v5")
SR = 48000
TOTAL_VIDEO = 27.0
BLACK_TAIL = 0.5
TOTAL = TOTAL_VIDEO + BLACK_TAIL
BOUNDS = {"sh010": (0.0, 5.0), "sh020": (5.0, 11.0), "sh030": (11.0, 15.0),
          "sh040": (15.0, 21.0), "sh050": (21.0, 27.0)}
ORDER = ["sh010", "sh020", "sh030", "sh040", "sh050"]
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
CHUCKLE = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/cuoi-nu-ngan-cc0.mp3")
BLACK = WORK / "black-tail.mp4"
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"
CLONE_GAIN_DB = 4.0  # same as v1/v2/v3 (clones boosted to match dialogue level)

# ---- chosen takes (best speech duration per line; measured by energy, 50ms) ----
# (file, slice [a,b] in file seconds, stem = VOICE ONSET in master seconds)
# place() puts slice sample a at master time stem, so the voice onset (file time a)
# lands exactly at stem; voice span = stem to stem + (b - a). Tempo is 1.00x
# EVERYWHERE (no atempo at all). This matches the v1/v3 convention
# (e.g. v3: "Bao tail: whole file, stem 4.00s (voice 4.07-4.65s)" — the slice
# included the 0.07s lead; here the slice starts AT the onset so stem == onset).
PLACEMENTS = [
    # (label, file, a, b, stem, tempo, note)
    ("My sh010", "thaomy-sh010-t0.8.wav", 0.05, 2.25, 0.65, 1.00,
     "clone 2.20s vs mouth 1.75s: OVERRUN +0.45s (voice 0.65-2.85s, inside shot)"),
    ("Bao tail", "bao-sh010-tail-t0.8.wav", 0.05, 0.70, 4.05, 1.00,
     "clone 0.65s vs window 0.66s: FITS (voice 4.05-4.70s)"),
    ("My pre-sh020 p1", "thaomy-sh020-pre-p1-t0.8.wav", 0.10, 0.45, 5.05, 1.00,
     "separate synthesis (no 0.50s sentence pause); voice 5.05-5.40s"),
    ("My pre-sh020 p2", "thaomy-sh020-pre-p2-t0.8.wav", 0.05, 0.70, 5.55, 1.00,
     "voice 5.55-6.20s; ends 0.50s before Bao sh020 at 6.70s"),
    ("Bao sh020", "bao-sh020-t0.8.wav", 0.05, 1.90, 6.70, 1.00,
     "clone 1.85s vs window 2.25s: ENDS 0.40s EARLY (voice 6.70-8.55s, mouth wide 7.0-8.5s)"),
    ("My sh030", "thaomy-sh030-t0.6.wav", 0.10, 2.25, 12.25, 1.00,
     "clone 2.15s vs mouth 1.60s: OVERRUN +0.55s (voice 12.25-14.40s, inside shot)"),
    ("Bao sh040 c1", "bao-sh040-t1.0.wav", 0.10, 0.75, 16.00, 1.00,
     "chunk 1 of full-line take (comma pauses removed by slicing); voice 16.00-16.65s"),
    ("Bao sh040 c2", "bao-sh040-t1.0.wav", 1.15, 1.80, 17.50, 1.00,
     "voice 17.50-18.15s"),
    ("Bao sh040 c3", "bao-sh040-t1.0.wav", 2.35, 3.30, 18.85, 1.00,
     "voice 18.85-19.80s; ends 0.15s before chuckle audible 19.95s"),
    ("My pre-sh050", "thaomy-sh050-pre-t0.8.wav", 0.15, 1.10, 21.05, 1.00,
     "clone 0.95s vs window 0.98s: FITS (voice 21.05-22.00s)"),
    ("Bao sh050", "bao-sh050-t0.8.wav", 0.10, 1.60, 22.35, 1.00,
     "clone 1.50s vs window 1.72s: ENDS 0.22s EARLY (voice 22.35-23.85s; laugh 24.20s)"),
]
# SRT v5 cues: (lines, start, end) — voice spans from the placement table above.
SRT_CUES_V5 = [
    (["Từ nay chị gọi em là Bơ nhé!"], 0.65, 2.85),
    (["Em phản đối."], 4.05, 4.70),
    (["Thế Bắp? Mochi?"], 5.05, 6.20),
    (["Chị đang đặt tên hay", "lên thực đơn đấy?"], 6.70, 8.55),
    (["Thế em muốn chị gọi em là gì?"], 12.25, 14.40),
    (["Em tên Báo, nhưng ở nhà,", "chị cứ gọi em là sếp."], 16.00, 19.80),
    (["Sếp cái đầu em!"], 21.05, 22.00),
    (["Thế nhân viên cho sếp xin bữa sáng."], 22.35, 23.85),
]
# Script words per line (in order) — for Whisper word-timestamp mapping by ORDER.
LINE_WORDS = {
    "My sh010": ["Từ", "nay", "chị", "gọi", "em", "là", "Bơ", "nhé"],
    "Bao tail": ["Em", "phản", "đối."],
    "My pre-sh020": ["Thế", "Bắp?", "Mochi?"],
    "Bao sh020": ["Chị", "đang", "đặt", "tên", "hay", "lên", "thực", "đơn", "đấy?"],
    "My sh030": ["Thế", "em", "muốn", "chị", "gọi", "em", "là", "gì?"],
    "Bao sh040": ["Em", "tên", "Báo,", "nhưng", "ở", "nhà,", "chị", "cứ", "gọi", "em", "là", "sếp."],
    "My pre-sh050": ["Sếp", "cái", "đầu", "em!"],
    "Bao sh050": ["Thế", "nhân", "viên", "cho", "sếp", "xin", "bữa", "sáng."],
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
    """Read a WAV (PCM int tag 1 or IEEE float tag 3) as float32.
    Manual RIFF parse — Python's wave module REJECTS tag 3
    (wave.Error: unknown format: 3), so it cannot read the tag-3 files
    wav_write_f32 now writes. Handles 16/24/32-bit PCM and 32-bit float."""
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
    """Write float32 WAV with the CORRECT IEEE-float format tag (3).
    Python's wave module always writes tag 1 (PCM int) — ffmpeg then decodes
    32-bit float data as pcm_s32le (bit-pattern reinterpretation), which
    scrambles the audio: sign preserved, magnitude flattened to ~0.5.
    That bug distorted ALL of v1-v4's clone audio (verified 2026-12-04 on the
    v3 final: corr with sign(correct dialogue)=0.80-0.98, corr with the
    correct waveform=0.21-0.59; near-zero samples almost vanish). It is very
    likely a major part of what Richard heard as "voice long tieng bi loi"
    in v4 — alongside the atempo stretching. This writer emits a proper
    tag-3 header so ffmpeg reads the samples as float32. wav_read_f32 (manual
    RIFF parser) reads tag 3 and tag 1 alike — Python's wave module rejects
    tag 3 on read, so it is not used for reading anymore."""
    import struct
    d = np.clip(d, -1.5, 1.5).astype(np.float32)
    ch = d.shape[1] if d.ndim == 2 else 1
    data = d.tobytes()
    header = struct.pack("<4sI4s4sIHHIIHH4sI",
                         b"RIFF", 36 + len(data), b"WAVE",
                         b"fmt ", 16, 3, ch, sr, sr * ch * 4, ch * 4, 32,
                         b"data", len(data))
    pathlib.Path(p).write_bytes(header + data)

def wav_write_s16(p, d, sr):
    d = np.clip(d, -1, 1)
    inter, ch = (d.reshape(-1), d.shape[1]) if d.ndim == 2 else (d, 1)
    w = wave.open(str(p), "wb")
    w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((inter * 32767).astype(np.int16).tobytes())

def frame_mean(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    return float(a.mean()) if len(a) else -1.0

def region_stats(mono_max, t0, t1):
    seg = mono_max[int(t0 * SR):int(t1 * SR)]
    return float(seg.max()), float(np.sqrt(np.mean(seg ** 2)))

def floor_metrics_mono(x, sr):
    """Inter-word floor: 10ms RMS windows; returns (pct20-40 mean, interior 50ms min)."""
    win = sr // 100
    rs = np.array([np.sqrt(np.mean(x[i:i + win] ** 2)) for i in range(0, len(x) - win, win)])
    s = np.sort(rs); n = len(s)
    floor = float(np.mean(s[int(n * 0.2):int(n * 0.4)]))
    win50 = sr // 20
    rs50 = np.array([np.sqrt(np.mean(x[i:i + win50] ** 2)) for i in range(0, len(x) - win50, win50)])
    return floor, float(rs50[2:-2].min()) if len(rs50) > 4 else float(rs50.min())

def soft_gate(x, sr, lo=0.002, hi=0.008, smooth_ms=15):
    """Gentle safety gate: gain 0 below lo, 1 above hi (smoothstep), gain curve
    smoothed over smooth_ms. Only touches near-silence; speech is untouched."""
    win = max(1, int(sr * 0.005))
    n = (len(x) + win - 1) // win
    rms = np.array([np.sqrt(np.mean(x[i * win:(i + 1) * win] ** 2)) for i in range(n)])
    t = np.clip((rms - lo) / (hi - lo), 0.0, 1.0)
    gain_w = t * t * (3 - 2 * t)
    k = max(1, int(smooth_ms / 5))
    gain_w = np.convolve(gain_w, np.ones(k) / k, mode="same")
    gain = np.repeat(gain_w, win)[:len(x)]
    return x * gain.astype(np.float32)

def slice_plain(src_wav, a, b):
    """Slice [a,b] from a mono 48k wav at NATURAL speed (NO atempo — v5 rule)."""
    d, sr, _ = wav_read_f32(src_wav)
    assert sr == 48000
    return d[int(a * SR):int(b * SR)].astype(np.float32)

def place(mix, seg_mono, stem, gain_db=CLONE_GAIN_DB, fade_ms=5):
    """Add a mono segment into the stereo mix at stem (seconds), with gain and
    5ms fades. seg_mono is float32 mono at 48k."""
    g = 10 ** (gain_db / 20.0)
    seg = seg_mono.astype(np.float32) * g
    fn = int(SR * fade_ms / 1000)
    if len(seg) > 2 * fn:
        seg[:fn] *= np.linspace(0, 1, fn, dtype=np.float32)
        seg[-fn:] *= np.linspace(1, 0, fn, dtype=np.float32)
    s0 = int(round(stem * SR))
    s1 = min(len(mix), s0 + len(seg))
    mix[s0:s1, 0] += seg[:s1 - s0]
    mix[s0:s1, 1] += seg[:s1 - s0]
    return s0 / SR, s1 / SR

# ============ STEP 0: verify inputs ============
print("=== STEP 0: verify inputs ===")
(WORK / "dialogue-v5").mkdir(parents=True, exist_ok=True)
for label, fn, *_ in PLACEMENTS:
    p = CLONE5 / fn
    assert p.exists(), f"MISSING clone take: {p}"
    d, sr, ch = wav_read_f32(p)
    assert sr == 48000 and ch == 1, f"{fn}: expected 48k mono, got {sr}Hz ch{ch}"
print("  9 chosen clone files OK (48k mono, all in ep020-dub-v5/)")
for p, name in [(LAUGH1, "Laugh Track 1"), (CHUCKLE, "chuckle"), (BLACK, "black-tail")]:
    assert p.exists(), f"MISSING {name}: {p}"
print("  SFX + black-tail OK")
assert (PUB / "captions.json").exists() and (PUB / "cut.mp4").exists()
assert (PUB / "meta.json").exists() and (PUB / "cut.mp4").stat().st_size > 0
caps_v4 = json.loads((PUB / "captions.json").read_text())
assert len(caps_v4) == 55, f"captions.json words: {len(caps_v4)} (expected 55)"
print("  Remotion inputs OK (captions.json 55 words, cut.mp4, meta.json)")
assert pathlib.Path(BROWSER).exists()
print("  chrome-headless-shell 131 OK")
for v in ["ep020-master-1080p.mp4", "ep020-master-1080p-v2.mp4",
          "ep020-master-1080p-v3.mp4", "ep020-master-1080p-v4.mp4",
          "ep020-subtitles-v4.srt"]:
    assert (DELIVERY / v).exists(), f"v1-v4 file missing: {v}"
print("  v1-v4 delivery files intact (will NOT be overwritten)")

# ============ STEP A: gentle safety gate on the chosen clones ============
print("=== STEP A: soft_gate (lo=0.002 hi=0.008, 15ms) on 9 chosen clones ===")
gate_rows = []
for label, fn, a, b, stem, tempo, note in PLACEMENTS:
    src = CLONE5 / fn
    d, sr, _ = wav_read_f32(src)
    f0, m50 = floor_metrics_mono(d, sr)
    g = soft_gate(d, sr)
    f1, m50b = floor_metrics_mono(g, sr)
    out = WORK / "dialogue-v5" / (pathlib.Path(fn).stem + "-gated.wav")
    wav_write_f32(out, g, sr)
    gate_rows.append((label, fn, f0, f1, m50, m50b, out))
    print(f"  {label:18s} {fn:28s} floor {f0:.5f} -> {f1:.5f}  50ms-interior {m50:.5f} -> {m50b:.5f}")
# (dedup: Bao sh040 appears 3x — gated once per label, same source, same result)

# ============ STEP B: slice at NATURAL speed (atempo 1.00x) + place ============
print("=== STEP B: slice (natural speed, NO atempo) + place ===")
mix = np.zeros((int(TOTAL_VIDEO * SR), 2), dtype=np.float32)
placements_done = []
for label, fn, a, b, stem, tempo, note in PLACEMENTS:
    src = WORK / "dialogue-v5" / (pathlib.Path(fn).stem + "-gated.wav")
    seg = slice_plain(src, a, b)
    assert tempo == 1.00, f"tempo must be 1.00x for v5, got {tempo} on {label}"
    t0, t1 = place(mix, seg, stem)
    placements_done.append((label, t0, t1, tempo, note))
    print(f"  {label:18s} slice [{a:.2f}-{b:.2f}]s stem {stem:5.2f}s -> voice {t0:5.2f}-{t1:5.2f}s  tempo {tempo:.2f}x")
    print(f"      {note}")

# ============ STEP C: dialogue mix (27s) + QC ============
print("=== STEP C: dialogue mix + asserts ===")
dialogue_wav = WORK / "dialogue-27s-v5.wav"
wav_write_f32(dialogue_wav, mix, SR)
# REGRESSION CHECK (float32-tag bug that distorted v1-v4): ffmpeg must read
# the wav back identically to Python's wave reader (max abs diff < 0.001).
d_py, _, _ = wav_read_f32(dialogue_wav)
d_ff = read_f32(dialogue_wav)
assert d_py.shape == d_ff.shape
tag_diff = float(np.max(np.abs(d_py - d_ff)))
print(f"  tag check: ffmpeg vs wave read-back max diff {tag_diff:.5f}")
assert tag_diff < 0.001, f"float32 wav tag bug STILL PRESENT: diff {tag_diff}"
d = d_ff
mono_max = np.max(np.abs(d), axis=1)
# pre-codec L-R diff on dialogue mix BEFORE SFX (must be 0.00000 — one mono source)
lr_diff = float(np.max(np.abs(d[:, 0] - d[:, 1])))
print(f"  pre-codec L-R diff (dialogue mix): {lr_diff:.5f}")
assert lr_diff == 0.0, f"L-R diff must be 0.0, got {lr_diff}"
# silent zones (v5 placements: gaps between voice spans + pre/post)
SILENCE_V5 = [(0.0, 0.60), (2.90, 4.00), (4.75, 5.00), (6.25, 6.65),
              (8.60, 12.20), (14.45, 15.95), (20.75, 21.00), (26.10, 27.00)]
for t0, t1 in SILENCE_V5:
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  silence {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx == 0.0, f"silence zone {t0}-{t1} not clean: max {mx}"
# speech windows (v5 voice spans) must have real speech
SPEECH_V5 = [(0.65, 2.85), (4.05, 4.70), (5.05, 6.20), (6.70, 8.55),
             (12.25, 14.40), (16.00, 19.80), (21.05, 22.00), (22.35, 23.85)]
for t0, t1 in SPEECH_V5:
    mx, rms = region_stats(mono_max, t0, t1)
    print(f"  speech {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.3 and rms > 0.05, f"speech window {t0}-{t1} too quiet: max {mx} rms {rms}"
print(f"  dialogue mix peak: {float(np.max(np.abs(mix))):.3f}")
print("  -> saved edit/build1080p/dialogue-27s-v5.wav")

# ============ STEP D: full audio (dialogue + chuckle + Laugh Track 1) ============
print("=== STEP D: full audio (chuckle + Laugh Track 1) ===")
full = read_f32(dialogue_wav).astype(np.float32).copy()
def add_sfx(target, src, stem):
    seg = read_f32(src)  # stereo
    s0 = int(round(stem * SR))
    s1 = min(len(target), s0 + len(seg))
    target[s0:s1] += seg[:s1 - s0]
    return s0 / SR, s1 / SR

def onset_s(src, thresh=0.05, bucket_ms=10):
    a = read_f32(src, ch=1)
    win = int(SR * bucket_ms / 1000)
    rms = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    idx = int(np.argmax(rms > thresh))
    return idx * bucket_ms / 1000.0, float(np.max(np.abs(a)))

# chuckle: audible ~19.95s (ends before My "Sep cai dau em!" at 21.05s)
c_on, c_peak = onset_s(CHUCKLE)
c_stem = 19.95 - c_on
c0, c1 = add_sfx(full, CHUCKLE, c_stem)
print(f"  chuckle onset {c_on:.2f}s peak {c_peak:.3f} -> stem {c_stem:.2f}s audible {c0:.2f}-{c1:.2f}s")
# laugh: audible 24.20s (after Bao sh050 ends 23.85s + 0.35s beat)
l_on, l_peak = onset_s(LAUGH1)
l_stem = 24.20 - l_on
l0, l1 = add_sfx(full, LAUGH1, l_stem)
print(f"  Laugh Track 1 onset {l_on:.2f}s peak {l_peak:.3f} -> stem {l_stem:.2f}s audible {l0:.2f}-{l1:.2f}s")
assert c1 < 21.05, f"chuckle must end before 21.05s, ends {c1}"
assert l1 <= 27.45, f"laugh must end by 27.45s, ends {l1}"
full_wav = WORK / "full-audio-v5.wav"
wav_write_f32(full_wav, full, SR)
# same tag regression check on the full audio
f_py, _, _ = wav_read_f32(full_wav)
f_ff = read_f32(full_wav)
assert f_py.shape == f_ff.shape
tag_diff2 = float(np.max(np.abs(f_py - f_ff)))
print(f"  tag check (full audio): ffmpeg vs wave read-back max diff {tag_diff2:.5f}")
assert tag_diff2 < 0.001, f"float32 wav tag bug STILL PRESENT: diff {tag_diff2}"
print(f"  full peak: {float(np.max(np.abs(full))):.3f}")
print("  -> saved edit/build1080p/full-audio-v5.wav")

# ============ STEP E1: SRT v5 ============
print("=== STEP E1: SRT v5 ===")
def srt_ts(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{(ms // 60000) % 60:02d}:{(ms // 1000) % 60:02d},{ms % 1000:03d}"

srt_lines = []
for i, (lines, t0, t1) in enumerate(SRT_CUES_V5, 1):
    srt_lines.append(str(i))
    srt_lines.append(f"{srt_ts(t0)} --> {srt_ts(t1)}")
    srt_lines.extend(lines)
    srt_lines.append("")
srt_text = "\n".join(srt_lines)
srt_path = DELIVERY / "ep020-subtitles-v5.srt"
srt_path.write_text(srt_text, encoding="utf-8")
print(srt_text)
# SRT validation: 8 cues, <=2 lines/cue, no overlap, inside 27.5s, UTF-8 no BOM
assert srt_path.read_bytes()[:3] != b"\xef\xbb\xbf", "SRT must not have BOM"
prev_end = -1.0
for lines, t0, t1 in SRT_CUES_V5:
    assert len(lines) <= 2, f"SRT cue >2 lines: {lines}"
    assert t0 < t1 and t0 >= prev_end and t1 <= 27.5, f"SRT overlap/out-of-range: {t0}-{t1}"
    prev_end = t1
print("  SRT v5 validated (8 cues, <=2 lines, no overlap, inside 27.50s)")

# ============ STEP E2: word timings via faster-whisper BASE ============
print("=== STEP E2: word timings (faster-whisper base, mapped by ORDER) ===")
# backup the v4 Remotion inputs first (never overwrite without a backup)
backup_dir = REMO / "public-ep020-v4-backup"
if backup_dir.exists():
    n = 1
    while (REMO / f"public-ep020-v4-backup-{n}").exists():
        n += 1
    backup_dir = REMO / f"public-ep020-v4-backup-{n}"
backup_dir.mkdir(parents=True)
for f in ["captions.json", "cut.mp4", "meta.json"]:
    shutil.copy2(PUB / f, backup_dir / f)
print(f"  v4 Remotion inputs backed up to {backup_dir}")

from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8")
print("  Whisper base model loaded (local, CPU)")

def whisper_words_16k(wav_path):
    """Word timestamps (file time) from a clone wav, decoded to 16k mono.
    The array is passed directly (avoids the PyAV metadata_errors bug)."""
    a = read_f32(wav_path, sr=16000, ch=1)
    segments, _ = model.transcribe(a.astype(np.float32), language="vi",
                                   word_timestamps=True)
    words = []
    for seg in segments:
        for w in (seg.words or []):
            words.append((float(w.start), float(w.end)))
    return words

def map_words(script_words, wtimes, voice_start, voice_end, spans):
    """Map Whisper word times (file time) to master times.
    spans: list of (file_a, file_b, stem) chunks the words may fall in.
    If Whisper word count != script word count, fall back to even split
    across [voice_start, voice_end]. First word start = voice onset,
    last word end = voice end (same convention as v1/v4 captions)."""
    n = len(script_words)
    if len(wtimes) == n and n > 0:
        out = []
        for (ws, we) in wtimes:
            mid = (ws + we) / 2
            stem = None
            for fa, fb, st in spans:
                if fa - 0.05 <= mid <= fb + 0.05:
                    stem = st - fa
                    break
            if stem is None:
                stem = spans[0][2] - spans[0][0]
            out.append((ws + stem, we + stem))
        # clamp to the voice span + enforce monotonicity
        out[0] = (voice_start, out[0][1])
        out[-1] = (out[-1][0], voice_end)
        fixed = []
        prev_end = voice_start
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

# per-line Whisper runs (one per chosen file; sh040 once for all 3 chunks)
# spans: (file_a, file_b, stem) — stem is the VOICE ONSET in master seconds
# (same convention as PLACEMENTS: master = file_time - file_a + stem).
LINE_FILES = {
    "My sh010": ("thaomy-sh010-t0.8.wav", [(0.05, 2.25, 0.65)]),
    "Bao tail": ("bao-sh010-tail-t0.8.wav", [(0.05, 0.70, 4.05)]),
    "My pre-sh020 p1": ("thaomy-sh020-pre-p1-t0.8.wav", [(0.10, 0.45, 5.05)]),
    "My pre-sh020 p2": ("thaomy-sh020-pre-p2-t0.8.wav", [(0.05, 0.70, 5.55)]),
    "Bao sh020": ("bao-sh020-t0.8.wav", [(0.05, 1.90, 6.70)]),
    "My sh030": ("thaomy-sh030-t0.6.wav", [(0.10, 2.25, 12.25)]),
    "Bao sh040": ("bao-sh040-t1.0.wav", [(0.10, 0.75, 16.00), (1.15, 1.80, 17.50), (2.35, 3.30, 18.85)]),
    "My pre-sh050": ("thaomy-sh050-pre-t0.8.wav", [(0.15, 1.10, 21.05)]),
    "Bao sh050": ("bao-sh050-t0.8.wav", [(0.10, 1.60, 22.35)]),
}
VOICE_SPANS = {
    "My sh010": (0.65, 2.85), "Bao tail": (4.05, 4.70),
    "My pre-sh020": (5.05, 6.20), "Bao sh020": (6.70, 8.55),
    "My sh030": (12.25, 14.40), "Bao sh040": (16.00, 19.80),
    "My pre-sh050": (21.05, 22.00), "Bao sh050": (22.35, 23.85),
}
word_timing_rows = []  # (text, startMs, endMs, method)
for key, words in LINE_WORDS.items():
    if key == "My pre-sh020":
        # two separate files: p1 -> ["The","Bap?"], p2 -> ["Mochi?"]
        w1 = whisper_words_16k(CLONE5 / "thaomy-sh020-pre-p1-t0.8.wav")
        w2 = whisper_words_16k(CLONE5 / "thaomy-sh020-pre-p2-t0.8.wav")
        t1, m1 = map_words(words[:2], w1, 5.05, 5.40, [(0.10, 0.45, 5.05)])
        t2, m2 = map_words(words[2:], w2, 5.55, 6.20, [(0.05, 0.70, 5.55)])
        print(f"  My pre-sh020: p1 Whisper {len(w1)} words ({m1}), p2 Whisper {len(w2)} words ({m2})")
        for w, (s, e) in zip(words[:2], t1):
            word_timing_rows.append((w, int(round(s * 1000)), int(round(e * 1000)), m1))
        for w, (s, e) in zip(words[2:], t2):
            word_timing_rows.append((w, int(round(s * 1000)), int(round(e * 1000)), m2))
        continue
    fn, spans = LINE_FILES[key]
    wt = whisper_words_16k(CLONE5 / fn)
    vs, ve = VOICE_SPANS[key]
    times, method = map_words(words, wt, vs, ve, spans)
    print(f"  {key:14s}: Whisper {len(wt)} words (expected {len(words)}) -> {method}; "
          f"first {times[0][0]:.2f}s last {times[-1][1]:.2f}s")
    for w, (s, e) in zip(words, times):
        word_timing_rows.append((w, int(round(s * 1000)), int(round(e * 1000)), method))

assert len(word_timing_rows) == 55, f"word rows: {len(word_timing_rows)} (expected 55)"
# texts must match the v4 captions.json texts in the same order
for row, old in zip(word_timing_rows, caps_v4):
    assert row[0] == old["text"], f"word order mismatch: {row[0]} vs {old['text']}"
# preserve every existing field (timestampMs/confidence) — only retime
new_caps = []
for row, old in zip(word_timing_rows, caps_v4):
    e = dict(old)
    e["startMs"] = row[1]
    e["endMs"] = row[2]
    e["timestampMs"] = row[1]
    new_caps.append(e)
(PUB / "captions.json").write_text(json.dumps(new_caps, ensure_ascii=False, indent=2))
print("  -> public/captions.json rebuilt (55 words, v5 timings; fields preserved)")

# ============ STEP E3: Remotion Boxed render (chunked, like v4) ============
print("=== STEP E3: Remotion Boxed render (chunked 287f, concurrency=1, crf 18) ===")
boxed_v5 = WORK / "boxed-video-only-v5.mp4"
if boxed_v5.exists():
    _bp = probe(boxed_v5)
    if abs(float(_bp["format"]["duration"]) - 27.10) < 0.05:
        print("  boxed-video-only-v5.mp4 already exists (27.10s, rendered from the "
              "v5 captions.json) — skipping re-render")
        chunks = []
    else:
        chunks = [(0, 286), (287, 573), (574, 812)]
else:
    chunks = [(0, 286), (287, 573), (574, 812)]
chunk_paths = []
for i, (f0, f1) in enumerate(chunks):
    out = REMO / "out" / f"ep020-boxed-1080p-v5-chunk{i}.mp4"
    chunk_paths.append(out)
    run(["npx", "remotion", "render", "Boxed", str(out),
         "--props", json.dumps({"accent": "#F59E0B"}),
         "--browser-executable", BROWSER,
         "--concurrency=1", "--crf=18", "--frames", f"{f0}-{f1}", "--muted"],
        cwd=str(REMO))
    p = probe(out)
    print(f"  chunk {i} frames {f0}-{f1}: {p['format']['duration']}s "
          f"{p['streams'][0]['width']}x{p['streams'][0]['height']}")
if chunks:
    concat_list = WORK / "boxed-concat-v5.txt"
    concat_list.write_text("".join(f"file '{c}'\n" for c in chunk_paths))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(concat_list), "-c", "copy", str(boxed_v5)])
bp = probe(boxed_v5)
bdur = float(bp["format"]["duration"])
print(f"  boxed-video-only-v5.mp4: {bdur:.2f}s "
      f"{bp['streams'][0]['width']}x{bp['streams'][0]['height']} "
      f"{bp['streams'][0]['r_frame_rate']}fps")
assert abs(bdur - 27.10) < 0.05, f"boxed video duration {bdur} (expected 27.10s)"

# ============ STEP E4: mux + black tail + full audio, loudnorm ============
# NOTE (v3 pattern): -t TOTAL (27.5s) on BOTH commands — the concat is
# 27.10+0.50=27.60s video; -t trims the last 0.10s of black tail so the final
# is exactly 27.50s like v1-v4. (Without -t the v5 draft came out 27.60s.)
print("=== STEP E4: mux + loudnorm -> delivery v5 ===")
pre = WORK / "ep020-v5-pre-loudnorm.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(boxed_v5), "-i", str(BLACK),
     "-i", str(full_wav),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(pre)])
final_v5 = DELIVERY / "ep020-master-1080p-v5.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", str(pre),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), str(final_v5)])
fp = probe(final_v5)
print(f"  v5: {fp['format']['duration']}s "
      f"{fp['streams'][0]['width']}x{fp['streams'][0]['height']} "
      f"{fp['streams'][0]['r_frame_rate']}fps, audio "
      f"{fp['streams'][1]['codec_name']} {fp['streams'][1]['sample_rate']}Hz")
print(f"  sha256: {sha(final_v5)}")
print(f"  size: {final_v5.stat().st_size / 1e6:.1f} MB")

# ============ STEP F: QC ============
print("=== STEP F: QC ===")
qc = {}
# F1: ffprobe
fp = probe(final_v5)
vs = fp["streams"][0]; a_s = fp["streams"][1]
dur = float(fp["format"]["duration"])
qc["ffprobe"] = (dur, vs["width"], vs["height"], vs["r_frame_rate"],
                 a_s["codec_name"], a_s["sample_rate"])
print(f"  ffprobe: {dur:.2f}s {vs['width']}x{vs['height']} {vs['r_frame_rate']}fps "
      f"audio {a_s['codec_name']} {a_s['sample_rate']}Hz")
assert abs(dur - 27.50) < 0.05 and vs["width"] == 1080 and vs["height"] == 1920
assert vs["r_frame_rate"] == "30/1" and a_s["codec_name"] == "aac" and a_s["sample_rate"] == "48000"
# F2: loudness (measure the final)
r = run(["ffmpeg", "-v", "info", "-i", str(final_v5), "-af",
         "loudnorm=print_format=json", "-f", "null", "-"], check=False)
import re as _re
m = _re.search(r"\{[^}]*\"input_i\"[^}]*\}", r.stderr)
loud = json.loads(m.group(0)) if m else {}
print(f"  loudness: I={loud.get('input_i')} LUFS TP={loud.get('input_tp')} dBTP "
      f"LRA={loud.get('input_lra')} (target I=-15.5, TP<=-1.0)")
qc["loudness"] = loud
# F3: energy on the FINAL (post-loudnorm) — silent / speech / SFX zones
fa = read_f32(final_v5)  # stereo 48k
fa_max = np.max(np.abs(fa), axis=1)
print("  -- final silent zones (expect 0.0000) --")
for t0, t1 in SILENCE_V5:
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"  silence {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx < 0.005, f"final silence zone {t0}-{t1} not clean: max {mx}"
print("  -- final speech windows --")
for t0, t1 in SPEECH_V5:
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"  speech {t0:5.2f}-{t1:5.2f}s: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.2 and rms > 0.03
# F3b: end-to-end audio-path check — the final's speech windows must correlate
# strongly with the CORRECT dialogue mix (not just with its sign). This is the
# regression test for the float32-tag bug that scrambled v1-v4: on the v3
# final, corr(final, correct)=0.21-0.59 while corr(final, sign(correct))=0.80-0.98.
print("  -- final vs correct dialogue mix correlation (expect >0.90) --")
corr_rows = []
mix_mono = np.max(np.abs(mix), axis=1)
for t0, t1 in SPEECH_V5:
    x = fa_max[int(t0 * SR):int(t1 * SR)].astype(np.float64)
    y = mix_mono[int(t0 * SR):int(t1 * SR)].astype(np.float64)
    c = float(np.corrcoef(x, y)[0, 1])
    cs = float(np.corrcoef(x, np.sign(y))[0, 1])
    corr_rows.append((t0, t1, c, cs))
    print(f"  speech {t0:5.2f}-{t1:5.2f}s: corr(final, mix)={c:.3f}  corr(final, sign(mix))={cs:.3f}")
    assert c > 0.90, f"audio path scrambled in {t0}-{t1}s: corr {c:.3f}"
print("  -- final SFX zones --")
for name, t0, t1 in [("chuckle", 19.95, 20.73), ("Laugh Track 1", 24.20, 26.04)]:
    mx, rms = region_stats(fa_max, t0, t1)
    print(f"  {name}: max {mx:.4f} rms {rms:.4f}")
    assert mx > 0.1, f"{name} missing on final"
# F4: voice ends on the FINAL (50ms envelope, thr 0.02) vs SRT cue ends
print("  -- voice ends on final vs SRT v5 cue ends (50ms envelope, thr 0.02) --")
win = SR // 20
def env_end(t0, t1):
    a = fa_max[int(t0 * SR):int(min(t1, 27.5) * SR)]
    rs = np.array([np.sqrt(np.mean(a[i:i + win] ** 2)) for i in range(0, len(a) - win, win)])
    above = np.where(rs > 0.02)[0]
    if len(above) == 0:
        return None
    return t0 + (above[-1] + 1) * 0.05
voice_ends = []
for i, (lines, t0, t1) in enumerate(SRT_CUES_V5, 1):
    # search only to t1+0.05s: the +0.5s window used before bled into the NEXT
    # sound (cue 3 starts 0.35s after cue 2 ends; the chuckle starts 0.04s
    # after cue 6 ends), so the "measured end" was the next line's onset.
    e = env_end(t0, t1 + 0.05)
    voice_ends.append(e)
    print(f"  cue {i}: SRT end {t1:.2f}s, measured voice end {e if e is None else round(e, 2)}s")
    assert e is not None and abs(e - t1) <= 0.15, f"cue {i} voice end mismatch: {e} vs {t1}"
# F5: F0 per line (autocorrelation median on the gated clone voice spans)
print("  -- F0 per line (autocorrelation, 50-400Hz, gated clone files) --")
def f0_median(x, sr, fmin=50, fmax=400):
    frame, hop = int(sr * 0.05), int(sr * 0.025)
    f0s = []
    for i in range(0, len(x) - frame, hop):
        seg = x[i:i + frame].astype(np.float64)
        seg = seg - seg.mean()
        if np.sqrt(np.mean(seg ** 2)) < 0.02:
            continue
        corr = np.correlate(seg, seg, mode="full")[frame - 1:]
        corr = corr / (corr[0] + 1e-12)
        lo, hi = int(sr / fmax), int(sr / fmin)
        c = corr[lo:hi]
        if len(c) == 0 or c.max() < 0.3:
            continue
        f0s.append(sr / (int(np.argmax(c)) + lo))
    return float(np.median(f0s)) if f0s else -1.0

f0_rows = []
for label, fn, a, b, stem, tempo, note in PLACEMENTS:
    if label.startswith("My pre-sh020"):
        continue  # parts measured together below
    src = WORK / "dialogue-v5" / (pathlib.Path(fn).stem + "-gated.wav")
    d, sr, _ = wav_read_f32(src)
    f0 = f0_median(d[int(a * SR):int(b * SR)], sr)
    f0_rows.append((label, f0))
    print(f"  {label:18s} F0 median {f0:.1f} Hz")
# pre-sh020 parts combined (one line, two files)
d1, _, _ = wav_read_f32(WORK / "dialogue-v5" / "thaomy-sh020-pre-p1-t0.8-gated.wav")
d2, _, _ = wav_read_f32(WORK / "dialogue-v5" / "thaomy-sh020-pre-p2-t0.8-gated.wav")
f0_pre = f0_median(np.concatenate([d1[int(0.10 * SR):int(0.45 * SR)],
                                  d2[int(0.05 * SR):int(0.70 * SR)]]), SR)
f0_rows.append(("My pre-sh020 (2 parts)", f0_pre))
print(f"  {'My pre-sh020 (2 parts)':18s} F0 median {f0_pre:.1f} Hz")
# F6: frame means — mid-shot + around cuts + voice-mid + overrun check
print("  -- frame means (mid-shot / cuts / voice-mid / overrun) --")
grab_times = {"mid sh010": 2.5, "mid sh020": 8.0, "mid sh030": 13.0,
              "mid sh040": 18.0, "mid sh050": 24.0,
              "cut 4.9": 4.9, "cut 5.1": 5.1, "cut 10.9": 10.9, "cut 11.1": 11.1,
              "cut 14.9": 14.9, "cut 15.1": 15.1, "cut 20.9": 20.9, "cut 21.1": 21.1,
              "voice sh010": 1.7, "voice sh020": 7.6, "voice sh030": 13.3,
              "voice sh040": 17.8, "voice sh050": 23.1,
              "overrun sh010": 2.6, "overrun sh030": 14.2}
frame_means = {}
for name, t in grab_times.items():
    m = frame_mean(final_v5, t)
    frame_means[name] = m
    print(f"  {name:14s} t={t:5.2f}s mean {m:.1f}")
    assert m > 5.0, f"frame {name} at {t}s looks black (mean {m})"
# F7: contact sheet (20 frames, 216x384 each, 5x4 grid)
print("  -- contact sheet --")
sheet = Image.new("RGB", (216 * 5, 384 * 4), (0, 0, 0))
for i, (name, t) in enumerate(grab_times.items()):
    tmp = WORK / f"qc-frame-{i:02d}.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v5),
         "-frames:v", "1", str(tmp)])
    im = Image.open(tmp).resize((216, 384))
    sheet.paste(im, ((i % 5) * 216, (i // 5) * 384))
    tmp.unlink()
sheet_path = WORK / "qc-contact-sheet-v5.png"
sheet.save(sheet_path)
print(f"  -> {sheet_path} (grid order: {list(grab_times.keys())})")
# F8: bottom-edge check (last row mean of each shot's mid-frame)
print("  -- bottom-edge check (last row mean, mid-shot frames) --")
for name, t in [("sh010", 2.5), ("sh020", 8.0), ("sh030", 13.0), ("sh040", 18.0), ("sh050", 24.0)]:
    tmp = WORK / "qc-edge-tmp.png"
    run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v5),
         "-frames:v", "1", str(tmp)])
    arr = np.asarray(Image.open(tmp).convert("L"))
    print(f"  {name}: last-row mean {float(arr[-1].mean()):.1f}, frame mean {float(arr.mean()):.1f}")
    tmp.unlink()
# F9: accent highlight present on the last word at each cue's voice end - 0.05s
print("  -- accent highlight (#F59E0B) at each cue tail (voice end - 0.05s) --")
def accent_px(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final_v5),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8).reshape(-1, 1080, 3).astype(int)
    m = (np.abs(a[:, :, 0] - 245) < 40) & (np.abs(a[:, :, 1] - 158) < 40) & (np.abs(a[:, :, 2] - 11) < 40)
    return int(m.sum())
accent_rows = []
for i, (lines, t0, t1) in enumerate(SRT_CUES_V5, 1):
    n = accent_px(t1 - 0.05)
    accent_rows.append((i, t1 - 0.05, n))
    print(f"  cue {i} tail t={t1 - 0.05:.2f}s: accent px {n}")
    assert n > 1000, f"cue {i}: no accent highlight at tail (px {n})"
print("  QC F1-F9 PASSED")

# ============ STEP G: report + manifest/episode revision 5 + work-log ============
print("=== STEP G: report + manifest/episode revision 5 ===")
v5_sha = sha(final_v5)
v5_size_mb = final_v5.stat().st_size / 1e6
loud_i = loud.get("input_i", "?")
loud_tp = loud.get("input_tp", "?")

# --- manifest + episode.yaml: revision 4 -> 5, with yaml.safe_load verify ---
import yaml
def yaml_edit(path, pairs):
    t = pathlib.Path(path).read_text()
    for old, new in pairs:
        assert old in t, f"anchor not found in {path}: {old[:80]}..."
        t = t.replace(old, new, 1)
    pathlib.Path(path).write_text(t)
    yaml.safe_load(pathlib.Path(path).read_text())  # parse must survive
    print(f"  updated {path} (yaml.safe_load OK)")

v5_build_entry = (
    f"v5 (2026-12-04, theo Richard 17:12 \"Voice long tieng bi loi roi, lam lai di\" — "
    f"script edit/build_ep020_master_v5.py, log edit/build1080p/build-run-v5.log, "
    f"report edit/build1080p/build-report-v5.md): LONG LAI 8 cau clone MOI tu Colab session "
    f"ep020-dub-v5 (VieNeu v3 Turbo, 28 take, BaoClone tu bao-voice-sh050-netflix.wav, "
    f"ThaoMyVeo tu ref-clip2.wav; file clone v1/v3 KHONG dung trong mix); QUY TAC CUNG: CAM "
    f"atempo >1.15x — moi cau dat o toc do tu nhien 1.00x tai onset dung (slice thang, khong keo "
    f"tu nao): My sh010 0.65-2.85s (tran +0.45s), Bao tail 4.05-4.70s, My pre-sh020 2 part "
    f"5.05-6.20s, Bao sh020 6.70-8.55s (dut som 0.40s), My sh030 12.25-14.40s (tran +0.55s), "
    f"Bao sh040 3 chunk 16.00-19.80s, My pre-sh050 21.05-22.00s, Bao sh050 22.35-23.85s "
    f"(dut som 0.22s); SUA LOI float32 WAV tag (v1-v4 viet tag 1, ffmpeg doc sai thanh "
    f"s32 — giong meo o muc sample, da kiem chung tren final v3); v5 viet tag 3 IEEE float "
    f"+ assert ffmpeg-vs-wave read-back va corr(final, mix) >0.90; gate nhe 0.002-0.008 moi file -> edit/build1080p/dialogue-v5/*-gated.wav; "
    f"+ chuckle (stem 19.84s, nghe ~19.95s) + Laugh Track 1 (stem 23.94s, nghe 24.20s) -> "
    f"edit/build1080p/full-audio-v5.wav (float32, pre-codec L-R diff 0.00000); SRT moi "
    f"delivery/ep020-subtitles-v5.srt (8 cue, timings moi); word timings Remotion do lai tu "
    f"file clone moi bang faster-whisper base (map theo THU TU tu, khong tin text ASR) -> "
    f"captions.json 55 tu; render lai Boxed chunked 0-286/287-573/574-812, --concurrency=1 "
    f"--muted --crf=18, accent #F59E0B, chrome-headless-shell 131 -> "
    f"edit/build1080p/boxed-video-only-v5.mp4 (27.10s); mux + black-tail 0.5s + full-audio-v5, "
    f"loudnorm I=-15.5:TP=-1.0:LRA=11 -> delivery/ep020-master-1080p-v5.mp4 (sha {v5_sha}, "
    f"27.50s, loudness {loud_i} LUFS). v1-v4 KHONG bi ghi de/xoa.'"
)
v5_policy = (
    " v5 (04/12, theo Richard 17:12 \"Voice long tieng bi loi roi, lam lai di\"): long lai 8 cau "
    "clone moi tu Colab session ep020-dub-v5 (VieNeu v3 Turbo, preset BaoClone/ThaoMyVeo nhu "
    "v1/v3; file clone v1/v3 KHONG dung trong mix); QUY TAC CUNG: CAM atempo >1.15x o moi noi "
    "— moi cau dat o toc do tu nhien (1.00x) tai onset dung, chap nhan khop mieng long (My sh010 "
    "tran +0.45s, My sh030 tran +0.55s, Bao sh020 dut som 0.40s, Bao sh050 dut som 0.22s); "
    "VieNeu KHONG co speed/rate parameter (da kiem chung tu source vieneu 3.8.6) — thoi luong "
    "chi dieu chinh bang nhieu take o temperature khac nhau + tach tong hop theo cum tu; "
    "2 SFX giu nguyen vi tri v2.'"
)
v5_note = (
    " v5 (04/12, theo Richard 17:12): long lai toan bo o toc do tu nhien, khong atempo >1.15x; "
    "SRT + word timings Remotion do lai tu audio moi (8 cue moi, 55 tu); render lai Boxed -> "
    "boxed-video-only-v5.mp4; audio mix moi hoan toan (full-audio-v5.wav).'"
)
yaml_edit(EP / "edit" / "manifest.yaml", [
    ("revision: 4", "revision: 5"),
    ("v1/v2/v3 KHONG bi ghi de/xoa.'",
     "v1/v2/v3 KHONG bi ghi de/xoa.'\n- '" + v5_build_entry),
    ("2 SFX giữ nguyên vị trí v2.'", v5_policy),
    ("audio dung lai nguyen ven v3 (bit-identical).'", "audio dung lai nguyen ven v3 (bit-identical)." + v5_note),
    ("report_file: edit/build1080p/build-report-v4.md",
     "report_file: edit/build1080p/build-report-v5.md"),
])
yaml_edit(EP / "episode.yaml", [("revision: 4", "revision: 5")])

# --- validator: both stages must exit 0 ---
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

# --- build report v5 ---
report = f"""# ep020 master v5 — build report (2026-12-04)

## Ly do lam lai
Richard 17:12 (nghe v4): "Voice lồng tiếng bị lỗi rồi, làm lại đi".
Chẩn đoán đã xác định: v3/v4 kéo giãn từng từ bằng atempo để nhét đúng khẩu hình
native — "em" sh030 2.17x, pre-sh050 1.43x, Báo sh050 1.30x, sh040 1.15–1.25x.
Kéo ≥1.3x tai nghe ra ngay (tua nhanh / méo / robot). Nghi phạm thứ 2 (chưa xác
nhận): clone Báo vốn yếu vì mẫu chỉ 2.8s thoại thật.

NGUYÊN NHÂN GỐC #2 — TÌM RA KHI LÀM v5 (2026-12-04): script v1–v4 ghi WAV trung
gian bằng module wave của Python (dữ liệu float32, header tag 1 = PCM int).
ffmpeg đọc các file đó thành pcm_s32le — diễn giải lại bit pattern, giữ dấu
sóng nhưng ép biên độ về ~0.5. Kiểm chứng trên final v3 (cửa thoại My sh010 /
Báo sh020 / Báo sh040): corr(final, dialogue đúng)=0.21/0.36/0.59,
corr(final, sign(dialogue đúng))=0.80/0.94/0.98; mẫu |x|<0.05 chỉ còn 3.7%
(trong khi dialogue đúng là 44%). Giọng v3/v4 đã MÉO NGAY Ở MỨC SAMPLE — đây
rất có thể là phần lớn thứ Richard nghe là "lỗi" ở v4, không chỉ atempo. v5
sửa bằng cách ghi WAV float32 đúng chuẩn IEEE (tag 3) + assert read-back và
correlation (xem mục Mix + SFX và QC dưới).

## Cach lam moi (v5)
- Gen lại 8 câu clone MỚI trên Colab T4 session `ep020-dub-v5` (VieNeu v3 Turbo,
  28 take, preset BaoClone từ `02_characters/ghost/source/bao-voice-sh050-netflix.wav`
  + ThaoMyVeo từ `ref-clip2.wav`; session đã stop, slot đã trả). File clone v1/v3
  KHÔNG dùng trong mix. Script gen: `~/workspace/colab-t4-test/ep020_dub_v5.py`,
  takes ở `~/workspace/colab-t4-test/ep020-dub-v5/`.
- ĐÃ KIỂM CHỨNG từ source vieneu 3.8.6: `Vieneu.infer()` KHÔNG có speed/rate
  parameter — lever thời lượng duy nhất là (1) nhiều take ở temperature khác nhau
  (0.6/0.8/1.0) và (2) tách tổng hợp theo cụm từ (bỏ pause giữa cụm).
- **QUY TẮC CỨNG: cấm atempo >1.15x ở mọi nơi.** Mọi câu đặt ở tốc độ tự nhiên
  (slice thẳng, không kéo từ nào) tại onset đúng; chấp nhận khớp miệng lỏng hơn.
- ROOT CAUSE #2 (phát hiện khi làm v5, 2026-12-04): script v1–v4 ghi WAV trung
  gian bằng module wave của Python — dữ liệu float32 nhưng header ghi format
  tag 1 (PCM int). ffmpeg đọc các file đó thành pcm_s32le (diễn giải lại bit
  pattern): giữ nguyên DẤU của sóng nhưng ép biên độ về ~0.5. Đã kiểm chứng
  trên final v3: corr(final, dialogue đúng)=0.21–0.59, corr(final,
  sign(dialogue đúng))=0.80–0.98; mẫu gần 0 gần như biến mất. Nghĩa là giọng
  v3/v4 đã MÉO NGAY Ở MỨC SAMPLE, không chỉ bị kéo atempo. Đây rất có thể là
  phần lớn thứ Richard nghe là "lỗi" ở v4. v5 ghi WAV float32 đúng chuẩn
  IEEE (tag 3) và assert ffmpeg-vs-wave read-back + corr(final, mix) >0.90.

## Tempo thuc te tung cau (tat ca 1.00x — khong atempo)
| Câu | File clone | Voice span | Cửa thoại đích | Kết quả |
|---|---|---|---|---|
| My sh010 "Từ nay chị gọi em là Bơ nhé!" | thaomy-sh010-t0.8 | 0.65–2.85s | 0.65–2.40s | **tràn +0.45s** (trong shot) |
| Báo tail "Em phản đối." | bao-sh010-tail-t0.8 | 4.05–4.70s | 4.05–4.71s | vừa |
| My pre-sh020 "Thế Bắp? Mochi?" | p1+p2 t0.8 (2 part) | 5.05–6.20s | 5.05–6.40s | vừa |
| Báo sh020 "Chị đang đặt tên hay lên thực đơn đấy?" | bao-sh020-t0.8 | 6.70–8.55s | 6.70–8.95s | **dứt sớm 0.40s** |
| My sh030 "Thế em muốn chị gọi em là gì?" | thaomy-sh030-t0.6 | 12.25–14.40s | 12.25–13.85s | **tràn +0.55s** (trong shot) |
| Báo sh040 "Em tên Báo, nhưng ở nhà, chị cứ gọi em là sếp." | bao-sh040-t1.0 (3 chunk) | 16.00–19.80s | 16.00–19.94s | vừa |
| My pre-sh050 "Sếp cái đầu em!" | thaomy-sh050-pre-t0.8 | 21.05–22.00s | 21.05–22.03s | vừa |
| Báo sh050 "Thế nhân viên cho sếp xin bữa sáng." | bao-sh050-t0.8 | 22.35–23.85s | 22.35–24.07s | **dứt sớm 0.22s** |

## F0 tung cau (autocorrelation median, 50–400 Hz, tren file clone da gate)
"""
for label, f0 in f0_rows:
    report += f"- {label}: {f0:.1f} Hz\n"
report += f"""
## Gate (soft_gate lo=0.002 hi=0.008, 15ms) — floor truoc/sau
"""
for label, fn, f0, f1, m50, m50b, out in gate_rows:
    report += f"- {label}: floor {f0:.5f} -> {f1:.5f}; 50ms-interior {m50:.5f} -> {m50b:.5f}\n"
report += f"""
## Mix + SFX
- Dialogue mix: `edit/build1080p/dialogue-27s-v5.wav` (float32, IEEE tag 3);
  pre-codec L–R diff = {lr_diff:.5f} (1 nguồn mono — không lọt native).
- Tag check (bug v1–v4): ffmpeg vs wave read-back max diff — dialogue {tag_diff:.5f},
  full audio {tag_diff2:.5f} (assert <0.001 — PASS, âm thanh không còn bị xáo bit).
- Corr(final, dialogue mix đúng) từng cửa thoại (assert >0.90 — chống xáo bit):
"""
for t0, t1, c, cs in corr_rows:
    report += f"  - {t0:.2f}–{t1:.2f}s: corr={c:.3f} (corr vs sign={cs:.3f}; v3: corr 0.21–0.59, vs sign 0.80–0.98)\n"
report += f"""
- Vùng im trên mix v5: 0.0–0.6, 2.9–4.0, 4.75–5.0, 6.25–6.65, 8.6–12.2, 14.45–15.95,
  20.75–21.0, 26.1–27.0s — tất cả 0.0000 (assert trong script).
- Chuckle `cuoi-nu-ngan-cc0.mp3` (marilenatip 348289, CC0): stem {c_stem:.2f}s,
  nghe {c0:.2f}–{c1:.2f}s — dứt trước câu My pre-sh050 lúc 21.05s.
- Laugh Track 1 `laugh-track-1-ccby.mp3` (LittleRainySeasons, CC BY): stem {l_stem:.2f}s,
  nghe {l0:.2f}–{l1:.2f}s.
- Full audio: `edit/build1080p/full-audio-v5.wav` (float32, peak {float(np.max(np.abs(full))):.3f}).

## SRT v5 — `delivery/ep020-subtitles-v5.srt` (8 cue, timings moi)
"""
for i, (lines, t0, t1) in enumerate(SRT_CUES_V5, 1):
    report += f"{i}. {t0:.2f}–{t1:.2f}s — {' / '.join(lines)}\n"
report += f"""
## Word timings Remotion (55 tu, faster-whisper BASE, map theo THU TU tu)
Text ASR bị bỏ qua hoàn toàn (nó nghe "gọi" thành "có" — artifact đã chứng minh).
Từ đầu mỗi câu = energy onset, từ cuối = voice end. Phương pháp từng câu:
"""
for t, s, e, m in word_timing_rows:
    pass
from collections import Counter
methods = Counter(m for _, _, _, m in word_timing_rows)
report += f"- whisper: {methods.get('whisper', 0)} từ; even-split (fallback): {methods.get('even-split', 0)} từ.\n"
report += f"- Input v4 đã backup: `{backup_dir}` (captions.json, cut.mp4, meta.json).\n"
report += f"- Render lại Boxed chunked 0–286/287–573/574–812, --concurrency=1 --muted --crf=18, accent #F59E0B, chrome-headless-shell 131 -> `edit/build1080p/boxed-video-only-v5.mp4` (27.10s).\n"

report += f"""
## File giao
- `delivery/ep020-master-1080p-v5.mp4` — sha256 `{v5_sha}`, {v5_size_mb:.1f} MB
- `delivery/ep020-subtitles-v5.srt` — 8 cue (xem trên)
- v1–v4 KHÔNG bị ghi đè/xóa.

## QC (script assert tat ca — chi tiet trong log)
- ffprobe: {dur:.2f}s, 1080×1920, 30fps, AAC 48kHz.
- Loudness: I={loud_i} LUFS, TP={loud_tp} dBTP (target I=-15.5, TP<=-1.0).
- Vùng im trên FINAL: tất cả <0.005 (assert). 8 cửa thoại đều có tiếng (max>0.2).
- 2 SFX trên FINAL: chuckle 19.95–20.73s, Laugh Track 1 24.20–26.04s — đúng vị trí/mức.
- Voice ends đo lại trên FINAL (envelope 50ms, thr 0.02) khớp cue SRT v5 trong ±0.15s:
"""
for i, (lines, t0, t1) in enumerate(SRT_CUES_V5, 1):
    e = voice_ends[i - 1]
    report += f"  - cue {i}: SRT {t1:.2f}s, đo {e:.2f}s\n"
report += f"""
- Frame means (giữa shot / quanh cắt / giữa câu / điểm tràn): tất cả >5.0 (không đen).
"""
for name, m in frame_means.items():
    report += f"  - {name}: {m:.1f}\n"
report += f"""
- Accent highlight #F59E0B tại đuôi mỗi cue (voice end −0.05s) — số pixel:
"""
for i, t, n in accent_rows:
    report += f"  - cue {i} (t={t:.2f}s): {n} px\n"
report += f"""
- Contact sheet: `edit/build1080p/qc-contact-sheet-v5.png` (20 frame: giữa shot,
  quanh cắt, giữa câu, 2 điểm tràn sh010 2.6s / sh030 14.2s).
- Validator: default exit {r1.returncode}, --stage generation exit {r2.returncode}.
- Manifest + episode.yaml: revision 5 (đã verify yaml.safe_load sau khi sửa).

## Chua kiem chung / can tai Richard quyet
- Giọng mới + độ khớp miệng lỏng: CHỈ tai Richard quyết. Shot lệch miệng nhiều nhất
  là **sh030** (giọng chạy tới 14.40s trong khi khẩu hình native khép ở ~13.85s —
  frame 14.2s cho thấy miệng gần như khép trong khi giọng vẫn nói), tiếp theo là
  **sh010** (tương tự, +0.45s). Đây là đánh đổi đã biết của quy tắc cấm atempo.
- Clone Báo vẫn dùng mẫu 2.8s (nghi phạm thứ 2 chưa xác nhận — không có mẫu dài hơn).
- Whisper word timings: ranh giới từ là ước lượng (ASR), highlight caption có thể
  lệch ±1 từ ở vài chỗ; đã map theo thứ tự từ nên không sai từ.
"""
report_path = WORK / "build-report-v5.md"
report_path.write_text(report, encoding="utf-8")
print(f"  -> {report_path}")

# --- work-log ---
log_path = EP / "work-log.md"
log_entry = f"""
## v5 (2026-12-04, theo Richard 17:12 "Voice lồng tiếng bị lỗi rồi, làm lại đi")
- Lồng lại 8 câu clone MỚI từ Colab session ep020-dub-v5 (VieNeu v3 Turbo, 28 take).
  QUY TẮC CỨNG: cấm atempo >1.15x — mọi câu 1.00x tại onset đúng. My sh010 tràn
  +0.45s, My sh030 tràn +0.55s, Báo sh020 dứt sớm 0.40s, Báo sh050 dứt sớm 0.22s.
- File giao: delivery/ep020-master-1080p-v5.mp4 (sha {v5_sha[:12]}…, 27.50s,
  loudness {loud_i} LUFS) + delivery/ep020-subtitles-v5.srt (8 cue mới).
- SRT + word timings Remotion đo lại từ audio mới; render lại Boxed ->
  boxed-video-only-v5.mp4. Manifest + episode.yaml revision 5. Validator exit 0
  cả 2 stage. v1–v4 giữ nguyên. KHÔNG commit/push, KHÔNG đăng.
- CHỜ Richard duyệt v5 (giọng mới + khớp miệng lỏng do tai cậu ấy quyết).
"""
with open(log_path, "a", encoding="utf-8") as f:
    f.write(log_entry)
print(f"  -> work-log.md appended")

print("=== DONE: v5 ===")
print(f"  delivery/ep020-master-1080p-v5.mp4 sha {v5_sha}")
print(f"  delivery/ep020-subtitles-v5.srt")
print(f"  report: edit/build1080p/build-report-v5.md")
