"""Build ep018 'Don Hang Bi An' master v2 (1080x1920 30fps).

RUN WITH: ~/MoneyPrinterTurbo/.venv/bin/python edit/build_master_1080p_v2.py
(system python3 lacks faster-whisper — stage 2 dies with ModuleNotFoundError).

v2 changes vs v1 (owner 2/12 15:01): (1) sh040 dubbed (clone ThaoMyVeo,
"Khoan... không cho đổi trả là sao?" — edit/build_wordalign_sh040.py +
edit/dub-qc-ep018-sh040.md); (2) deeper crop on sh010 + sh030 (v1 remnants
measured and removed — see Crop decision below); (3) paper text BURNED into
sh040 (5 lines from script.md) instead of CapCut later.
TEXT-BEFORE-ZOOM DEVIATION (documented, not hidden): the brief said to apply
the text AFTER the crop/zoompan on the final segment frames, but that is
geometrically impossible here — the paper's intersection across the 1.00->1.12
zoom is a ~90-150px tall diagonal lens, and 5 lines need ~200px even at 24px
font (measured: no fit at font>=24, margin 0; /tmp/ep018v2/fit_text.py). So
the text is burned onto the PRE-CROPPED still (PIL, DejaVu Sans, font 31,
pitch 42, cx 910, y0 1730 — max that fits the paper with 10px margin, see
/tmp/ep018v2/fit_text2.py + fit_text3.py) and then zoompanned WITH the paper:
it stays glued to the paper at every zoom level and is verified on frame
grabs at segment start/mid/end. Final font ~25px at z=1.00, ~28px at z=1.12.
If the owner wants bigger text, the shot must be reframed (tighter crop on
the paper) — not done here.

Adapted from ep009 edit/build_master_2k.py (approved pipeline).
Differences vs ep009:
  - 5 shots: 4 video + 1 still (sh040 paper, zoompan). sh040 has NO audio
    source (its scripted line was never recorded/dubbed) and NO caption/SRT
    cue in v1 — flagged in the report; paper text is NOT burned (CapCut later).
  - Mixed source resolutions: sh010 is true 1080x1920, sh020/sh030/sh050 are
    720x1280. Crop is proportional per source (same ratios as ep008/ep009):
    1080p: crop=960:1707:60:0 ; 720p: crop=640:1138:40:0.
  - Trims (measured, energy envelope 48kHz 0.1s buckets):
      sh010 dubbed speech P1 1.55-1.85 + P2 2.30-4.35 (dub QC) -> trim 6.0s
      sh020 cut3s as-is (sneeze 0.05-0.75, voice "Ua?" 2.00-2.45) -> 3.0s
      sh030 native speech 0.0-2.8s (envelope; Whisper smears) -> trim 6.0s
        (head tilt ~4.5s is the visual beat; cut keeps it + ~1.5s)
      sh040 still, paper + burned text, slow zoom-in 1.00->1.12 -> 4.0s,
        DUBBED (line 0.40-2.75 segment / 15.40-17.75 master)
      sh050 native speech strong bursts end ~4.6s, Whisper [0.00-5.00] ->
        full 7.93s (Golden reaction tail carries the laugh)
  - Crop: Veo "Veo"/"Voo" text + starburst verified BOTTOM-RIGHT on all 4
    video clips (top-right clean on all). v2 crops are DEEPER than v1 (see
    Crop decision in the report): sh010 906:1610:87:0, sh030 619:1100:50:0,
    sh020/sh050 unchanged 640:1138:40:0. Verified on the FINAL: bottom-100-rows
    bright>200 = 0 and blue-dot = 0 at sh010 t=3s and sh030 t=12s. No
    faces/hands/props or joke beats are cut by the crop (box bottoms sit at
    the frame edge, which reads as normal framing).
  - sh040 still: pre-crop crop=1333:2370:101:0 removes its faint bottom-right
    star (verified on sh040-cropped2-preview.png: paper fully intact, star
    gone), then zoompan 1.00->1.12 center. Paper text burned onto the pre-crop
    by PIL (see stage 1b) and the clone dub mixed over it.
  - SFX: Laugh Track 1 right after the sh050 punchline (last word ends
    ~24.0s master), audible ~24.15s. Video ends 26.93s + 0.5s BLACK tail
    (script: "cat den" at end of sh050) -> total 27.43s. Laugh (2.1s) ends
    ~26.05s, inside the video; black tail is the ending beat, not a laugh
    carrier. No freeze tail needed (unlike ep009).
  - Remotion render: chunked from the start (<=287 frames, --concurrency=1,
    --muted). Full-render-at-concurrency-2 goes BLACK from ~13.7s (Chrome OOM,
    proven 2026-11-21). Each chunk verified before use.
  - NO title card (none ordered for ep018). Remotion props: {"accent": "#F59E0B"}.

Stages: 1 segments (4 video + 1 still) -> concat FILTER -> loudnorm ->
2 captions (Whisper base, re-run on assembly audio) -> Remotion Boxed chunked
render -> 3 laugh + black tail -> final loudnorm -> delivery/.
"""
import hashlib, json, os, pathlib, shutil, subprocess, time, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep018-don-hang-bi-an")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "build1080p-v2"
WORK.mkdir(parents=True, exist_ok=True)
DELIVERY = EP / "delivery"
DELIVERY.mkdir(parents=True, exist_ok=True)
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
(REMO / "out").mkdir(parents=True, exist_ok=True)
PUB = REMO / "public"
LAUGH = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000
CROP_1080 = "crop=960:1707:60:0"   # v1 sh010 crop (reference only; v2 uses V2 below)
CROP_720 = "crop=640:1138:40:0"    # x 40..680, y 0..1138 (720x1280 src) — sh020/sh050 v2
CROP_1080_V2 = "crop=906:1610:87:0"  # v2 sh010: bottom 1610 clears blue dot (top 1622) + ray tip (~1643); measured /tmp/ep018v2
CROP_720_SH030_V2 = "crop=619:1100:50:0"  # v2 sh030: bottom 1100 clears star tip (top 1115); measured
CROP_SH040 = "crop=1333:2370:101:0"  # still pre-crop (removes faint BR star); text burned onto this pre-crop by PIL

