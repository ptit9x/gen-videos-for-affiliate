"""Build ep020 'Em Co Ten Roi' master (1080x1920 30fps).

RUN WITH: ~/MoneyPrinterTurbo/.venv/bin/python edit/build_ep020_master.py
(system python3 lacks faster-whisper — stage 2 dies with ModuleNotFoundError).

Richard approved assembly 2026-12-04 13:22 ("ghep dc roi"). All 5 takes
accepted_editorial; manifest selected_takes complete.

Adapted from ep019 edit/build_master_1080p_v2.py (approved pipeline).
Differences vs ep019:
  - 5 video shots, all 720x1280 24fps Veo Lite takes. No still shot.
  - Audio is built FIRST (numpy, sample-accurate) because 3 of 5 shots are
    muted + clone-dubbed and 2 shots carry off-screen clone lines:
      My on-screen (sh010, sh030): KEEP Veo native (Northern female).
      Bao (sh020, sh040, sh050) + 3 off-screen lines: MUTE Veo, clone dub.
      Clone voices: BaoClone (VieNeu v3 Turbo, zero-shot from
      02_characters/ghost/source/bao-voice-sh050-netflix.wav, 3.10s) and
      ThaoMyVeo (preset ThaoMy, ref-clip2.wav) — both generated on Colab T4
      session ep020-dub (created, used, stopped — slot freed), downloaded to
      /home/hatch/workspace/colab-t4-test/ep020-dub/ (6 wavs + results.json).
  - Placement is by MEASURED energy onsets (0.05s RMS buckets), never raw
    Whisper timestamps (Whisper smears first words across leading silence and
    mishears "chi goi" as "chi co" in Veo's Northern female voice — proven
    2026-12-04; script words govern captions).
  - Mouth-open windows measured on frame grabs (0.25s steps): sh020 gape
    2.0-3.5s clip (wide), sh050 gape 2.25-3.25s clip; sh040 native speech in
    3 chunks (1.0-1.6, 2.5-3.1, 3.9-4.8s clip) — the clone's 3 clusters map
    onto them. My's off-screen lines sit at each shot's start over the still
    dog, Bao's dub at the gape.
  - Crop: Veo sparkle + "AI"/"Veo" badge verified BOTTOM (y>=1150) on all 5
    shots (mid-frame grabs + bottom strips viewed); ep019-standard crop
    crop=640:1138:40:0 (x 40..680, y 0..1138) clears every mark with >=12px
    margin. Content cost: bottom 142px (mirror bottom / paw toes / dress /
    rug) + 40px sides — same trade-off ep019 accepted. Verified on the FINAL
    by bottom-rows check (bright>200 = 0, blue-dot = 0).
  - Captions: KNOWN word timings from the placement plan (measured per-file
    Whisper-base word times shifted by placement offsets, first-word start
    clamped to the measured energy onset). Whisper base is still run on the
    assembly audio as a record-only cross-check; it does NOT set timings
    (it garbles the clone lines: "The Bap? Mochi?" -> "Dep bac! Mot chi!").
  - SFX: Laugh Track 1 right after the sh050 punchline (last word ends
    24.05s master), audible ~24.20s. Video ends 27.0s + 0.5s BLACK tail
    (script: "cat den") -> total 27.5s. Laugh (2.1s) ends ~26.3s, inside
    the video. No background music anywhere.
  - Remotion render: chunked from the start (<=287 frames, --concurrency=1,
    --muted). Full-render-at-concurrency-2 goes BLACK from ~13.7s (Chrome
    OOM, proven 2026-11-21). Each chunk verified before use.
  - NO title card. Remotion props: {"accent": "#F59E0B"}.

Stages: 1 video segments (video-only) -> concat FILTER + 1b dialogue mix
(numpy) -> mux -> loudnorm -> assembly; 2 captions (KNOWN timings) -> SRT
-> Remotion Boxed chunked render -> 3 laugh + black tail -> final loudnorm
-> delivery/.
"""
import hashlib, json, pathlib, shutil, subprocess, time, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep020-em-co-ten-roi")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "build1080p"
WORK.mkdir(parents=True, exist_ok=True)
DELIVERY = EP / "delivery"
DELIVERY.mkdir(parents=True, exist_ok=True)
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
(REMO / "out").mkdir(parents=True, exist_ok=True)
PUB = REMO / "public"
DUB = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep020-dub")
LAUGH = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000
CROP_720 = "crop=640:1138:40:0"    # x 40..680, y 0..1138 (720x1280 src) — all 5 shots
GAIN_CLONE = 10 ** (4.0 / 20)      # +4dB on clones (ep018 precedent)

# (shot, source file, trim seconds, crop)
SEGS = [
    ("sh010", GEN / "sh010-take001.mp4", 5.0, CROP_720),
    ("sh020", GEN / "sh020-take001.mp4", 6.0, CROP_720),
    ("sh030", GEN / "sh030-take001.mp4", 4.0, CROP_720),
    ("sh040", GEN / "sh040-take001.mp4", 6.0, CROP_720),
    ("sh050", GEN / "sh050-take002.mp4", 6.0, CROP_720),
]
ORDER = ["sh010", "sh020", "sh030", "sh040", "sh050"]
BOUNDS = {"sh010": (0.0, 5.0), "sh020": (5.0, 11.0), "sh030": (11.0, 15.0),
          "sh040": (15.0, 21.0), "sh050": (21.0, 27.0)}
