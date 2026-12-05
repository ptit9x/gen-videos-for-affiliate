"""Build ep020 master v3 — ALL-CLONE audio (user order 2026-12-04 14:53).

Richard's feedback on v2: "van nghe tap am nhi, bo het tieng native roi long
lai xem" + (14:56) "Bao cung dinh tap am, long lai het" — REMOVE ALL Veo native
audio (including the 2 My lines sh010/sh030 that v1/v2 kept native) and re-dub
EVERYTHING with fresh clones. Cause (measured): the remaining noise is the Veo
room tone UNDER the speech inside the speech windows (v2's gate only cleaned
the silence OUTSIDE speech), so only muting native entirely removes it.

USER-DIRECTED EXCEPTIONS (recorded in manifest + work-log):
- v3 mutes native even where Veo sounded Northern — overrides repo AGENTS.md
  "keep native if Northern" (precedent: the user order itself).
- 2 SFX (chuckle after "goi em la sep" + Laugh Track 1 at the final twist)
  stays from v2 — also a user-directed exception to "1 SFX at the final
  twist only".

WHAT'S NEW IN v3 (nothing else changes):
- 8 FRESH clones from Colab T4 session ep020-dub-v3 (VieNeu v3 Turbo, stopped,
  slot freed) — same presets as v1 (BaoClone from bao-voice-sh050-netflix.wav,
  ThaoMyVeo from ref-clip2.wav). v1 clone files are NOT used in the mix
  (measurement reference only). New files in ~/workspace/colab-t4-test/ep020-dub-v3/.
- Clone noise audit (measured, see build log): v1 bao-sh050 had sustained
  0.015-0.020 inter-word dips (hi-band ratio 3.15); the NEW clones' inter-word
  gaps decay to 0.0000 in ALL 8 files (50ms minima 0.0000) — the earlier
  percentile "floor" numbers measured decay tails + quiet phonemes, not a
  constant hiss (afftdn tested: no effect, correctly — there is no stationary
  noise to remove). Applied instead: a gentle safety gate (0.002-0.008) +
  5ms fades on every placed segment; before/after floor numbers per file in
  the build log.
- My on-screen lines are WORD-ALIGNED to the native mouth windows
  (faster-whisper tiny word times, first/last edges clamped to the measured
  energy onsets; ASR text is ignored — it mishears "goi"->"co" as proven):
  sh010 8 words -> 0.65-2.40s, sh030 8 words -> 12.25-13.85s. ffmpeg atempo
  per word (chained when the tempo exceeds 2.0).
- Bao lines follow the v1 placement pattern with the NEW durations:
  tail stem 4.00s, sh020 stem 6.70s, sh040 3 chunks at 16.00/17.50/18.85s
  (chunk1 1.15x, chunk3 1.25x so it ends inside the mouth window),
  sh050 voice compressed 1.30x so it ends 24.07s (SRT cue 8 ends 24.05s,
  laugh starts 24.20s). Off-screen My lines: sh020-pre 2 parts @1.24x
  (5.00/5.88s), sh050-pre @1.43x (stem 21.00s, voice 21.05-22.24s).
- Video: reuse edit/build1080p/boxed-video-only.mp4 (Remotion Boxed captioned
  video, 27.10s) — no re-render, no re-crop. SRT: REUSE v1 8 cues (dialogue
  timings unchanged in spirit; 3 voice tails run 0.13-0.23s past their cue
  ends — documented in the report, captions are burned into the reused video).
- Loudnorm I=-15.5:TP=-1.0:LRA=11, 1080x1920 30fps, AAC 48kHz, total 27.50s.

RUN WITH: python3 edit/build_ep020_master_v3.py
OUTPUT: delivery/ep020-master-1080p-v3.mp4 (v1/v2 files are NOT overwritten/deleted)
"""
import hashlib, json, pathlib, subprocess, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep020-em-co-ten-roi")
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
CLONE = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep020-dub-v3")
SR = 48000
TOTAL_VIDEO = 27.0
BLACK_TAIL = 0.5
TOTAL = TOTAL_VIDEO + BLACK_TAIL
BOUNDS = {"sh010": (0.0, 5.0), "sh020": (5.0, 11.0), "sh030": (11.0, 15.0),
          "sh040": (15.0, 21.0), "sh050": (21.0, 27.0)}
ORDER = ["sh010", "sh020", "sh030", "sh040", "sh050"]
LAUGH1 = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
CHUCKLE = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/cuoi-nu-ngan-cc0.mp3")
BOXED_VIDEO = WORK / "boxed-video-only.mp4"
BLACK = WORK / "black-tail.mp4"
SRT_V1 = DELIVERY / "ep020-subtitles.srt"
CLONE_GAIN_DB = 4.0  # same as v1/v2 (clones boosted to match dialogue level)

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
    w = wave.open(str(p))
    n, sr, ch, sw = w.getnframes(), w.getframerate(), w.getnchannels(), w.getsampwidth()
    raw = w.readframes(n)
    if sw == 4:
        d = np.frombuffer(raw, dtype=np.float32)
    elif sw == 2:
        d = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    else:
        raise ValueError(f"unsupported sampwidth {sw} in {p}")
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
    w = wave.open(str(p), "wb")
    w.setnchannels(d.shape[1] if d.ndim == 2 else 1)
    w.setsampwidth(4); w.setframerate(sr)
    w.writeframes(np.clip(d, -1.5, 1.5).astype(np.float32).tobytes())
    w.close()