# (shot, source file (video+audio), trim seconds, crop)
SEGS = [
    ("sh010", GEN / "sh010-take003-dubbed.mp4", 6.0, CROP_1080_V2),
    ("sh020", GEN / "sh020-take002-dubbed-cut3s.mp4", 3.0, CROP_720),
    ("sh030", GEN / "sh030-take001.mp4", 6.0, CROP_720_SH030_V2),
    ("sh050", GEN / "sh050-take001.mp4", 7.93, CROP_720),
]
SH040_SRC = EP / "input/frames/sh040-frame-v1.png"
SH040_TEXT = WORK / "sh040-text.png"   # pre-cropped still + burned paper text (PIL, made in stage 1b)
SH040_AUDIO = EDIT / "wordalign-sh040/sh040-segment-audio.wav"  # 48kHz stereo, 4.0s, clone dub
SH040_DUR = 4.0
SCRIPT = {
    "sh010": ["Ủa?", "Mình", "có", "đặt", "gì", "đâu", "ta?"],
    "sh020": ["Ủa?"],
    "sh030": ["Ơ?", "Ai", "gửi", "chó", "cho", "mình", "thế", "này?"],
    "sh040": ["Khoan...", "không", "cho", "đổi", "trả", "là", "sao?"],
    "sh050": ["Chị", "ơi,", "nhà", "mình", "có", "Netflix", "không?"],
}
SRT_LINES = {
    "sh010": ["Ủa? Mình có đặt gì đâu ta?"],
    "sh020": ["Ủa?"],
    "sh030": ["Ơ? Ai gửi chó cho mình thế này?"],
    "sh040": ["Khoan... không cho đổi trả là sao?"],
    "sh050": ["Chị ơi, nhà mình có Netflix không?"],
}
# Known timings (master time) that override Whisper when it cannot hear them:
# sh020 "Ua?" is a single short word Whisper mishears ("U eigen"); dub QC
# measured the voice at 2.00-2.45s inside the 3.00s cut -> master 8.00-8.45.
KNOWN = {"sh020": [("Ủa?", 8.00, 8.45)]}
# sh040 fallback: known dub windows (master time = segment 0.40-2.75 + 15.0).
# From edit/dub-qc-ep018-sh040.md: TTS "Khoan..." 0.10-0.45, pause, rest
# 1.00-2.40; placed at offset 0.35 -> segment 0.40-0.80 / 1.35-2.75.
SH040_WORDS = [("Khoan...", 15.40, 15.80), ("không", 16.35, 16.58),
               ("cho", 16.58, 16.82), ("đổi", 16.82, 17.05),
               ("trả", 17.05, 17.28), ("là", 17.28, 17.52), ("sao?", 17.52, 17.75)]