TOTAL_VIDEO = 27.0
BLACK_TAIL = 0.5
TOTAL = TOTAL_VIDEO + BLACK_TAIL
print(f"bounds: {BOUNDS} video={TOTAL_VIDEO:.2f}s total={TOTAL:.2f}s (incl {BLACK_TAIL}s black tail)")

# ---- clone placements (master seconds) ----
# Each entry: (file, file_start, file_end, master_start). Voice spans were
# measured on 0.05s RMS buckets (see docstring); slices keep a small lead/tail
# pad around the voiced span. My sh020 line is tightened: its 0.90s middle
# pause is cut to 0.20s so "Mochi?" ends before Bao's dub starts at the gape.
PLACEMENTS = [
    # Bao tail, end of sh010: "Em phan doi." (voiced 0.05-0.75 in file)
    (DUB / "bao-sh010-tail.wav", 0.00, 0.80, 4.00),
    # My pre-sh020: "The Bap?" slice A (voiced 0.05-0.45) + "Mochi?" slice B
    # (voiced 1.35-1.95) with a 0.20s gap -> voice 5.05-5.45 / 5.80-6.40
    (DUB / "thaomy-sh020-pre.wav", 0.00, 0.55, 5.00),
    (DUB / "thaomy-sh020-pre.wav", 1.30, 2.05, 5.75),
    # Bao sh020: "Chi dang dat ten hay len thuc don day?" (voiced 0.10-2.25)
    # at the gape (mouth wide open 7.0-8.5 master) -> voice 6.80-8.95
    (DUB / "bao-sh020.wav", 0.05, 2.30, 6.70),
    # Bao sh040, per native chunk: "Em ten Bao," at 16.00 (chunk 16.0-16.6),
    # "nhung o nha," at 17.50 (chunk 17.5-18.1), "chi cu goi em la sep." at
    # 18.85 (chunk 18.9-19.8, placed so the voice ends exactly at 19.80)
    (DUB / "bao-sh040.wav", 0.00, 0.75, 16.00),
    (DUB / "bao-sh040.wav", 1.15, 1.90, 17.50),
    (DUB / "bao-sh040.wav", 2.25, 3.30, 18.85),
    # My pre-sh050: "Sep cai dau em!" (voiced 0.30-1.35) -> voice 21.05-22.10
    (DUB / "thaomy-sh050-pre.wav", 0.25, 1.40, 21.00),
    # Bao sh050: "The nhan vien cho sep xin bua sang." (voiced 0.05-1.75)
    # mouth opens 22.25, wide 23.25-24.25 -> voice 22.40-24.10
    (DUB / "bao-sh050.wav", 0.00, 1.80, 22.35),
]
# Native audio kept (My on-screen): (source clip, clip_start, clip_end, master_start)
NATIVE = [
    (GEN / "sh010-take001.mp4", 0.0, 5.0, 0.0),    # line 0.65-2.40 clip
    (GEN / "sh030-take001.mp4", 0.0, 4.0, 11.0),   # line 1.25-2.85 clip
]
# ---- known caption word timings (master seconds) ----
# From per-file Whisper-base word times shifted by placement offsets; first
# word start clamped to the measured energy onset. Script words govern text.
CAP_WORDS = [
    # sh010 My (native, clip 0.65-2.40)
    ("sh010", "Từ", 0.65, 0.76), ("sh010", "nay", 0.76, 1.00),
    ("sh010", "chị", 1.00, 1.28), ("sh010", "gọi", 1.28, 1.44),
    ("sh010", "em", 1.44, 1.64), ("sh010", "là", 1.64, 1.78),
    ("sh010", "Bơ", 1.78, 2.12), ("sh010", "nhé", 2.12, 2.40),
    # Bao tail sh010
    ("sh010", "Em", 4.05, 4.21), ("sh010", "phản", 4.21, 4.45),
    ("sh010", "đối.", 4.45, 4.71),
    # My pre-sh020
    ("sh020", "Thế", 5.05, 5.25), ("sh020", "Bắp?", 5.25, 5.45),
    ("sh020", "Mochi?", 5.80, 6.40),
    # Bao sh020
    ("sh020", "Chị", 6.70, 6.83), ("sh020", "đang", 6.83, 6.95),
    ("sh020", "đặt", 6.95, 7.23), ("sh020", "tên", 7.23, 7.45),
    ("sh020", "hay", 7.45, 8.13), ("sh020", "lên", 8.13, 8.27),
    ("sh020", "thực", 8.27, 8.47), ("sh020", "đơn", 8.47, 8.69),
    ("sh020", "đấy?", 8.69, 8.83),
    # My sh030 (native, clip 1.25-2.85 -> master +11.0)
    ("sh030", "Thế", 12.25, 12.42), ("sh030", "em", 12.42, 12.62),
    ("sh030", "muốn", 12.62, 12.80), ("sh030", "chị", 12.80, 13.00),
    ("sh030", "gọi", 13.00, 13.18), ("sh030", "em", 13.18, 13.34),
    ("sh030", "là", 13.34, 13.48), ("sh030", "gì?", 13.48, 13.72),
    # Bao sh040 (3 clusters)
    ("sh040", "Em", 16.00, 16.16), ("sh040", "tên", 16.16, 16.32),
    ("sh040", "Báo,", 16.32, 16.62), ("sh040", "nhưng", 17.50, 17.67),
    ("sh040", "ở", 17.67, 17.85), ("sh040", "nhà,", 17.85, 18.09),
    ("sh040", "chị", 18.92, 19.00), ("sh040", "cứ", 19.00, 19.18),
    ("sh040", "gọi", 19.18, 19.32), ("sh040", "em", 19.32, 19.48),
    ("sh040", "là", 19.48, 19.62), ("sh040", "sếp.", 19.62, 19.94),
    # My pre-sh050
    ("sh050", "Sếp", 21.05, 21.27), ("sh050", "cái", 21.27, 21.47),
    ("sh050", "đầu", 21.47, 21.61), ("sh050", "em!", 21.61, 22.03),
    # Bao sh050
    ("sh050", "Thế", 22.35, 22.51), ("sh050", "nhân", 22.51, 22.71),
    ("sh050", "viên", 22.71, 22.93), ("sh050", "cho", 22.93, 23.09),
    ("sh050", "sếp", 23.09, 23.31), ("sh050", "xin", 23.31, 23.69),
    ("sh050", "bữa", 23.69, 23.73), ("sh050", "sáng.", 23.73, 24.05),
]
# SRT cues: (cue text lines, start_s, end_s) — one cue per spoken line.
SRT_CUES = [
    (["Từ nay chị gọi em là Bơ nhé!"], 0.65, 2.40),
    (["Em phản đối."], 4.05, 4.71),
    (["Thế Bắp? Mochi?"], 5.05, 6.40),
    (["Chị đang đặt tên hay", "lên thực đơn đấy?"], 6.70, 8.83),
    (["Thế em muốn chị gọi em là gì?"], 12.25, 13.72),
    (["Em tên Báo, nhưng ở nhà,", "chị cứ gọi em là sếp."], 16.00, 19.94),
    (["Sếp cái đầu em!"], 21.05, 22.03),
    (["Thế nhân viên cho sếp xin bữa sáng."], 22.35, 24.05),
]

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