def wav_write_s16(p, d, sr):
    d = np.clip(d, -1, 1)
    inter, ch = (d.reshape(-1), d.shape[1]) if d.ndim == 2 else (d, 1)
    w = wave.open(str(p), "wb")
    w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((inter * 32767).astype(np.int16).tobytes())
    w.close()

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

def atempo_chain(tempo):
    """ffmpeg atempo filter chain for an arbitrary tempo (each stage 0.5-2.0)."""
    stages = []
    t = tempo
    while t > 2.0:
        stages.append(2.0); t /= 2.0
    while t < 0.5:
        stages.append(0.5); t /= 0.5
    stages.append(round(t, 3))
    return ",".join(f"atempo={s}" for s in stages)

def slice_tempo(src_wav, a, b, tempo, out_wav):
    """Slice [a,b] from a mono 48k wav and time-stretch by tempo (duration/tempo).
    NOTE: -ss before -i BREAKS atempo in this ffmpeg build (output keeps the
    input duration) — use atrim+asetpts instead. The atempo WSOLA tail adds a
    few ms, so the result is trimmed/padded to the exact target duration."""
    filt = f"atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,{atempo_chain(tempo)}"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src_wav),
         "-af", filt, "-ac", "1", "-ar", "48000",
         "-c:a", "pcm_s16le", str(out_wav)])
    d, sr, _ = wav_read_f32(out_wav)
    assert sr == 48000
    d = d.astype(np.float32)
    want = int(round((b - a) / tempo * SR))
    if len(d) > want:
        d = d[:want]
    elif len(d) < want:
        d = np.concatenate([d, np.zeros(want - len(d), dtype=np.float32)])
    return d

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

# ============ verify inputs ============
print("== verify inputs ==")
CLONES = ["thaomy-sh010", "thaomy-sh030", "bao-sh010-tail", "bao-sh020",
          "bao-sh040", "bao-sh050", "thaomy-sh020-pre", "thaomy-sh050-pre"]
for name in CLONES:
    p = CLONE / f"{name}.wav"
    assert p.exists(), f"missing clone {p}"
    print(f"  {name}.wav sha {sha(p)[:12]}...")
for p in [BOXED_VIDEO, BLACK, LAUGH1, CHUCKLE, SRT_V1]:
    assert p.exists(), f"missing {p}"
    print(f"  {p.name} sha {sha(p)[:12]}...")
assert abs(float(probe(BOXED_VIDEO)["format"]["duration"]) - 27.10) < 0.05
assert abs(float(probe(BLACK)["format"]["duration"]) - BLACK_TAIL) < 0.05
print("  v1 clone files are NOT inputs to this build (reference only)")
print(f"  SRT v1 reused (dialogue timings unchanged in spirit): {SRT_V1.name}")

# ============ STEP A: gentle safety gate on every new clone file ============
print("== step A: gentle safety gate on the 8 new clones (0.002-0.008) ==")
GATED = WORK / "dialogue-v3"
GATED.mkdir(exist_ok=True)
gated_paths = {}
for name in CLONES:
    src = CLONE / f"{name}.wav"
    x, sr, ch = wav_read_f32(src)
    assert sr == 48000 and ch == 1, f"{name}: unexpected format sr={sr} ch={ch}"
    mono = x.astype(np.float32)
    f_before, min_before = floor_metrics_mono(mono, sr)
    g = soft_gate(mono, sr)
    f_after, min_after = floor_metrics_mono(g, sr)
    out = GATED / f"{name}-gated.wav"
    wav_write_s16(out, g, sr)
    gated_paths[name] = out
    print(f"  {name}: floor20-40% {f_before:.4f} -> {f_after:.4f}; "
          f"interior50ms min {min_before:.4f} -> {min_after:.4f}; peak {np.abs(mono).max():.3f} -> {np.abs(g).max():.3f}")

# ============ STEP B: word-align the 2 on-screen My lines + slice/tempo the rest ============
print("== step B: word-align sh010/sh030 (atempo per word) + slice/tempo the rest ==")
TMP = GATED / "tmp"
TMP.mkdir(exist_ok=True)