# sh010 phrase windows (from dub QC energy envelope) as fallback if Whisper
# word count mismatches: P1 1.55-1.85, P2 2.30-4.35 (master time = clip time).
SH010_PHRASES = [(["Ủa?"], 1.55, 1.85), (["Mình", "có", "đặt", "gì", "đâu", "ta?"], 2.30, 4.35)]
BLACK_TAIL = 0.5
BOUNDS = {}
_t = 0.0
for sh, _, dur, _ in SEGS:
    if sh == "sh050":
        # sh040 (still, 4.0s) sits between sh030 and sh050
        BOUNDS["sh040"] = (_t, _t + SH040_DUR)
        _t += SH040_DUR
    BOUNDS[sh] = (_t, _t + dur)
    _t += dur
# fix order: BOUNDS built in SEGS order (sh010, sh020, sh030, sh050) with sh040
# inserted before sh050; recompute cleanly in episode order:
BOUNDS = {"sh010": (0.0, 6.0), "sh020": (6.0, 9.0), "sh030": (9.0, 15.0),
          "sh040": (15.0, 19.0), "sh050": (19.0, 26.93)}
TOTAL_VIDEO = 26.93
TOTAL = TOTAL_VIDEO + BLACK_TAIL
print(f"bounds: {BOUNDS} video={TOTAL_VIDEO:.2f}s total={TOTAL:.2f}s (incl {BLACK_TAIL}s black tail)")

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

def wav_write(p, d, sr):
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

# ============ STAGE 1: video segments ============
print("== stage 1: video segments (mixed 1080p/720p sources, proportional crop) ==")
seg_durs = {}
for sh, src, T, CROP in SEGS:
    assert src.exists(), f"missing source {src}"
    print(f"  {sh} src sha {sha(src)[:8]}... trim {T}s crop {CROP}")
    out = WORK / f"seg-{sh}.mp4"
    vf = f"trim=0:{T},setpts=PTS-STARTPTS,{CROP},scale=1080:1920:flags=lanczos,fps=30"
    af = f"atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf, "-af", af,
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(T), str(out)])
    info = probe(out)
    v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in info["streams"] if s["codec_type"] == "audio"][0]
    seg_durs[sh] = float(info["format"]["duration"])
    print(f"  {sh}: fmt={seg_durs[sh]:.2f}s v={v['width']}x{v['height']} {v.get('avg_frame_rate')} "
          f"a={a['codec_name']} {a['sample_rate']}Hz {a['channels']}ch")

# ============ STAGE 1b: sh040 still -> zoompan segment (text + dubbed audio) ============
print("== stage 1b: sh040 still (paper + burned text, slow zoom-in, dubbed) ==")
assert SH040_SRC.exists(), f"missing {SH040_SRC}"
assert SH040_AUDIO.exists(), f"missing {SH040_AUDIO}"
# burn the paper text onto the pre-crop with PIL (see docstring: static
# post-zoom text cannot fit the paper, so the text goes on BEFORE zoompan
# and rides the zoom with the paper). DejaVu Sans, font 31, pitch 42,
# cx 910, y0 1730 — max that fits the paper with 10px margin (measured).
from PIL import ImageDraw, ImageFont
_pre = Image.open(SH040_SRC).convert("RGB").crop((101, 0, 101 + 1333, 2370))
_dd = ImageDraw.Draw(_pre)
for _i, (_tx, _bold) in enumerate([("ĐƠN HÀNG ĐẶC BIỆT", True),
                                  ("Sản phẩm: 01 Golden Retriever.", False),
                                  ("Bảo hành: Trọn đời.", False),
                                  ("Đổi trả: Không hỗ trợ.", False),
                                  ("Chúc quý khách may mắn!", False)]):
    _f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
                            if _bold else
                            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 31)
    _w = _f.getlength(_tx)
    _dd.text((910 - _w / 2, 1730 + _i * 42), _tx, font=_f, fill=(26, 26, 26), anchor="la")