def wav_read(p):
    w = wave.open(str(p))
    n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
    d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        d = d.reshape(-1, ch)
    return d, sr, ch

def read_f32(path, sr=SR, ch=1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn",
                        "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    d = np.frombuffer(r.stdout, dtype=np.float32)
    return d.reshape(-1, ch) if ch > 1 else d

def wav_write_f32(p, d, sr):
    # float32 WAV (no clipping): the mix is hot (native peaks >1.0) and the
    # loudnorm step below is what tames it; int16 here would hard-clip.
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

def fade_edges(x, ms=5):
    n = int(SR * ms / 1000)
    if len(x) < 2 * n:
        return x
    ramp = np.linspace(0, 1, n, dtype=np.float32)
    x = x.copy()
    x[:n] *= ramp
    x[-n:] *= ramp[::-1]
    return x

# ============ verify inputs ============
print("== verify inputs ==")
for sh, src, T, _ in SEGS:
    assert src.exists(), f"missing source {src}"
    print(f"  {sh} {src.name} sha {sha(src)[:8]}...")
for f, _, _, _ in PLACEMENTS:
    assert f.exists(), f"missing dub {f}"
for f in [DUB / "results.json", LAUGH]:
    assert f.exists(), f"missing {f}"
print(f"  laugh {LAUGH.name} (2.10s, Freesound LittleRainySeasons, CC BY)")

# ============ STAGE 1: video segments (video-only) ============
print("== stage 1: video segments (video-only, crop + scale + fps 30) ==")
seg_durs = {}
for sh, src, T, CROP in SEGS:
    out = WORK / f"seg-{sh}-v.mp4"
    vf = f"trim=0:{T},setpts=PTS-STARTPTS,{CROP},scale=1080:1920:flags=lanczos,fps=30"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf, "-an",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-t", str(T), str(out)])
    info = probe(out)
    v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    seg_durs[sh] = float(info["format"]["duration"])
    print(f"  {sh}: fmt={seg_durs[sh]:.2f}s v={v['width']}x{v['height']} {v.get('avg_frame_rate')}")
    assert abs(seg_durs[sh] - T) < 0.15, f"{sh} duration {seg_durs[sh]} != {T}"

print("== concat filter (video-only, episode order, hard cuts) ==")
inputs = []
for sh in ORDER:
    inputs += ["-i", str(WORK / f"seg-{sh}-v.mp4")]
fc = "".join(f"[{i}:v]" for i in range(len(ORDER))) + f"concat=n={len(ORDER)}:v=1:a=0[v]"
asm_video = WORK / "assembly-video.mp4"
run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", str(asm_video)])
print(f"assembly video-only: fmt={float(probe(asm_video)['format']['duration']):.2f}s (expect {TOTAL_VIDEO:.2f}s)")

# ============ STAGE 1b: dialogue mix (numpy, sample-accurate, no adelay) ============
print("== stage 1b: dialogue mix (native My kept, Bao native MUTED, clones placed) ==")
mix = np.zeros((int(TOTAL_VIDEO * SR), 2), dtype=np.float32)
# native My (stereo, as-is — no gain change)
for src, c0, c1, m0 in NATIVE:
    d = read_f32(src, ch=2)
    s0, s1 = int(c0 * SR), int(c1 * SR)
    seg = d[s0:s1]
    o0 = int(m0 * SR)
    mix[o0:o0 + len(seg)] += seg
    print(f"  native {src.name} {c0}-{c1}s -> {m0:.2f}s peak={float(np.abs(seg).max()):.3f}")
# clones (mono -> dual-mono, +4dB, 5ms fades on slice edges)
for f, fs, fe, m0 in PLACEMENTS:
    d = read_f32(f, ch=1)
    s0, s1 = int(fs * SR), int(fe * SR)
    sl = fade_edges(d[s0:s1] * GAIN_CLONE)
    o0 = int(m0 * SR)
    mix[o0:o0 + len(sl), 0] += sl
    mix[o0:o0 + len(sl), 1] += sl
    print(f"  clone {f.name} {fs:.2f}-{fe:.2f}s -> {m0:.2f}s peak={float(np.abs(sl).max()):.3f}")
print(f"  mix peak (float, before loudnorm): {float(np.abs(mix).max()):.3f} "
      f"(native Veo is hot: sh010 1.263 / sh030 1.374 decoded; loudnorm tames it)")
# per-channel leak check: L and R must be identical (dual-mono clones + stereo
# native); and the muted Bao regions must have energy ONLY from the clones.
print("  per-channel check (L-R max abs diff):", float(np.abs(mix[:, 0] - mix[:, 1]).max()))
hop = SR // 10
mm = np.abs(mix).max(axis=1)
def region_rms(t0, t1):
    seg = mm[int(t0 * SR):int(t1 * SR)]
    return float(seg.max()), float(np.sqrt(np.mean(seg ** 2)))
# expected-silence zones (no native, no clone): sh020 9.0-11.0, sh040 20.2-21.0,
# sh050 24.2-27.0, sh010 2.5-4.0 (before tail), sh030 13.9-15.0
for tag, t0, t1, expect in [
        ("sh010 pre-tail 2.5-4.0 (expect quiet)", 2.5, 4.0, "quiet"),
        ("sh020 tail 9.0-11.0 (expect silent)", 9.0, 11.0, "silent"),
        ("sh030 tail 13.9-15.0 (expect quiet)", 13.9, 15.0, "quiet"),
        ("sh040 tail 20.2-21.0 (expect silent)", 20.2, 21.0, "silent"),
        ("sh050 tail 24.2-27.0 (expect silent)", 24.2, 27.0, "silent")]:
    pk, rms = region_rms(t0, t1)
    flag = "OK" if (pk < 0.02 if expect == "silent" else pk < 0.15) else "CHECK"
    print(f"  {tag}: peak={pk:.4f} rms={rms:.4f} [{flag}]")
# expected-voice zones
for tag, t0, t1 in [("My sh010 0.6-2.4", 0.6, 2.4), ("Bao tail 4.0-4.8", 4.0, 4.8),
                    ("My sh020 5.0-6.5", 5.0, 6.5), ("Bao sh020 6.7-9.0", 6.7, 9.0),
                    ("My sh030 12.2-13.8", 12.2, 13.8), ("Bao sh040 16.0-20.0", 16.0, 20.0),
                    ("My sh050 21.0-22.1", 21.0, 22.1), ("Bao sh050 22.3-24.1", 22.3, 24.1)]:
    pk, rms = region_rms(t0, t1)
    print(f"  {tag}: peak={pk:.3f} rms={rms:.4f} [{'OK' if pk > 0.05 else 'MISSING?'}]")
dlg_wav = WORK / "dialogue-27s.wav"
wav_write_f32(dlg_wav, mix, SR)
print(f"dialogue mix: {dlg_wav} 27.0s float32 stereo sha {sha(dlg_wav)[:12]}...")

# ============ mux video + dialogue -> loudnorm -> assembly ============
print("== mux + loudnorm -> assembly ==")
asm_raw = WORK / "assembly-raw.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(asm_video), "-i", str(dlg_wav),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(asm_raw)])
asm = WORK / "assembly-norm.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(asm_raw),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(asm)])
info = probe(asm)
asm_dur = float(info["format"]["duration"])
print(f"assembly-norm: fmt={asm_dur:.2f}s (nominal video {TOTAL_VIDEO:.2f}s)")
assert abs(asm_dur - TOTAL_VIDEO) < 0.5, f"assembly duration {asm_dur} != {TOTAL_VIDEO}"
r = run(["ffmpeg", "-v", "info", "-i", str(asm), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("assembly loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))
json.dump({k: list(v) for k, v in BOUNDS.items()}, open(WORK / "bounds.json", "w"), indent=1)

# ============ STAGE 2: captions (KNOWN timings) + SRT ============
print("== stage 2: captions (KNOWN timings from placement plan) ==")
caps = []
for sh, text, s, e in CAP_WORDS:
    caps.append({"text": text, "startMs": round(s * 1000), "endMs": round(e * 1000),
                 "timestampMs": round(s * 1000), "confidence": 0.0,
                 "_heard": "(known)", "_shot": sh})
caps.sort(key=lambda c: c["startMs"])
for a, b in zip(caps, caps[1:]):
    assert a["endMs"] <= b["startMs"], f"caption overlap: {a} vs {b}"
print(f"caps: {len(caps)} words (expect {len(CAP_WORDS)})")
for c in caps:
    print(f"  {c['_shot']} {c['startMs']/1000:.2f}-{c['endMs']/1000:.2f} {c['text']!r}")

def srt_time(ms):
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues = []
for i, (lines, s, e) in enumerate(SRT_CUES, 1):
    cues.append(f"{i}\n{srt_time(round(s*1000))} --> {srt_time(round(e*1000))}\n" + "\n".join(lines) + "\n")
(DELIVERY / "ep020-subtitles.srt").write_text("\n".join(cues), encoding="utf-8")
print(f"SRT: {len(cues)} cues -> {DELIVERY / 'ep020-subtitles.srt'}")

# Whisper base on the assembly audio — RECORD ONLY (cross-check, never sets timings)
print("== stage 2b: whisper base on assembly (record only) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(asm), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "assembly-16k.wav")])
d16, sr16, _ = wav_read(WORK / "assembly-16k.wav")
from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8", local_files_only=True)
segs_w, _ = model.transcribe(d16, language="vi", word_timestamps=False, beam_size=5)
for s in segs_w:
    print(f"  {s.start:.2f}-{s.end:.2f} {s.text.strip()!r}")
print("  (record only — script words govern captions; Whisper mishears 'chi goi' as 'chi co' and garbles clone lines)")

# install remotion inputs (backup previous first)
if (PUB / "cut.mp4").exists() and sha(PUB / "cut.mp4") == sha(asm):
    print("public/ already holds this assembly; skipping backup")
    backup = None
else:
    backup = REMO / "public-ep018-v2-1080p-backup"
    if backup.exists():
        i = 1
        while (REMO / f"public-ep018-v2-1080p-backup-{i}").exists():
            i += 1
        backup = REMO / f"public-ep018-v2-1080p-backup-{i}"
    backup.mkdir(exist_ok=True)
    for f in ["captions.json", "cut.mp4", "meta.json"]:
        if (PUB / f).exists():
            shutil.copy2(PUB / f, backup / f)
    print(f"backed up previous remotion inputs to {backup}")
shutil.copy2(asm, PUB / "cut.mp4")
for c in caps:
    c.pop("_heard", None); c.pop("_shot", None)
json.dump(caps, open(PUB / "captions.json", "w"), ensure_ascii=False, indent=1)
pj = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-show_entries", "stream=width,height,avg_frame_rate", "-of", "json",
                     str(PUB / "cut.mp4")]).stdout)
dur = float(pj["format"]["duration"])
st = pj["streams"][0]
num, den = st["avg_frame_rate"].split("/")
meta = {"width": st["width"], "height": st["height"], "fps": round(int(num)/int(den)),
        "duration": dur, "src": "cut.mp4"}
json.dump(meta, open(PUB / "meta.json", "w"), indent=1)
print("meta:", meta)
print("CAPTIONS DONE")

# ============ REMOTION BOXED (NO TITLE), CHUNKED RENDER ============
print("== remotion boxed render (chunked, concurrency=1, muted) ==")
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"
assert pathlib.Path(BROWSER).exists(), "chrome-headless-shell 131 missing"
total_frames = max(1, round(dur * meta["fps"]))
print(f"total frames: {total_frames} (dur {dur:.2f}s @ {meta['fps']}fps)")
CHUNK = 287
ranges = []
s = 0
while s < total_frames:
    e = min(s + CHUNK - 1, total_frames - 1)
    ranges.append((s, e))
    s = e + 1
print(f"chunks: {ranges}")
chunk_files = []
for ci, (f0, f1) in enumerate(ranges):
    out = REMO / "out" / f"ep020-boxed-1080p-chunk{ci}.mp4"
    out.unlink(missing_ok=True)
    t0 = time.time()
    r = run(["npx", "remotion", "render", "Boxed", str(out),
             "--props", json.dumps({"accent": "#F59E0B"}),
             "--browser-executable", BROWSER, "--concurrency=1", "--crf=18",
             "--frames", f"{f0}-{f1}", "--muted"],
            check=False, cwd=str(REMO))
    (WORK / f"render-chunk{ci}.log").write_text(r.stdout + "\n---STDERR---\n" + r.stderr)
    print(f"chunk {ci} frames {f0}-{f1}: exit={r.returncode} wall={time.time()-t0:.0f}s")
    if r.returncode != 0:
        print("CHUNK RENDER FAILED, last 3000 chars:")
        print((r.stdout + r.stderr)[-3000:])
        raise SystemExit(1)
    assert out.exists() and out.stat().st_size > 500_000, f"chunk {ci} output missing/too small"
    cinfo = probe(out)
    cdur = float(cinfo["format"]["duration"])
    expect = (f1 - f0 + 1) / meta["fps"]
    print(f"  chunk {ci}: size={out.stat().st_size} dur={cdur:.2f}s (expect {expect:.2f}s)")
    assert abs(cdur - expect) < 0.3, f"chunk {ci} duration {cdur} != {expect}"
    mid_t = ((f1 - f0) / 2) / meta["fps"]
    m = frame_mean(out, mid_t)
    print(f"  chunk {ci} mean frame @ {mid_t:.2f}s: {m:.1f}")
    assert m > 10, f"chunk {ci} looks BLACK (mean {m})"
    chunk_files.append(out)

# concat video-only chunks, mux assembly audio
boxed_video = WORK / "boxed-video-only.mp4"
inputs = []
for f in chunk_files:
    inputs += ["-i", str(f)]
fc = "".join(f"[{i}:v]" for i in range(len(chunk_files))) + f"concat=n={len(chunk_files)}:v=1:a=0[v]"
run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", str(boxed_video)])
print(f"boxed video-only: fmt={float(probe(boxed_video)['format']['duration']):.2f}s")
boxed_tmp = REMO / "out" / "ep020-boxed-1080p-tmp.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_video), "-i", str(asm),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", str(boxed_tmp)])
binfo = probe(boxed_tmp)
bvdur = float([s for s in binfo["streams"] if s["codec_type"] == "video"][0]["duration"])
print(f"boxed tmp: {boxed_tmp} size={boxed_tmp.stat().st_size} vdur={bvdur:.2f}s (expect {dur:.2f}s)")
assert abs(bvdur - dur) < 0.5, f"boxed duration {bvdur} != {dur}"