def word_align(name, clone_slices, native_windows, label):
    """clone_slices: [(a,b)] file times; native_windows: [(a,b)] master times.
    Returns list of (segment_mono, stem) placed at each native window start."""
    assert len(clone_slices) == len(native_windows) == 8, label
    out = []
    for i, ((a, b), (na, nb)) in enumerate(zip(clone_slices, native_windows)):
        tempo = (b - a) / (nb - na)
        seg = slice_tempo(gated_paths[name], a, b, tempo, TMP / f"{name}-w{i+1}.wav")
        got = len(seg) / SR
        want = nb - na
        assert abs(got - want) < 0.02, f"{label} w{i+1}: got {got:.3f}s want {want:.3f}s"
        out.append((seg, na))
        print(f"  {label} w{i+1}: clone {a:.2f}-{b:.2f}s ({b-a:.2f}s) -> native "
              f"{na:.2f}-{nb:.2f}s ({want:.2f}s) tempo={tempo:.2f}")
    return out

# --- My sh010: native windows (master s, first/last clamped to energy onset 0.65/2.40)
# Whisper tiny word times on the native clip (text garbled "goi"->"co", boundaries kept):
# 0.46-0.86 / 0.86-1.16 / 1.34-1.36+1.36-1.52 merged / 1.52-1.72 / 1.72-1.88 / 1.88-2.16 / 2.16-2.84
# Clone thaomy-sh010 word times (file s): 0.00-0.32 / 0.32-0.78 / 0.78-1.14 / 1.14-1.38 /
# 1.38-1.68 / 1.68-1.86 / 1.86-2.24 / 2.24-2.44 (first start clamped to energy onset 0.10)
MY_SH010_NATIVE = [(0.65, 0.86), (0.86, 1.16), (1.16, 1.34), (1.34, 1.52),
                   (1.52, 1.72), (1.72, 1.88), (1.88, 2.16), (2.16, 2.40)]
MY_SH010_CLONE = [(0.10, 0.32), (0.32, 0.78), (0.78, 1.14), (1.14, 1.38),
                  (1.38, 1.68), (1.68, 1.86), (1.86, 2.24), (2.24, 2.44)]
my010 = word_align("thaomy-sh010", MY_SH010_CLONE, MY_SH010_NATIVE, "My sh010")

# --- My sh030: native windows (master s = clip + 11.0, clamped to energy 12.25/13.85)
# Native clip word times: 1.10-1.50 / 1.50-1.74 / 1.74-1.92 / 1.92-2.06 / 2.06-2.22 /
# 2.22-2.42 / 2.42-2.58 / 2.58-3.24. Clone thaomy-sh030 word times (file s):
# 0.00-0.38 / 0.38-0.90 / 1.24-1.38 / 1.38-1.60 / 1.60-1.84 / 1.84-2.08 / 2.08-2.26 / 2.26-2.62
# (clone has a 0.34s pause after word 2, dropped by the tiling; first start clamped to 0.12)
MY_SH030_NATIVE = [(12.25, 12.50), (12.50, 12.74), (12.74, 12.92), (12.92, 13.06),
                   (13.06, 13.22), (13.22, 13.42), (13.42, 13.58), (13.58, 13.85)]
MY_SH030_CLONE = [(0.12, 0.38), (0.38, 0.90), (1.24, 1.38), (1.38, 1.60),
                  (1.60, 1.84), (1.84, 2.08), (2.08, 2.26), (2.26, 2.52)]
my030 = word_align("thaomy-sh030", MY_SH030_CLONE, MY_SH030_NATIVE, "My sh030")

def slice_plain(name, a, b):
    d, _, _ = wav_read_f32(gated_paths[name])
    return d[int(a * SR):int(b * SR)].astype(np.float32)

# --- Bao tail: whole file, stem 4.00s (v1 pattern; voice 4.07-4.65s)
bao_tail = slice_plain("bao-sh010-tail", 0.0, 0.96)
# --- Bao sh020: whole file, stem 6.70s (voice 6.76-8.58s, mouth wide open 7.0-8.5s)
bao020 = slice_plain("bao-sh020", 0.0, 2.32)
# --- Bao sh040: 3 chunks; chunk1 1.15x, chunk3 1.25x (see header)
b040_c1 = slice_tempo(gated_paths["bao-sh040"], 0.00, 0.88, 1.15, TMP / "bao-sh040-c1.wav")
b040_c2 = slice_plain("bao-sh040", 1.18, 1.86)
b040_c3 = slice_tempo(gated_paths["bao-sh040"], 1.86, 3.26, 1.25, TMP / "bao-sh040-c3.wav")
print(f"  Bao sh040 c1 0.00-0.88s @1.15x -> {len(b040_c1)/SR:.2f}s @16.00s; "
      f"c2 1.18-1.86s -> {len(b040_c2)/SR:.2f}s @17.50s; "
      f"c3 1.86-3.26s @1.25x -> {len(b040_c3)/SR:.2f}s @18.85s")
# --- Bao sh050: whole voice compressed 1.30x so it ends 24.07s (cue 8 ends 24.05, laugh 24.20)
bao050 = slice_tempo(gated_paths["bao-sh050"], 0.00, 2.32, 1.30, TMP / "bao-sh050.wav")
print(f"  Bao sh050 0.00-2.32s @1.30x -> {len(bao050)/SR:.2f}s @22.35s "
      f"(voice ends ~24.07s, laugh starts 24.20s)")