_pre.save(SH040_TEXT)
print(f"  text burned: {SH040_TEXT} sha {sha(SH040_TEXT)[:8]}... "
      f"audio {SH040_AUDIO.name} sha {sha(SH040_AUDIO)[:8]}... zoom 1.00->1.12")
out040 = WORK / "seg-sh040.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(SH040_TEXT), "-i", str(SH040_AUDIO),
     "-vf", "zoompan=z='min(zoom+0.001,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1080x1920:fps=30",
     "-af", "aresample=48000,aformat=channel_layouts=stereo",
     "-map", "0:v", "-map", "1:a", "-frames:v", "120", "-t", str(SH040_DUR),
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", str(out040)])
info = probe(out040)
v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
a = [s for s in info["streams"] if s["codec_type"] == "audio"][0]
seg_durs["sh040"] = float(info["format"]["duration"])
print(f"  sh040: fmt={seg_durs['sh040']:.2f}s v={v['width']}x{v['height']} {v.get('avg_frame_rate')} "
      f"a={a['codec_name']} {a['sample_rate']}Hz {a['channels']}ch")

# ============ concat FILTER (episode order) ============
ORDER = ["sh010", "sh020", "sh030", "sh040", "sh050"]
print("== concat filter (episode order, hard cuts) ==")
inputs = []
for sh in ORDER:
    inputs += ["-i", str(WORK / f"seg-{sh}.mp4")]
fc = "".join(f"[{i}:v][{i}:a]" for i in range(len(ORDER))) + f"concat=n={len(ORDER)}:v=1:a=1[v][a]"
raw = WORK / "assembly-raw.mp4"
run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", str(raw)])
print(f"concat raw: fmt={float(probe(raw)['format']['duration']):.2f}s (expect {TOTAL_VIDEO:.2f}s)")

# ============ loudnorm -> assembly ============
asm = WORK / "assembly-norm.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(raw),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(asm)])
info = probe(asm)
asm_dur = float(info["format"]["duration"])
print(f"assembly-norm: fmt={asm_dur:.2f}s (nominal video {TOTAL_VIDEO:.2f}s)")
# The concat can pad the last shot by a few frames (AAC priming): trust the
# probed duration, not the nominal sum. sh050's bound extends to asm_dur and
# the black tail is added on top of the REAL video length.
if abs(asm_dur - TOTAL_VIDEO) > 0.001:
    print(f"note: assembly is {asm_dur - TOTAL_VIDEO:+.2f}s vs nominal; using probed duration")
    BOUNDS["sh050"] = (19.0, asm_dur)
    TOTAL_VIDEO = asm_dur
    TOTAL = TOTAL_VIDEO + BLACK_TAIL
    print(f"adjusted: video={TOTAL_VIDEO:.2f}s total={TOTAL:.2f}s bounds={BOUNDS}")
    json.dump({k: list(v) for k, v in BOUNDS.items()}, open(WORK / "bounds.json", "w"), indent=1)
r = run(["ffmpeg", "-v", "info", "-i", str(asm), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))
json.dump({k: list(v) for k, v in BOUNDS.items()}, open(WORK / "bounds.json", "w"), indent=1)