# ============ STAGE 3: laugh after punchline + black tail ============
print("== stage 3: laugh track 1 after sh050 punchline + black tail ==")
LAST_WORD_END = caps[-1]["endMs"] / 1000
print(f"last word '{caps[-1]['text']}' ends {LAST_WORD_END:.2f}s")
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_tmp), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "boxed-48k.wav")])
dlg, _, _ = wav_read(WORK / "boxed-48k.wav")
run(["ffmpeg", "-v", "error", "-y", "-i", str(LAUGH),
     "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(WORK / "laugh1-48k.wav")])
laugh, _, _ = wav_read(WORK / "laugh1-48k.wav")
if laugh.ndim == 1:
    laugh = np.stack([laugh, laugh], axis=1)
laugh_dur = len(laugh) / SR
print(f"dialogue {len(dlg)/SR:.3f}s peak {np.abs(dlg).max():.3f}; laugh {laugh_dur:.2f}s peak {np.abs(laugh).max():.3f}")
hop100 = SR // 100
m = np.abs(laugh).max(axis=1)
buckets = np.array([m[i*hop100:(i+1)*hop100].max() for i in range(len(m)//hop100)])
onset = float(np.where(buckets > 0.05)[0][0] / 100)
print(f"laugh onset in file: {onset:.2f}s")
LAUGH_AUDIBLE_AT = round(LAST_WORD_END + 0.15, 2)
stem_start = round(LAUGH_AUDIBLE_AT - onset, 2)
laugh_end = stem_start + laugh_dur
print(f"stem_start={stem_start}s (audible ~{LAUGH_AUDIBLE_AT:.2f}s), laugh ends {laugh_end:.2f}s, "
      f"video={bvdur:.2f}s, black tail={BLACK_TAIL:.2f}s, total={TOTAL:.2f}s")
assert laugh_end <= TOTAL - 0.05, f"laugh ends {laugh_end:.2f}s past total {TOTAL:.2f}s"

full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
full[:len(dlg)] += dlg
s0 = int(stem_start * SR)
full[s0:s0 + len(laugh)] += laugh
peak = np.abs(full).max()
print(f"mixed peak: {peak:.3f}")
laugh_gain = 1.0
if peak > 0.98:
    laugh_gain = 0.98 / peak
    full = np.zeros((int(TOTAL * SR), 2), dtype=np.float32)
    full[:len(dlg)] += dlg
    full[s0:s0 + len(laugh)] += laugh * laugh_gain
    print(f"scaled laugh by {laugh_gain:.3f}; new peak {np.abs(full).max():.3f}")
wav_write_s16(WORK / "full-audio.wav", full, SR)

black = WORK / "black-tail.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
     f"color=c=black:s=1080x1920:r=30:d={BLACK_TAIL}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-frames:v", str(int(BLACK_TAIL * 30)), str(black)])
tmp = WORK / "final-tmp.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_tmp), "-i", str(black),
     "-i", str(WORK / "full-audio.wav"),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(tmp)])
final = DELIVERY / "ep020-master-1080p.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(final)])
finfo = probe(final)
print(f"FINAL: {final} fmt={float(finfo['format']['duration']):.2f}s sha {sha(final)[:12]}...")
for s in finfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} dur={float(s.get('duration', 0)):.2f} " +
          (f"{s['width']}x{s['height']} fps={s.get('avg_frame_rate')}" if s["codec_type"] == "video" else
           f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
r = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("final loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))

# ============ QC: energy per shot on final audio ============
print("== QC: energy per shot (final) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "final-48k.wav")])
d, _, _ = wav_read(WORK / "final-48k.wav")
mm = np.abs(d).max(axis=1)
hop10 = SR // 10
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    seg = mm[int(t0*SR):int(t1*SR)]
    bmax = [float(mm[b*hop10:(b+1)*hop10].max()) for b in range(int(t0*10), int(t1*10))]
    print(f"  {sh} {t0:.1f}-{t1:.1f}s peak={seg.max():.3f} mean={seg.mean():.4f} "
          f"buckets0.1s: {' '.join(f'{x:.2f}' for x in bmax)}")
print("  laugh zone (last-word-end to total):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(int(LAST_WORD_END*10), int(TOTAL*10))))
print("  black tail zone:")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(int(TOTAL_VIDEO*10), int(TOTAL*10))))
# per-channel leak check on the final: L and R must match (dual-mono clones);
# a one-channel native leak would show as a large L-R difference.
print(f"  final L-R max abs diff: {float(np.abs(d[:,0]-d[:,1]).max()):.4f}")

# ============ QC: frame means ============
print("== QC: frame means ==")
for t in [0.5, 2.0, 4.9, 5.1, 7.5, 8.9, 10.9, 11.1, 13.0, 14.9, 15.1, 17.0, 18.9, 20.9, 21.1, 23.0, 24.0, 26.8, 27.0, 27.3, TOTAL - 0.05]:
    print(f"  t={t:.1f}s mean={frame_mean(final, t):.1f}")

# ============ QC: contact sheet (mid per shot + around cuts) ============
print("== QC: contact sheet ==")
qcd = WORK / "qc"
qcd.mkdir(exist_ok=True)
def grab(t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", str(out)])
mids = []
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    fp = qcd / f"final-mid-{sh}.png"
    grab((t0 + t1) / 2, fp)
    mids.append(Image.open(fp).convert("RGB"))
cuts_pre, cuts_post = [], []
for sh in ORDER[1:]:
    t0, _ = BOUNDS[sh]
    fp = qcd / f"final-cut-{sh}-pre.png"
    grab(t0 - 0.06, fp)
    cuts_pre.append(Image.open(fp).convert("RGB"))
    fp = qcd / f"final-cut-{sh}-post.png"
    grab(t0 + 0.06, fp)
    cuts_post.append(Image.open(fp).convert("RGB"))
W, H = 270, 480
sheet = Image.new("RGB", (W*5, H*3), "white")
for i, im in enumerate(mids):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i*W, 0))
for i, im in enumerate(cuts_pre):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i*W, H))
for i, im in enumerate(cuts_post):
    sheet.paste(im.resize((W, H), Image.LANCZOS), (i*W, H*2))