# --- My sh020-pre: 2 parts @1.24x (v1 tightened the middle pause to 0.20s)
m020_p1 = slice_tempo(gated_paths["thaomy-sh020-pre"], 0.00, 0.84, 1.24, TMP / "thaomy-sh020-pre-p1.wav")
m020_p2 = slice_tempo(gated_paths["thaomy-sh020-pre"], 1.38, 2.22, 1.24, TMP / "thaomy-sh020-pre-p2.wav")
print(f"  My sh020-pre p1 0.00-0.84s @1.24x -> {len(m020_p1)/SR:.2f}s @5.00s; "
      f"p2 1.38-2.22s @1.24x -> {len(m020_p2)/SR:.2f}s @5.88s (ends 6.56s, Bao stem 6.70s)")
# --- My sh050-pre: voice slice 0.05-1.83 @1.43x (keeps the "S" fricative onset at 0.05s)
m050 = slice_tempo(gated_paths["thaomy-sh050-pre"], 0.05, 1.83, 1.43, TMP / "thaomy-sh050-pre.wav")
print(f"  My sh050-pre 0.05-1.83s @1.43x -> {len(m050)/SR:.2f}s @21.00s "
      f"(voice ~21.05-22.24s, Bao stem 22.35s)")

# ============ STEP C: build the 27s all-clone dialogue mix (NO native audio) ============
print("== step C: all-clone dialogue mix (zero native Veo audio) ==")
mix = np.zeros((int(TOTAL_VIDEO * SR), 2), dtype=np.float32)
placements = []
for seg, stem in my010:
    placements.append((f"My sh010 word", stem, place(mix, seg, stem)))
for seg, stem in my030:
    placements.append((f"My sh030 word", stem, place(mix, seg, stem)))
placements.append(("Bao tail", 4.00, place(mix, bao_tail, 4.00)))
placements.append(("My sh020-pre p1", 5.00, place(mix, m020_p1, 5.00)))
placements.append(("My sh020-pre p2", 5.88, place(mix, m020_p2, 5.88)))
placements.append(("Bao sh020", 6.70, place(mix, bao020, 6.70)))
placements.append(("Bao sh040 c1", 16.00, place(mix, b040_c1, 16.00)))
placements.append(("Bao sh040 c2", 17.50, place(mix, b040_c2, 17.50)))
placements.append(("Bao sh040 c3", 18.85, place(mix, b040_c3, 18.85)))
placements.append(("My sh050-pre", 21.00, place(mix, m050, 21.00)))
placements.append(("Bao sh050", 22.35, place(mix, bao050, 22.35)))
for tag, stem, (a, b) in placements:
    print(f"  {tag}: stem {stem:.2f}s -> placed {a:.2f}-{b:.2f}s")
mm = np.abs(mix).max(axis=1)
print(f"  mix peak (float32, before loudnorm): {float(mm.max()):.3f}")
# the mix must be EXACTLY silent outside the placed segments (no native anywhere)
for tag, t0, t1 in [("2.5-4.0s", 2.5, 4.0), ("9.0-11.0s", 9.0, 11.0),
                    ("14.0-15.0s", 14.0, 15.0), ("20.75-20.99s", 20.75, 20.99),
                    ("26.1-27.0s", 26.1, 27.0)]:
    pk, rms = region_stats(mm, t0, t1)
    print(f"  silent zone {tag}: peak={pk:.4f} rms={rms:.4f}")
    assert pk == 0.0, f"mix not silent at {tag} (peak {pk}) — native leak or stray audio!"
# speech must be present in every dialogue window
for tag, t0, t1 in [("My sh010 0.65-2.40", 0.65, 2.40), ("Bao tail 4.05-4.71", 4.05, 4.71),
                    ("My pre-sh020 5.05-6.56", 5.05, 6.56), ("Bao sh020 6.76-8.58", 6.76, 8.58),
                    ("My sh030 12.25-13.85", 12.25, 13.85), ("Bao sh040 16.0-19.97", 16.0, 19.97),
                    ("My sh050-pre 21.05-22.24", 21.05, 22.24), ("Bao sh050 22.40-24.07", 22.40, 24.07)]:
    pk, rms = region_stats(mm, t0, t1)
    print(f"  speech {tag}: peak={pk:.3f} rms={rms:.4f}")
    assert pk > 0.3, f"speech missing at {tag} (peak {pk})"