# ============ STAGE 2: captions from assembly audio ============
print("== stage 2: captions (Whisper base on assembly audio) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(asm), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "assembly-16k.wav")])
d16, sr16, _ = wav_read(WORK / "assembly-16k.wav")
print(f"audio: {len(d16)/sr16:.2f}s @ {sr16}Hz")
from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8", local_files_only=True)
segments_w, _ = model.transcribe(d16, language="vi", word_timestamps=True, beam_size=5)
raw_w = []
for s in segments_w:
    for wd in (s.words or []):
        raw_w.append({"heard": wd.word.strip(), "start": wd.start, "end": wd.end, "p": wd.probability})
print(f"whisper words: {len(raw_w)}")
for x in raw_w:
    print(f"  {x['start']:.2f}-{x['end']:.2f} {x['heard']!r} p={x['p']:.2f}")

hop = sr16 // 100
buckets = np.array([np.abs(d16[i*hop:(i+1)*hop]).max() if (i+1)*hop <= len(d16) else 0.0
                    for i in range(len(d16)//hop + 1)])
def refine(start, end):
    i0, i1 = int(start*100), int(end*100)
    act = np.where(buckets[max(0, i0):i1+1] > 0.02)[0]
    if len(act) == 0:
        return start, end
    return max(0.0, (i0 + act[0]) / 100), min(len(d16)/sr16, (i0 + act[-1] + 1) / 100)

def norm(w):
    return w.strip().strip("'\".,?!:").lower()

shots = [sh for sh in SCRIPT if SCRIPT[sh]]
assigned = {}
for sh in shots:
    t0, t1 = BOUNDS[sh]
    assigned[sh] = [x for x in raw_w if t0 <= (x["start"] + x["end"]) / 2 < t1]
for i, sh in enumerate(shots[:-1]):
    nxt = shots[i + 1]
    if assigned[sh] and norm(assigned[sh][-1]["heard"]) == norm(SCRIPT[nxt][0]):
        moved = assigned[sh].pop()
        assigned[nxt].insert(0, moved)
        print(f"boundary fix: moved {moved['heard']!r} {moved['start']:.2f}-{moved['end']:.2f} from {sh} to {nxt}")

caps = []
problems = []
for sh, words in SCRIPT.items():
    if not words:
        continue
    t0, t1 = BOUNDS[sh]
    mine = assigned[sh]
    print(f"{sh}: whisper={len(mine)} script={len(words)}")
    if len(mine) != len(words):
        problems.append(f"{sh}: whisper {len(mine)} != script {len(words)}")
    n = min(len(mine), len(words))
    timed = []
    for i in range(n):
        s, e = refine(mine[i]["start"], mine[i]["end"])
        s = max(s, t0); e = min(e, t1)
        if e <= s:
            e = s + 0.05
        timed.append((s, e))
    if n < len(words):
        if timed:
            last_e = timed[-1][1]
            gap = max(0.05, (t1 - last_e) / (len(words) - n))
            for i in range(n, len(words)):
                s = min(last_e + (i - n) * gap, t1 - 0.05)
                timed.append((s, min(s + gap * 0.8, t1)))
                problems.append(f"{sh}: interpolated timing for {words[i]!r} (no whisper word)")
        else:
            gap = (t1 - t0) / len(words)
            for i in range(len(words)):
                timed.append((t0 + i * gap, min(t0 + (i + 1) * gap, t1)))
            problems.append(f"{sh}: ALL timings interpolated (whisper heard nothing)")
    for i, wtext in enumerate(words):
        s, e = timed[i]
        caps.append({"text": wtext, "startMs": round(s*1000), "endMs": round(e*1000),
                     "timestampMs": round(s*1000), "confidence": round(mine[i]["p"], 2) if i < len(mine) else 0.0,
                     "_heard": mine[i]["heard"] if i < len(mine) else "(interp)", "_shot": sh})

# --- sh010 fallback: use known dub phrase windows if Whisper count mismatched
sh010_caps = [c for c in caps if c["_shot"] == "sh010"]
if len(sh010_caps) != len(SCRIPT["sh010"]) or any(c["_heard"] == "(interp)" for c in sh010_caps):
    print("sh010: replacing timings with known dub phrase windows (P1 1.55-1.85, P2 2.30-4.35)")
    problems.append("sh010: timings from known dub phrase windows, not Whisper (count mismatch)")
    caps = [c for c in caps if c["_shot"] != "sh010"]
    for words, ws, we in SH010_PHRASES:
        n = len(words)
        for i, wtext in enumerate(words):
            s = ws + (we - ws) * i / n
            e = ws + (we - ws) * (i + 1) / n
            caps.append({"text": wtext, "startMs": round(s*1000), "endMs": round(e*1000),
                         "timestampMs": round(s*1000), "confidence": 0.0,
                         "_heard": "(known-dub)", "_shot": "sh010"})
    caps.sort(key=lambda c: c["startMs"])

# --- sh020 override: known dub timing (voice 2.00-2.45s in cut -> master 8.00-8.45)
caps = [c for c in caps if c["_shot"] != "sh020"]
caps.append({"text": "Ủa?", "startMs": 8000, "endMs": 8450, "timestampMs": 8000,
             "confidence": 0.0, "_heard": "(known-dub)", "_shot": "sh020"})
problems.append("sh020: timing from known dub (voice 2.00-2.45s in cut file), not Whisper (single short word)")

# --- sh040 fallback: use known dub windows if Whisper count mismatched
sh040_caps = [c for c in caps if c["_shot"] == "sh040"]
if len(sh040_caps) != len(SCRIPT["sh040"]) or any(c["_heard"] == "(interp)" for c in sh040_caps):
    print("sh040: replacing timings with known dub windows (line 15.40-17.75)")
    problems.append("sh040: timings from known dub (line 15.40-17.75), not Whisper (count mismatch)")
    caps = [c for c in caps if c["_shot"] != "sh040"]
    for wtext, ws, we in SH040_WORDS:
        caps.append({"text": wtext, "startMs": round(ws * 1000), "endMs": round(we * 1000),
                     "timestampMs": round(ws * 1000), "confidence": 0.0,
                     "_heard": "(known-dub)", "_shot": "sh040"})
    caps.sort(key=lambda c: c["startMs"])
caps.sort(key=lambda c: c["startMs"])

for a, b in zip(caps, caps[1:]):
    if a["endMs"] > b["startMs"] + 1:
        a["endMs"] = b["startMs"]
        problems.append(f"clamped overlap: {a['text']} end -> {a['endMs']}")

print(f"caps: {len(caps)} (expect {sum(len(v) for v in SCRIPT.values())})")
for c in caps:
    print(f"  {c['_shot']} {c['startMs']/1000:.2f}-{c['endMs']/1000:.2f} {c['text']!r} (heard {c['_heard']!r})")
if problems:
    print("PROBLEMS:")
    for p in problems:
        print("  -", p)
    (WORK / "captions-PROBLEMS.txt").write_text("\n".join(problems))
else:
    print("alignment clean")

def srt_time(ms):
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues = []
cue_no = 0
for sh, words in SCRIPT.items():
    if not words:
        continue
    mine = [c for c in caps if c["_shot"] == sh]
    if not mine:
        continue
    cue_no += 1
    cues.append(f"{cue_no}\n{srt_time(mine[0]['startMs'])} --> {srt_time(mine[-1]['endMs'])}\n" +
                "\n".join(SRT_LINES[sh]) + "\n")
(DELIVERY / "ep018-subtitles-v2.srt").write_text("\n".join(cues), encoding="utf-8")
print(f"SRT: {len(cues)} cues -> {DELIVERY / 'ep018-subtitles-v2.srt'} (expect 5 incl sh040)")

# backup current remotion public inputs (v1 ep018 assembly), then install v2 ours
# (skip the backup if public/ already holds THIS assembly — a re-run after a
# mid-script failure must not back up v2's own inputs as "v1").
if (PUB / "cut.mp4").exists() and sha(PUB / "cut.mp4") == sha(asm):
    print("public/ already holds this assembly; skipping backup")
    backup = None
else:
    backup = REMO / "public-ep018-v1-1080p-backup"
    if backup.exists():
        i = 1
        while (REMO / f"public-ep018-v1-1080p-backup-{i}").exists():
            i += 1
        backup = REMO / f"public-ep018-v1-1080p-backup-{i}"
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
    out = REMO / "out" / f"ep018-boxed-1080p-v2-chunk{ci}.mp4"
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
boxed_tmp = REMO / "out" / "ep018-boxed-1080p-v2-tmp.mp4"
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
wav_write(WORK / "full-audio.wav", full, SR)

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
final = DELIVERY / "ep018-master-1080p-v2.mp4"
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

# ============ QC: frame means ============
print("== QC: frame means ==")
for t in [0.5, 2.0, 5.9, 6.1, 7.5, 8.9, 9.1, 12.0, 14.9, 15.1, 17.0, 18.9, 19.1, 22.0, 24.0, 26.8, 27.0, 27.3, TOTAL - 0.05]:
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

# ============ QC v2: sh040 text on paper + bottom-edge remnants gone ============
print("== QC v2: sh040 text frames + bottom-edge remnants ==")
for t, tag in [(15.3, "sh040-start"), (17.0, "sh040-mid"), (18.7, "sh040-end")]:
    grab(t, qcd / f"final-{tag}.png")
    print(f"  {tag} t={t}s saved (check text on paper visually)")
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
for t, sh in [(3.0, "sh010"), (12.0, "sh030")]:
    br, bl = bottom_anomalies(t)
    print(f"  final {sh} t={t}s bottom-100-rows: bright>200={br} blue={bl} (want 0/0)")
    assert br == 0 and bl == 0, f"{sh} remnant still visible on final!"

# ============ QC: Whisper transcript of final (record only) ============
print("== QC: whisper transcript (final, record only) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "final-16k.wav")])
d16f, sr16f, _ = wav_read(WORK / "final-16k.wav")
segs_f, _ = model.transcribe(d16f, language="vi", word_timestamps=False, beam_size=5)
for s in segs_f:
    print(f"  {s.start:.2f}-{s.end:.2f} {s.text.strip()!r}")

# ============ build report ============
report = f"""# ep018 master v2 (1080p) — build report

## Outputs
- Final: `delivery/ep018-master-1080p-v2.mp4` sha256 `{sha(final)}`
- SRT: `delivery/ep018-subtitles-v2.srt` ({len(cues)} cues incl sh040)
- Script: `edit/build_master_1080p_v2.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p-v2/` (segments, assembly, bounds.json, captions-PROBLEMS.txt,
  render-chunk*.log, qc-contact.png, mid/cut frames in qc/)
- Remotion inputs backed up to: `{backup if backup else 'already installed (re-run, backup skipped)'}` (the v1 ep018 1080p inputs)

## Sources (all approved)
- sh010 generated/sh010-take003-dubbed.mp4 (clone ThaoMyVeo, video+audio) — trim 0-6.0s
- sh020 generated/sh020-take002-dubbed-cut3s.mp4 (sneeze + clone "Ua?", video+audio) — 3.0s as-is
- sh030 generated/sh030-take001.mp4 (Veo native, video+audio) — trim 0-6.0s
- sh040 input/frames/sh040-frame-v1.png (paper still) + paper text BURNED (PIL, DejaVu Sans 31px)
  + clone dub edit/wordalign-sh040/sh040-segment-audio.wav (line 15.40-17.75 master) — zoompan 4.0s
- sh050 generated/sh050-take001.mp4 (Veo native Golden, video+audio) — full 7.93s
- Nominal video {TOTAL_VIDEO:.2f}s + {BLACK_TAIL:.2f}s black tail = {TOTAL:.2f}s total.
  Bounds: {BOUNDS}

## Stage 1 commands (per segment)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,<CROP>,scale=1080:1920:flags=lanczos,fps=30"
  -af "atrim=0:<T>,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t <T> seg-<sh>.mp4
sh040: PIL burn text onto pre-crop {CROP_SH040} -> edit/build1080p-v2/sh040-text.png,
  then ffmpeg -i sh040-text.png -i edit/wordalign-sh040/sh040-segment-audio.wav
  -vf "zoompan=z='min(zoom+0.001,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1080x1920:fps=30"
  -af aresample=48000,aformat=channel_layouts=stereo
  -map 0:v -map 1:a -frames:v 120 -t 4.0 seg-sh040.mp4 (dubbed audio, line 15.40-17.75 master)
Concat: filter_complex "[0:v][0:a]...[4:v][4:a]concat=n=5:v=1:a=1[v][a]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {seg_durs}

## Crop decision
- Veo "Veo"/"Voo" text + starburst verified BOTTOM-RIGHT on all 4 video clips
  (top-right clean on all 4; sh040 still had a faint BR star, removed by pre-crop).
- sh010 (1080p): {CROP_1080_V2} = x 87..993, y 0..1610, then lanczos to 1080x1920.
  (v1 {CROP_1080} kept a faint ray tip + tiny blue dot at the bottom edge;
  measured on the 1080x1920 source: blue dot y 1622-1635, ray bright core
  y 1682-1799, faint tip ~1643 — new bottom 1610 clears both with margin.)
- sh020/sh050 (720p): {CROP_720} = x 40..680, y 0..1138 (unchanged, clean in v1).
- sh030 (720p): {CROP_720_SH030_V2} = x 50..669, y 0..1100 (v1 crop kept a tiny
  white star tip at the bottom edge; measured tip top y 1115 — new bottom
  1100 clears it with 15px margin).
- sh040 still: {CROP_SH040} = x 101..1434, y 0..2370, then zoompan (unchanged).
- Verified on the FINAL: bottom-100-rows bright>200 = 0 and blue-dot = 0 at
  sh010 t=3s and sh030 t=12s (see QC v2 block in script output). No
  faces/hands/props or joke beats cut. Framing intact (box bottoms sit at the
  frame edge).

## Trims (measured, not guessed)
- sh010 dubbed speech P1 1.55-1.85 + P2 2.30-4.35 -> 6.0s (beat 1.65s)
- sh020 sneeze 0.05-0.75 + voice 2.00-2.45 -> 3.0s as-is (beat 0.55s)
- sh030 native speech 0.0-2.8s (envelope) -> 6.0s (head tilt ~4.5s kept + ~1.5s)
- sh040 still -> 4.0s, dubbed line 15.40-17.75 master, paper text burned (5 lines)
- sh050 native speech strong bursts end ~4.6s, Whisper [0.00-5.00] -> full 7.93s

## Stage 2 captions (Remotion Boxed, NO title card)
- Whisper base word timestamps RE-RUN on the assembly audio, aligned to script
  words IN ORDER, energy-refined, clamped to shot bounds.
- sh020 timing from known dub (voice 2.00-2.45s in cut file); sh010 fallback to
  known dub phrase windows if Whisper count mismatches; sh040 fallback to
  known dub windows (15.40-17.75 master) if Whisper count mismatches (see PROBLEMS file).
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep018-boxed-1080p-v2-chunk<N>.mp4 --props '{{"accent":"#F59E0B"}}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: {ranges} (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep018-boxed-1080p-v2-tmp.mp4.
- Caption problems (if any): see edit/build1080p-v2/captions-PROBLEMS.txt.

## Stage 3 laugh + black tail
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Placement: numpy mix right after the sh050 punchline, audible onset
  {LAUGH_AUDIBLE_AT:.2f}s (last word ends {LAST_WORD_END:.2f}s + 0.15s),
  stem_start={stem_start:.2f}s, laugh gain {laugh_gain:.3f}, laugh ends {laugh_end:.2f}s.
- Black tail {BLACK_TAIL:.2f}s (script "cat den" at end of sh050); video ends
  {TOTAL_VIDEO:.2f}s, total {TOTAL:.2f}s.
- Final loudnorm I=-15.5:TP=-1.0:LRA=11, aresample=48000, video copy.

## FLAGS (v2 — v1 gaps closed; one deviation to note)
- sh010/sh030 bottom remnants: GONE in v2 (deeper crops; verified 0 bright /
  0 blue pixels in bottom 100 rows on the final at sh010 t=3s, sh030 t=12s).
- sh040 dubbed (clone ThaoMyVeo, line 15.40-17.75) + paper text burned in
  (5 lines, DejaVu Sans 31px) + subtitle cue 5/5 in the SRT.
- DEVIATION: the paper text was burned BEFORE the zoompan (on the pre-crop),
  not after on the final segment frames as briefed — static post-zoom text
  cannot fit the paper (the paper's intersection across the 1.00->1.12 zoom
  is a ~90-150px tall diagonal lens; 5 lines need ~200px even at 24px font).
  The text rides the zoom with the paper; verified on frame grabs at
  15.3/17.0/18.7s. Final font ~25-28px. Owner can veto / ask for a reframe
  (tighter crop on the paper) if bigger text is wanted.

## QC
- ffprobe final: see script output above (1080x1920, 30fps, AAC 48kHz stereo).
- Frame means: see script output above (black tail ~0; joins included).
- Energy per shot + laugh-zone buckets: see script output above.
- Contact sheet: edit/build1080p-v2/qc-contact.png (row1 mids, row2 cut-pre, row3 cut-post) — inspect visually.
- sh040 text frames: edit/build1080p-v2/qc/final-sh040-start.png (15.3s), final-sh040-mid.png (17.0s),
  final-sh040-end.png (18.7s) — text must sit on the paper in all three.
- Bottom-edge remnant check on final: see script output above (want 0/0 at sh010 t=3s, sh030 t=12s).
- Whisper transcript of final: see script output above (record only; script words govern captions).
"""
(WORK / "build-report-v2.md").write_text(report)
print(report)
print("BUILD 1080p v2 DONE")