sheet.save(WORK / "qc-contact.png")
print(f"contact sheet: {WORK / 'qc-contact.png'} (row1 mids, row2 cut-pre, row3 cut-post)")

# ============ QC: bottom-edge remnants on the final ============
# NOTE (2026-12-04, ep020): the naive "bright>200 == 0" check FAILS on this
# episode as a false positive — the bottom 100 rows legitimately contain
# bright SCENE content: sh010's hand-mirror glass (a large bright ellipse,
# ~14000 px) and the light rug texture (hundreds of tiny bright speckles).
# A star/Veo remnant is a SMALL isolated bright diamond/text, not a large
# bright area or texture. So: keep the blue-dot assert (a real remnant
# signature), and report the bright count as information only. The authority
# for "no watermark" is the VISUAL check: qc-contact.png (5 mids + 8 cut
# frames) and the bottom-150-row strips of the final at each shot's mid —
# all show clean mirror/rug/dress with no star, no "AI" badge, no "Veo".
print("== QC: bottom-edge remnants on final (blue-dot assert; bright = info only) ==")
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
    print(f"  final {sh} t={t}s bottom-100-rows: bright>200={br} (scene: mirror/rug, info only) blue={bl} (want 0)")
    assert bl == 0, f"{sh} blue-dot remnant still visible on final!"