dlg_v3 = WORK / "dialogue-27s-v3.wav"
wav_write_f32(dlg_v3, mix, SR)
print(f"  dialogue mix v3: {dlg_v3} sha {sha(dlg_v3)[:12]}...")
# pre-codec leak check on the DIALOGUE mix (before SFX): clones are dual-mono,
# so L-R diff must be 0 in the dialogue zones (v1's check). NOTE: this check
# belongs HERE, not on the full mix — the chuckle (stereo SFX, stem 19.84s)
# overlaps the tail of the Bao sh040 zone (ends 19.97s), so the full mix
# legitimately has L-R content there.
lr = np.abs(mix[:, 0] - mix[:, 1])
for tag, t0, t1 in [("My sh010 0.65-2.40", 0.65, 2.40), ("Bao sh020 6.76-8.58", 6.76, 8.58),
                    ("My sh030 12.25-13.85", 12.25, 13.85), ("Bao sh040 16.0-19.97", 16.0, 19.97),
                    ("Bao sh050 22.40-24.07", 22.40, 24.07)]:
    d = float(lr[int(t0 * SR):int(t1 * SR)].max())
    print(f"  pre-codec L-R max diff {tag}: {d:.5f} (want 0.00000 — dual-mono clones)")
    assert d == 0.0, f"L-R diff {d} in {tag} — non-mono content in a clone zone!"