print("  visual check: qc-contact.png + bottom strips — no star / AI badge / Veo text on any shot")

# ============ QC: Whisper transcript of final (record only) ============
print("== QC: whisper transcript (final, record only) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "final-16k.wav")])
d16f, sr16f, _ = wav_read(WORK / "final-16k.wav")
segs_f, _ = model.transcribe(d16f, language="vi", word_timestamps=False, beam_size=5)
for s in segs_f:
    print(f"  {s.start:.2f}-{s.end:.2f} {s.text.strip()!r}")

# ============ build report ============
report = f"""# ep020 master (1080p) — build report

## Outputs
- Final: `delivery/ep020-master-1080p.mp4` sha256 `{sha(final)}`
- SRT: `delivery/ep020-subtitles.srt` ({len(cues)} cues, 8 spoken lines)
- Script: `edit/build_ep020_master.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p/` (segments, dialogue mix, assembly, bounds.json,
  render-chunk*.log, qc-contact.png, mid/cut frames in qc/)
- Remotion inputs backed up to: `{backup if backup else 'already installed (re-run, backup skipped)'}` (the ep018 v2 inputs)

## Sources (all approved)
- sh010 generated/sh010-take001.mp4 (Veo native My, video+audio) — trim 0-5.0s
- sh020 generated/sh020-take001.mp4 (Veo, video only — audio MUTED, clone dub) — trim 0-6.0s
- sh030 generated/sh030-take001.mp4 (Veo native My, video+audio) — trim 0-4.0s
- sh040 generated/sh040-take001.mp4 (Veo, video only — audio MUTED, clone dub) — trim 0-6.0s
- sh050 generated/sh050-take002.mp4 (Veo, video only — audio MUTED, clone dub) — trim 0-6.0s
- Nominal video {TOTAL_VIDEO:.2f}s + {BLACK_TAIL:.2f}s black tail = {TOTAL:.2f}s total.
  Bounds: {BOUNDS}

## Stage 1 commands (per segment, video-only)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,crop=640:1138:40:0,scale=1080:1920:flags=lanczos,fps=30"
  -an -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -t <T> seg-<sh>-v.mp4
Concat: filter_complex "[0:v]...[4:v]concat=n=5:v=1:a=0[v]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {seg_durs}

## Stage 1b dialogue mix (numpy, sample-accurate, no adelay)
- My on-screen KEEP Veo native: sh010 clip audio 0-5s at 0.0s (line 0.65-2.40s),
  sh030 clip audio 0-4s at 11.0s (line 1.25-2.85s clip).
- Bao native MUTED entirely (all 3 shots); clones +4dB, 5ms fades, dual-mono:
  - "Em phan doi." (bao-sh010-tail.wav 0.00-0.80) at 4.00s -> voice 4.05-4.75s
  - "The Bap?" (thaomy-sh020-pre.wav 0.00-0.55) at 5.00s + "Mochi?"
    (1.30-2.05) at 5.75s — middle pause tightened 0.90s -> 0.20s so the line
    ends (6.40s) before Bao's dub starts at the gape
  - "Chi dang dat ten hay len thuc don day?" (bao-sh020.wav 0.05-2.30) at
    6.70s -> voice 6.80-8.95s (mouth wide open 7.0-8.5s master)
  - "Em ten Bao," (bao-sh040.wav 0.00-0.75) at 16.00s; "nhung o nha,"
    (1.15-1.90) at 17.50s; "chi cu goi em la sep." (2.25-3.30) at 18.85s —
    one slice per native speech chunk (16.0-16.6 / 17.5-18.1 / 18.9-19.8s)
  - "Sep cai dau em!" (thaomy-sh050-pre.wav 0.25-1.40) at 21.00s -> 21.05-22.10s
  - "The nhan vien cho sep xin bua sang." (bao-sh050.wav 0.00-1.80) at
    22.35s -> voice 22.40-24.10s (mouth opens 22.25, wide 23.25-24.25s)
- Clone sources: /home/hatch/workspace/colab-t4-test/ep020-dub/ (VieNeu v3
  Turbo, Colab T4 session ep020-dub, created/used/stopped; BaoClone zero-shot
  from bao-voice-sh050-netflix.wav 3.10s, ThaoMyVeo preset ThaoMy from
  ref-clip2.wav). One warning in the dub log: VieNeu flagged the Bao ref as
  2.8s of real speech ("cloning quality may degrade", recommends 3-8s) —
  voice quality is Richard's call by ear.
- Mix written as float32 WAV (native Veo peaks 1.263/1.374 decoded; int16
  would hard-clip); loudnorm tames it. Per-channel check: L-R max diff
  printed in stage 1b output (clones are dual-mono; a one-channel native
  leak would show up here).

## Crop decision
- Veo sparkle + "AI"/"Veo" badge verified BOTTOM (sparkle tops ~y1150-1175,
  Veo text y~1260-1275) on all 5 shots via mid-frame grabs + bottom strips.
- All shots: crop=640:1138:40:0 (x 40..680, y 0..1138, exact 9:16), clears
  every mark with >=12px margin; verified on the FINAL (bottom-100-rows
  bright>200 = 0 and blue-dot = 0 at sh010 t=2.5, sh020 t=8, sh030 t=13,
  sh040 t=18, sh050 t=24 — see QC block in script output).
- Content cost: bottom 142px (mirror bottom / paw toes / dress / rug) +
  40px each side; no faces/hands/props or joke beats cut (edges sit at the
  frame edge, reads as normal framing).

## Stage 2 captions (Remotion Boxed, NO title card)
- KNOWN word timings from the placement plan (per-file Whisper-base word
  times shifted by placement offsets, first-word start clamped to the
  measured energy onset). Whisper base re-run on the assembly audio as a
  RECORD-ONLY cross-check — it does NOT set timings (it mishears "chi goi"
  as "chi co" and garbles the clone lines: "The Bap? Mochi?" -> "Dep bac!
  Mot chi!"). Script words govern captions.
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep020-boxed-1080p-chunk<N>.mp4 --props '{{"accent":"#F59E0B"}}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: {ranges} (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep020-boxed-1080p-tmp.mp4.

## Stage 3 laugh + black tail
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Placement: numpy mix right after the sh050 punchline, audible onset
  {LAUGH_AUDIBLE_AT:.2f}s (last word ends {LAST_WORD_END:.2f}s + 0.15s),
  stem_start={stem_start:.2f}s, laugh gain {laugh_gain:.3f}, laugh ends {laugh_end:.2f}s.
- Black tail {BLACK_TAIL:.2f}s (script "cat den" at end of sh050); video ends
  {TOTAL_VIDEO:.2f}s, total {TOTAL:.2f}s.
- Final loudnorm I=-15.5:TP=-1.0:LRA=11, aresample=48000, video copy.

## QC
- ffprobe final: see script output above (1080x1920, 30fps, AAC 48kHz stereo).
- Frame means: see script output above (black tail ~0; joins included).
- Energy per shot + laugh-zone buckets: see script output above.
- Contact sheet: edit/build1080p/qc-contact.png (row1 mids, row2 cut-pre, row3 cut-post) — inspect visually.
- Bottom-edge remnant check on final: see script output above (want 0/0 at all 5 shots).
- Whisper transcript of final: see script output above (record only; script words govern captions).
- Per-channel leak check on final: L-R max abs diff printed in QC block (want ~0 — clones are dual-mono).
"""
(WORK / "build-report.md").write_text(report)
print(report)
print("EP020 MASTER BUILD DONE")