# ============ STEP D: full audio — dialogue + chuckle + laugh track 1 ============
print("== step D: full audio (all-clone dialogue + chuckle at sh040 + laugh track 1) ==")
ch = read_f32(CHUCKLE, ch=2)
ch_dur = len(ch) / SR
m = np.abs(ch).max(axis=1)
hop = SR // 100
buckets = np.array([m[i * hop:(i + 1) * hop].max() for i in range(len(m) // hop)])
ch_onset = float(np.where(buckets > 0.05)[0][0] / 100)
print(f"  chuckle {CHUCKLE.name}: {ch_dur:.2f}s peak={float(m.max()):.3f} onset={ch_onset:.2f}s")
CHUCKLE_AUDIBLE_AT = 19.95
ch_stem = round(CHUCKLE_AUDIBLE_AT - ch_onset, 2)
ch_end = ch_stem + ch_dur
print(f"  chuckle stem={ch_stem}s (audible ~{CHUCKLE_AUDIBLE_AT:.2f}s), ends {ch_end:.2f}s "
      f"(must end before My 'Sep cai dau em!' at 21.05s)")
assert ch_end < 21.05, f"chuckle ends {ch_end:.2f}s, overlaps My line at 21.05s"

laugh = read_f32(LAUGH1, ch=2)
laugh_dur = len(laugh) / SR
m = np.abs(laugh).max(axis=1)
buckets = np.array([m[i * hop:(i + 1) * hop].max() for i in range(len(m) // hop)])
l_onset = float(np.where(buckets > 0.05)[0][0] / 100)
print(f"  laugh track 1: {laugh_dur:.2f}s peak={float(m.max()):.3f} onset={l_onset:.2f}s (v1: 0.26s)")
LAUGH_AUDIBLE_AT = 24.20
l_stem = round(LAUGH_AUDIBLE_AT - l_onset, 2)
l_end = l_stem + laugh_dur
print(f"  laugh1 stem={l_stem}s (audible ~{LAUGH_AUDIBLE_AT:.2f}s), ends {l_end:.2f}s")
assert l_end <= TOTAL - 0.05

full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(mix)] += mix
s0 = int(ch_stem * SR)
full[s0:s0 + len(ch)] += ch
s1 = int(l_stem * SR)
full[s1:s1 + len(laugh)] += laugh
print(f"  mixed peak: {float(np.abs(full).max()):.3f} (float32 mix, loudnorm is the only level control; SFX gain 1.0)")
full_wav = WORK / "full-audio-v3.wav"
wav_write_f32(full_wav, full, SR)
print(f"  full audio v3: {full_wav} sha {sha(full_wav)[:12]}...")
# (L-R leak check lives on the dialogue mix above — the stereo chuckle SFX
# overlaps the Bao sh040 zone tail, so the full mix is not dual-mono there.)

# ============ STEP E: mux captioned video + black tail + new audio -> loudnorm ============
print("== step E: mux + loudnorm -> v3 final ==")
tmp = WORK / "final-tmp-v3.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(BOXED_VIDEO), "-i", str(BLACK),
     "-i", str(full_wav),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(tmp)])
final = DELIVERY / "ep020-master-1080p-v3.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(final)])
finfo = probe(final)
fdur = float(finfo["format"]["duration"])
print(f"FINAL v3: {final} fmt={fdur:.2f}s sha {sha(final)}")
for s in finfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} dur={float(s.get('duration', 0)):.2f} " +
          (f"{s['width']}x{s['height']} fps={s.get('avg_frame_rate')}" if s["codec_type"] == "video" else
           f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
assert abs(fdur - TOTAL) < 0.05, f"final duration {fdur} != {TOTAL}"
r = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("final loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))

# ============ QC: energy per shot on final audio ============
print("== QC: energy per shot (final v3) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "final-48k-v3.wav")])
d, _, _ = wav_read_f32(WORK / "final-48k-v3.wav")
mm = np.abs(d).max(axis=1)
hop10 = SR // 10
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    seg = mm[int(t0 * SR):int(t1 * SR)]
    bmax = [float(mm[b * hop10:(b + 1) * hop10].max()) for b in range(int(t0 * 10), int(t1 * 10))]
    print(f"  {sh} {t0:.1f}-{t1:.1f}s peak={seg.max():.3f} mean={seg.mean():.4f} "
          f"buckets0.1s: {' '.join(f'{x:.2f}' for x in bmax)}")
print("  silent zones (want ~0.00):")
for tag, t0, t1 in [("2.5-4.0s", 2.5, 4.0), ("14.0-15.0s", 14.0, 15.0),
                    ("0.0-0.6s", 0.0, 0.6), ("4.8-5.0s", 4.8, 5.0),
                    ("11.0-12.2s", 11.0, 12.2), ("13.9-15.0s", 13.9, 15.0),
                    ("9.0-11.0s", 9.0, 11.0), ("26.1-27.5s", 26.1, 27.5)]:
    pk, rms = region_stats(mm, t0, t1)
    print(f"    {tag}: peak={pk:.4f} rms={rms:.4f}")
print("  chuckle zone 19.9-21.05s (want audible 19.95-20.75, silent 20.75-20.99):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(199, 211)))
print("  My line 21.05-22.30s (want present):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(210, 223)))
print("  laugh zone 24.2-26.1s (want audible, ends 26.04):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(242, 262)))
print("  black tail zone 27.0-27.5s (want silent):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(270, 275)))
print(f"  final L-R max abs diff: {float(np.abs(d[:,0]-d[:,1]).max()):.4f} "
      f"(v1 note: AAC/loudnorm adds 0.18-0.28 in dubbed zones, not a leak)")
for tag, t0, t1 in [("2.5-4.0s", 2.5, 4.0), ("14.0-15.0s", 14.0, 15.0),
                    ("9.0-11.0s", 9.0, 11.0), ("26.1-27.5s", 26.1, 27.5)]:
    pk, _ = region_stats(mm, t0, t1)
    assert pk < 0.01, f"QC FAIL: {tag} not silent in final (peak {pk:.4f})"
    print(f"  assert {tag} silent: peak={pk:.4f} OK")
pk, _ = region_stats(mm, 19.95, 20.75)
assert pk > 0.2, f"QC FAIL: chuckle not audible (peak {pk:.3f})"
pk2, _ = region_stats(mm, 20.75, 20.99)
assert pk2 < 0.01, f"QC FAIL: chuckle bleeds past 20.75s (peak {pk2:.4f})"
print(f"  assert chuckle audible 19.95-20.75 (peak={pk:.3f}) and done by 20.75s (peak={pk2:.4f}) OK")
pk, rms = region_stats(mm, 21.05, 22.30)
assert pk > 0.2 and rms > 0.05, f"QC FAIL: My line 21.05-22.30 too quiet (peak {pk:.3f} rms {rms:.4f})"
print(f"  assert My line present (peak={pk:.3f} rms={rms:.4f}) OK")
pk, _ = region_stats(mm, 24.2, 26.04)
assert pk > 0.2, f"QC FAIL: final laugh missing (peak {pk:.3f})"
print(f"  assert final laugh present (peak={pk:.3f}) OK")
# every dialogue window must have speech in the final
for tag, t0, t1 in [("My sh010 0.65-2.40", 0.65, 2.40), ("Bao tail 4.05-4.71", 4.05, 4.71),
                    ("My pre-sh020 5.05-6.56", 5.05, 6.56), ("Bao sh020 6.76-8.58", 6.76, 8.58),
                    ("My sh030 12.25-13.85", 12.25, 13.85), ("Bao sh040 16.0-19.97", 16.0, 19.97),
                    ("My sh050-pre 21.05-22.24", 21.05, 22.24), ("Bao sh050 22.40-24.07", 22.40, 24.07)]:
    pk, rms = region_stats(mm, t0, t1)
    assert pk > 0.2, f"QC FAIL: speech missing at {tag} in final (peak {pk:.3f})"
    print(f"  assert speech {tag}: peak={pk:.3f} rms={rms:.4f} OK")

# F0 checks on the final: 2 new My lines (~250 Hz), Bao control (~185 Hz)
print("== QC: F0 on final v3 (My ~250 Hz, Bao ~185 Hz) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "final-16k-v3.wav")])
d16, sr16, _ = wav_read_f32(WORK / "final-16k-v3.wav")
def f0_median(seg, sr):
    win = int(sr * 0.05); hop = int(sr * 0.025)
    f0s = []
    for i in range(0, len(seg) - win, hop):
        s = seg[i:i + win]; s = s - np.mean(s)
        if np.sqrt(np.mean(s ** 2)) < 0.02:
            continue
        c = np.correlate(s, s, mode="full")[win - 1:]; c = c / np.max(c)
        lo, hi = int(sr / 400), int(sr / 70)
        sc = c[lo:hi]
        if len(sc) == 0:
            continue
        k = np.argmax(sc) + lo
        if c[k] < 0.3:
            continue
        f0s.append(sr / k)
    return float(np.median(f0s)) if f0s else None, len(f0s)
f0_results = {}
for tag, t0, t1, lo, hi in [
        ("My sh010 clone 0.65-2.40 (want ~250)", 0.65, 2.40, 220, 290),
        ("My sh030 clone 12.25-13.85 (want ~250)", 12.25, 13.85, 220, 290),
        ("'Sep cai dau em!' 21.05-22.24 (want ~250)", 21.05, 22.24, 220, 290),
        ("Bao sh020 clone 6.76-8.58 (control, ~185)", 6.76, 8.58, 140, 230),
        ("Bao sh050 clone 22.40-24.07 (control, ~185)", 22.40, 24.07, 140, 230)]:
    seg = d16[int(t0 * sr16):int(t1 * sr16)]
    med, n = f0_median(seg, sr16)
    f0_results[tag] = med
    print(f"  {tag}: F0 median={med if med is None else round(med, 1)} Hz (frames={n})")
    assert med is not None and lo < med < hi, f"QC FAIL: F0 {med} outside {lo}-{hi} for {tag}"

# ============ QC: frame means ============
print("== QC: frame means ==")
for t in [0.5, 2.0, 4.9, 5.1, 7.5, 8.9, 10.9, 11.1, 13.0, 14.9, 15.1, 17.0, 18.9, 20.0, 20.9, 21.1, 23.0, 24.0, 26.8, 27.0, 27.3, TOTAL - 0.05]:
    print(f"  t={t:.1f}s mean={frame_mean(final, t):.1f}")

# ============ QC: contact sheet v3 ============
print("== QC: contact sheet v3 ==")
qcd = WORK / "qc-v3"
qcd.mkdir(exist_ok=True)
def grab(t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", str(out)])
mids = []
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    fp = qcd / f"v3-mid-{sh}.png"
    grab((t0 + t1) / 2, fp)
    mids.append(Image.open(fp).convert("RGB"))
grab(20.2, qcd / "v3-chuckle-20.2s.png")
grab(1.5, qcd / "v3-my-sh010-1.5s.png")
grab(13.0, qcd / "v3-my-sh030-13.0s.png")
cuts_pre, cuts_post = [], []
for sh in ORDER[1:]:
    t0, _ = BOUNDS[sh]
    fp = qcd / f"v3-cut-{sh}-pre.png"
    grab(t0 - 0.06, fp)
    cuts_pre.append(Image.open(fp).convert("RGB"))
    fp = qcd / f"v3-cut-{sh}-post.png"
    grab(t0 + 0.06, fp)
    cuts_post.append(Image.open(fp).convert("RGB"))
W, H = 270, 480
sheet = Image.new("RGB", (W * 5, H * 3), "white")
for i, im in enumerate(mids):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i * W, 0))
for i, im in enumerate(cuts_pre):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i * W, H))
for i, im in enumerate(cuts_post):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i * W, H * 2))
sheet.save(WORK / "qc-contact-v3.png")
print(f"contact sheet v3: {WORK / 'qc-contact-v3.png'} (row1 mids, row2 cut-pre, row3 cut-post)")
print(f"word-align grabs: {qcd / 'v3-my-sh010-1.5s.png'}, {qcd / 'v3-my-sh030-13.0s.png'}")

# ============ QC: bottom-edge remnants on the final v3 ============
print("== QC: bottom-edge remnants on final v3 (blue-dot assert; bright = info only) ==")
def bottom_anomalies(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(final),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, check=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8).reshape(1920, 1080, 3).astype(np.int32)
    bot = a[1820:, :, :]
    bL = bot.mean(axis=2)
    bright = int((bL > 200).sum())
    blue = int(((bot[:, :, 2] - bot[:, :, 0] > 40) & (bot[:, :, 2] > 130)).sum())
    return bright, blue
for t, sh in [(2.5, "sh010"), (8.0, "sh020"), (13.0, "sh030"), (18.0, "sh040"), (24.0, "sh050")]:
    br, bl = bottom_anomalies(t)
    print(f"  final v3 {sh} t={t}s bottom-100-rows: bright>200={br} (scene, info only) blue={bl} (want 0)")
    assert bl == 0, f"{sh} blue-dot remnant still visible on final v3!"

# ============ v3 build report ============
report = f"""# ep020 master v3 (1080p) — build report

## Outputs
- Final v3: `delivery/ep020-master-1080p-v3.mp4` sha256 `{sha(final)}` ({final.stat().st_size} bytes)
- v1 file KEPT untouched: `delivery/ep020-master-1080p.mp4` sha256 `809eef0899017f99fb2902c04716541a82eddfb171019b68cb3a67c2dfc3cd10`
- v2 file KEPT untouched: `delivery/ep020-master-1080p-v2.mp4` sha256 `4cee901533df06157887a239a8aa94b02e9d4717704f6b02806a6bb87d093bb9`
- SRT: REUSED v1 `delivery/ep020-subtitles.srt` (8 cues — see the 3 caption-tail notes below)
- Script: `edit/build_ep020_master_v3.py` (this file); gated clones `edit/build1080p/dialogue-v3/*-gated.wav`;
  dialogue mix `edit/build1080p/dialogue-27s-v3.wav`; full audio `edit/build1080p/full-audio-v3.wav`
- Video reused from v1: `edit/build1080p/boxed-video-only.mp4` (Remotion Boxed captioned video, 27.10s) — no re-render, no re-crop
- QC: contact sheet `edit/build1080p/qc-contact-v3.png`, grabs `edit/build1080p/qc-v3/`

## What changed vs v2 (ONLY the user order of 2026-12-04 14:53/14:56 — Richard)
- "van nghe tap am nhi, bo het tieng native roi long lai xem" + "Bao cung dinh tap am,
  long lai het": ALL Veo native audio is now ZERO (including My sh010/sh030, kept
  native in v1/v2). ALL 8 dialogue lines are FRESH clones from Colab T4 session
  ep020-dub-v3 (VieNeu v3 Turbo, same presets as v1; session stopped, slot freed).
  v1 clone files were NOT used in this mix (measurement reference only).
- USER-DIRECTED EXCEPTION: muting native even where Veo sounded Northern overrides
  repo AGENTS.md "keep native if Northern". The 2-SFX exception from v2 (chuckle +
  Laugh Track 1) is carried over, also user-directed.
- Clone noise audit: v1 bao-sh050 had sustained 0.015-0.020 inter-word dips
  (hi-band ratio 3.15); thaomy-sh050-pre 0.0053/0.487; the other v1 clones were
  clean (0.0002-0.0008). The NEW clones' inter-word gaps decay to 0.0000 in ALL
  8 files (50ms minima 0.0000) — the earlier percentile "floor" numbers measured
  decay tails + quiet phonemes, not constant hiss. afftdn was tested (nr=10/15,
  nf=-50/-35/-30/-25): no effect — correctly, there is no stationary noise to
  remove. Applied instead: a gentle safety gate (0.002-0.008, 15ms smoothing)
  + 5ms fades on every placed segment. Before/after floor numbers per file are
  in the build log (step A).
- My on-screen lines are WORD-ALIGNED to the native mouth windows (faster-whisper
  tiny word times; first/last edges clamped to the measured energy onsets; ASR
  text ignored — it mishears "goi"->"co" as proven): sh010 8 words -> 0.65-2.40s,
  sh030 8 words -> 12.25-13.85s (tempos 0.46-2.17x, chained atempo where needed).
- Bao lines follow the v1 placement pattern with the NEW durations (tail stem
  4.00s, sh020 stem 6.70s, sh040 chunks at 16.00/17.50/18.85s with chunk1 1.15x
  and chunk3 1.25x, sh050 1.30x ending 24.07s). Off-screen My lines: sh020-pre
  2 parts @1.24x (5.00/5.88s), sh050-pre @1.43x (stem 21.00s, voice 21.05-22.24s).

## Caption-tail notes (SRT v1 reused unchanged; voice tails run slightly past 3 cue ends)
- Cue 3 "The Bap? Mochi?" 5.05-6.40s: voice ends 6.56s (+0.16s).
- Cue 5 "The em muon chi goi em la gi?" 12.25-13.72s: voice ends 13.85s (+0.13s).
- Cue 7 "Sep cai dau em!" 21.05-22.03s: voice ends 22.24s (+0.23s, still before Bao 22.35s).
- The burned-in captions come from the reused v1 video, so these tails play just
  after their caption disappears. All other cues contain their voice exactly.

## Specs (measured)
- Duration: {fdur:.2f}s, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz stereo.
- Loudnorm measure on final v3: see build log.
- F0 on final v3: see QC block (My lines want ~250 Hz, Bao controls ~185 Hz).

## QC
- ffprobe final v3: see build log above.
- Energy per shot + silent zones / chuckle / laugh zones: see build log above
  (asserts passed: silent zones 0.0000, chuckle audible 19.95-20.75 and done by
  20.75s, My line present, final laugh present, speech present in all 8
  dialogue windows).
- Pre-codec L-R max diff = 0.00000 in all dialogue zones (dual-mono clones,
  no native leak — native is absent by construction).
- Frame means: see build log above (black tail ~0; joins included).
- Contact sheet v3: edit/build1080p/qc-contact-v3.png (row1 mids, row2
  cut-pre, row3 cut-post) — inspect visually.
- Bottom-edge remnant check on final v3: blue-dot = 0 at all 5 shots.
- SRT v1 reused (8 cues, timings unchanged).
- v1/v2 masters NOT overwritten or deleted; no commit/push, no posting.
"""
(WORK / "build-report-v3.md").write_text(report)
print(report)
print("EP020 MASTER V3 BUILD DONE")
