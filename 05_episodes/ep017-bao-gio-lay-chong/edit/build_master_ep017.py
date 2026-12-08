"""Build ep017 'Bao Gio Lay Chong' master 1080p (1080x1920 30fps).

Richard 30/11 14:40: "ok do" (chot mat sh020 take002 + ca 4 ban long) roi "ghep lai di".
  sh010 generated/sh010-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 6.43s (da cat 1.5s duoi theo lenh 09:05)
  sh020 generated/sh020-take002-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 6.3s
  sh030 generated/sh030-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 6.65s
  sh040 generated/sh040-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 5.60s
    (Richard 30/11 15:16 "cat duoi di cho tu nhien": cat duoi im lang sau laugh track)
No end card, no title card (script.md khong goi; Richard chua lenh).

All 4 shots dubbed clone ThaoMy (native MUTE han, khong ducking):
  sh010 09:05 lenh long; sh020 take002 14:30; sh030+sh040 14:30. Richard duyet ca 4 ban long 14:40.

Adapted from ep016 edit/build_master_ep016.py. Differences vs ep016:
  - Sources 720p (crop 594:1056:63:0 — do pixel tren ca 4 file 720p), total 27.31s nominal.
  - One SPLIT (sh030): Whisper base (khong prompt) tren assembly gop "thoi a" thanh
    1 tu "thuea." (17.76-18.24s) — split thanh 2 tu, span chia doi; neu khong thi
    leading-grunt fix chen nham "Da" va 14 tu sh030 lech 1 vi tri. Sau split,
    Whisper nghe du khung so tu script (sh010 12, sh020 12, sh030 14, sh040 10) —
    chi lech dong am he thong cua Whisper tren giong clone, xu ly bang positional
    alignment (khong re-time).
  - sh040 trim 5.60s (Richard 30/11 15:16 "cat duoi di cho tu nhien"): thoai het
    3.15s shot (~22.55s master), Laugh Track 1 ket ~24.54s, master moi ~24.98s
    (19.38 + 5.60) — ket ~0.44s sau laugh, chi cat phan im lang chet sau do.
  - Laugh assert: laugh file ket ~0.44s truoc het video (duoi sh040 da cat).

Trims (measured 30/11, Whisper base + 48kHz energy envelope tren file long):
  sh010 dubbed speech 1.64-2.40, 3.50-4.85, 5.70-6.40 -> 6.43s (file da cat san)
  sh020 dubbed speech 1.15-5.20 -> trim 6.3s (speech end + 1.1s beat; tail mat nham, cuoi nhe)
  sh030 dubbed speech 0.64-1.65, 2.24-4.19, 4.80-5.54 -> trim 6.65s (speech end + 1.11s beat; tail cuoi mim moi)
  sh040 dubbed speech 0.35-3.15 -> trim 5.60s (Richard 30/11 15:16 cat duoi;
    thoai het ~22.55s master, laugh ket ~24.54s, master ket ~24.98s)

Crop (do pixel tren ca 4 file 720p o nhieu moc thoi gian, 2fps scan + xem frame):
  - "Veo" text: y~1255-1275, x~680-715, ca 4 shot.
  - "AI" pill: chi sh020, y~1215-1260, x~640-700.
  - Gemini star: sh030 sang nhat, dinh y~1120 (x~565-629, tren tay ao, pulse theo thoi gian);
    sh020 dinh y~1150 (x~560-620, tren toc/gay); sh040 dinh y~1150 (x~490-560, tren guong tay).
    sh010 khong thay sao ro trong video (chi "Veo").
  - Crop crop=594:1056:63:0 = x 63..657, y 0..1056, sau do lanczos ve 1080x1920
    (scale x1.818, 9:16 chinh xac 594/1056=0.5625). Margin 64px tren dinh sao cao nhat (1120).
    Mot crop thong nhat cho ca 4 shot de framing/scale khop nhau qua hard cut.
    Mat/tay/dao cu/cu cuoi giu nguyen; chi mat: 63px hai ben + 224px day
    (sofa/san, vay duoi, guong tay sh040 — dinh guong y~1060 nam duoi vung cat).
    Corner check + star-check saved per segment (edit/build1080p/corner-*.png).

Stages: 1 segments -> concat FILTER -> loudnorm -> 2 captions (Whisper base,
re-run on the assembly audio) -> Remotion Boxed chunked render (no title) -> 3
laugh (numpy mix, NO adelay) -> final loudnorm -> delivery/ -> QC.
"""
import hashlib, json, os, pathlib, shutil, subprocess, time, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep017-bao-gio-lay-chong")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "build1080p"
WORK.mkdir(parents=True, exist_ok=True)
DELIVERY = EP / "delivery"
DELIVERY.mkdir(parents=True, exist_ok=True)
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
LAUGH = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000
CROP = "crop=594:1056:63:0"   # x 63..657, y 0..1056; Veo text + AI pill + Gemini star below y1056

SEGS = [
    ("sh010", GEN / "sh010-take001-dubbed.mp4", 6.43, CROP),
    ("sh020", GEN / "sh020-take002-dubbed.mp4", 6.30, CROP),
    ("sh030", GEN / "sh030-take001-dubbed.mp4", 6.65, CROP),
    ("sh040", GEN / "sh040-take001-dubbed.mp4", 5.60, CROP),
]
SCRIPT = {
    "sh010": ["Tết", "này", "về,", "cô", "Hai", "chắc", "chắn", "hỏi:",
              "Bao", "giờ", "lấy", "chồng?"],
    "sh020": ["Dạ", "chưa", "cô,", "con", "đang", "ế", "nhưng", "ế",
              "có", "chọn", "lọc", "ạ."],
    "sh030": ["Dạ", "con", "không", "kén,", "con", "chỉ", "cần", "anh",
              "ấy", "giàu,", "đẹp,", "ngoan", "thôi", "ạ."],
    "sh040": ["Thôi,", "năm", "nay", "con", "về", "quê", "ăn", "Tết",
              "với", "mẹ."],
}
SRT_CUES = {
    "sh010": [(0, 11, "Tết này về, cô Hai chắc chắn hỏi: Bao giờ lấy chồng?")],
    "sh020": [(0, 11, "Dạ chưa cô, con đang ế nhưng ế có chọn lọc ạ.")],
    "sh030": [(0, 13, "Dạ con không kén, con chỉ cần anh ấy giàu, đẹp, ngoan thôi ạ.")],
    "sh040": [(0, 9, "Thôi, năm nay con về quê ăn Tết với mẹ.")],
}
MERGES = {}
# sh030: Whisper (khong prompt) gop "thoi a" thanh 1 tu "thuea." (17.76-18.24s)
# -> split thanh 2 tu; neu khong split, leading-grunt fix se chen nham "Da" dau cau
# va toan bo 14 tu sh030 lech 1 vi tri (moi tu nhan timing cua tu sau no).
# Bang chung: Whisper co prompt tren file long sh030 nghe du 14/14 tu, "thoi a" o cuoi
# (speech window 4.80-5.54s shot = 17.53-18.27s master; "thuea" dai 0.48s = 2 am tiet).
SPLITS = {"sh030": [(("thuêa",), ("thôi", "ạ"))]}
BOUNDS = {}
_t = 0.0
for sh, _, dur, _ in SEGS:
    BOUNDS[sh] = (_t, _t + dur)
    _t += dur
TOTAL = _t
print(f"bounds: {BOUNDS} total={TOTAL:.2f}s", flush=True)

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

# ============ STAGE 1: segments ============
print("== stage 1: segments (1080x1920 30fps) ==", flush=True)
seg_durs = {}
for sh, src, T, crop in SEGS:
    assert src.exists(), f"missing source {src}"
    print(f"  {sh} src sha {sha(src)[:8]}... crop={crop}", flush=True)
    out = WORK / f"seg-{sh}.mp4"
    vf = f"trim=0:{T},setpts=PTS-STARTPTS,{crop},scale=1080:1920:flags=lanczos,fps=30"
    af = f"atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", vf, "-af", af,
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-t", str(T), str(out)])
    info = probe(out)
    v = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    a = [s for s in info["streams"] if s["codec_type"] == "audio"][0]
    seg_durs[sh] = float(info["format"]["duration"])
    print(f"  {sh}: fmt={seg_durs[sh]:.2f}s v={v['width']}x{v['height']} {v.get('avg_frame_rate')} "
          f"a={a['codec_name']} {a['sample_rate']}Hz {a['channels']}ch", flush=True)
    # verify the Veo icon / AI badge / Gemini star is gone from the cropped segment:
    # bottom-right corner of the cropped frame (y 1620..1920 in 1080p = y 890..1056 source)
    cc = WORK / f"corner-{sh}.png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", "2.5", "-i", str(out),
         "-vf", "crop=400:300:680:1620", "-frames:v", "1", str(cc)])
    print(f"  {sh}: cropped corner saved -> {cc} (check: no 'Veo' text / AI pill / star)", flush=True)

# ============ concat FILTER ============
ALL = [sh for sh, _, _, _ in SEGS]
inputs = []
for sh in ALL:
    inputs += ["-i", str(WORK / f"seg-{sh}.mp4")]
fc = "".join(f"[{i}:v][{i}:a]" for i in range(len(ALL))) + f"concat=n={len(ALL)}:v=1:a=1[v][a]"
raw = WORK / "assembly-raw.mp4"
run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", str(raw)])
print(f"concat raw: fmt={float(probe(raw)['format']['duration']):.2f}s", flush=True)

# ============ loudnorm -> assembly ============
asm = WORK / "assembly-norm.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(raw),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(asm)])
info = probe(asm)
asm_dur = float(info["format"]["duration"])
print(f"assembly-norm: fmt={asm_dur:.2f}s (expect {TOTAL:.2f}s)", flush=True)
r = run(["ffmpeg", "-v", "info", "-i", str(asm), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "), flush=True)
json.dump({k: list(v) for k, v in BOUNDS.items()}, open(WORK / "bounds.json", "w"), indent=1)

# ============ STAGE 2: captions from assembly audio ============
print("== stage 2: captions (Whisper base on assembly audio) ==", flush=True)
run(["ffmpeg", "-v", "error", "-y", "-i", str(asm), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "assembly-16k.wav")])
d16, sr16, _ = wav_read(WORK / "assembly-16k.wav")
print(f"audio: {len(d16)/sr16:.2f}s @ {sr16}Hz", flush=True)
from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8", local_files_only=True)
segments_w, _ = model.transcribe(d16, language="vi", word_timestamps=True, beam_size=5)
raw_w = []
for s in segments_w:
    for wd in (s.words or []):
        raw_w.append({"heard": wd.word.strip(), "start": wd.start, "end": wd.end, "p": wd.probability})
print(f"whisper words: {len(raw_w)}", flush=True)
for x in raw_w:
    print(f"  {x['start']:.2f}-{x['end']:.2f} {x['heard']!r} p={x['p']:.2f}", flush=True)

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

shots = [sh for sh, _ in SCRIPT.items() if SCRIPT[sh]]
assigned = {}
for sh in shots:
    t0, t1 = BOUNDS[sh]
    assigned[sh] = [x for x in raw_w if t0 <= (x["start"] + x["end"]) / 2 < t1]
# Drop low-confidence hallucinations (ep013: real words here all score >= 0.10).
for sh in shots:
    kept, dropped = [], []
    for x in assigned[sh]:
        (kept if x["p"] >= 0.10 else dropped).append(x)
    for x in dropped:
        print(f"drop hallucination: {sh} {x['heard']!r} {x['start']:.2f}-{x['end']:.2f} p={x['p']:.2f}", flush=True)
    assigned[sh] = kept
# Merge split words (1 script word heard as several): match by heard text.
for sh in shots:
    for seq, _target in MERGES.get(sh, []):
        words = assigned[sh]
        for i in range(len(words) - len(seq) + 1):
            if tuple(norm(words[i + j]["heard"]) for j in range(len(seq))) == seq:
                merged = {"heard": " ".join(words[i + j]["heard"] for j in range(len(seq))),
                          "start": words[i]["start"], "end": words[i + len(seq) - 1]["end"],
                          "p": min(words[i + j]["p"] for j in range(len(seq)))}
                assigned[sh] = words[:i] + [merged] + words[i + len(seq):]
                print(f"merge: {sh} {seq} -> {merged['heard']!r} {merged['start']:.2f}-{merged['end']:.2f}", flush=True)
                break
        else:
            print(f"MERGE NOT FOUND: {sh} {seq} (heard: {[norm(x['heard']) for x in words]})", flush=True)
# Split (1 whisper word heard as 2 script words): duplicate the entry, SPLIT
# the timing span in halves so each script word gets a real (non-zero) window.
for sh, splits in SPLITS.items():
    words = assigned[sh]
    for seq, pair in splits:
        for i in range(len(words) - len(seq) + 1):
            if tuple(norm(words[i + j]["heard"]) for j in range(len(seq))) == seq:
                w = words[i]
                mid = (w["start"] + w["end"]) / 2
                w1 = dict(w); w1["end"] = mid
                w2 = dict(w); w2["start"] = mid
                assigned[sh] = words[:i] + [w1, w2] + words[i + len(seq):]
                print(f"split: {sh} {seq} -> {pair} {w1['start']:.2f}-{w1['end']:.2f} / "
                      f"{w2['start']:.2f}-{w2['end']:.2f}", flush=True)
                break
        else:
            print(f"SPLIT NOT FOUND: {sh} {seq} (heard: {[norm(x['heard']) for x in words]})", flush=True)
# Leading-grunt fix (ep013): exactly one word short AND the first heard word
# starts >0.15s after the shot start -> insert the script's first word there.
for sh in shots:
    mine, words = assigned[sh], SCRIPT[sh]
    t0, _ = BOUNDS[sh]
    if len(mine) == len(words) - 1 and mine and mine[0]["start"] - t0 > 0.15:
        grunt = {"heard": "(leading)", "start": t0, "end": mine[0]["start"], "p": 0.0}
        assigned[sh] = [grunt] + mine
        print(f"leading fix: {sh} inserted {words[0]!r} {t0:.2f}-{mine[0]['start']:.2f} "
              f"(heard starts {mine[0]['start']:.2f}s, {mine[0]['start'] - t0:.2f}s after shot start)", flush=True)
for i, sh in enumerate(shots[:-1]):
    nxt = shots[i + 1]
    if assigned[sh] and norm(assigned[sh][-1]["heard"]) == norm(SCRIPT[nxt][0]):
        moved = assigned[sh].pop()
        assigned[nxt].insert(0, moved)
        print(f"boundary fix: moved {moved['heard']!r} {moved['start']:.2f}-{moved['end']:.2f} from {sh} to {nxt}", flush=True)

problems = []
caps = []
for sh, words in SCRIPT.items():
    if not words:
        continue
    t0, t1 = BOUNDS[sh]
    mine = assigned[sh]
    print(f"{sh}: whisper={len(mine)} script={len(words)}", flush=True)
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
            for i in range(n, len(words)):
                s = min(last_e + (i - n) * 0.3, t1 - 0.05)
                timed.append((s, min(s + 0.25, t1)))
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

for a, b in zip(caps, caps[1:]):
    if a["endMs"] > b["startMs"] + 1:
        a["endMs"] = b["startMs"]
        problems.append(f"clamped overlap: {a['text']} end -> {a['endMs']}")

print(f"caps: {len(caps)} (expect {sum(len(v) for v in SCRIPT.values())})", flush=True)
for c in caps:
    print(f"  {c['_shot']} {c['startMs']/1000:.2f}-{c['endMs']/1000:.2f} {c['text']!r} (heard {c['_heard']!r})", flush=True)
if problems:
    print("PROBLEMS:", flush=True)
    for p in problems:
        print("  -", p, flush=True)
    (WORK / "captions-PROBLEMS.txt").write_text("\n".join(problems))
else:
    print("alignment clean", flush=True)
fatal = [p for p in problems if "!=" in p or "interpolated" in p]
if fatal:
    print("FATAL alignment mismatch — STOP before Remotion render", flush=True)
    raise SystemExit(1)

def srt_time(ms):
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues = []
ci = 1
for sh, sentences in SRT_CUES.items():
    mine = [c for c in caps if c["_shot"] == sh]
    for (wi0, wi1, text) in sentences:
        w0, w1 = mine[wi0], mine[wi1]
        cues.append(f"{ci}\n{srt_time(w0['startMs'])} --> {srt_time(w1['endMs'])}\n{text}\n")
        ci += 1
(DELIVERY / "ep017-subtitles.srt").write_text("\n".join(cues), encoding="utf-8")
print(f"SRT: {len(cues)} cues -> {DELIVERY / 'ep017-subtitles.srt'}", flush=True)

# backup current remotion public inputs (ep016 1080p), then install ep017 1080p ours
backup = REMO / "public-ep016-1080p-backup"
if backup.exists():
    i = 1
    while (REMO / f"public-ep016-1080p-backup-{i}").exists():
        i += 1
    backup = REMO / f"public-ep016-1080p-backup-{i}"
backup.mkdir(exist_ok=True)
for f in ["captions.json", "cut.mp4", "meta.json"]:
    if (PUB / f).exists():
        shutil.copy2(PUB / f, backup / f)
print(f"backed up previous remotion inputs to {backup}", flush=True)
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
print("meta:", meta, flush=True)
print("CAPTIONS DONE", flush=True)

# ============ REMOTION BOXED (NO title card), CHUNKED RENDER ============
print("== remotion boxed render (chunked, concurrency=1, muted) ==", flush=True)
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"
assert pathlib.Path(BROWSER).exists(), "chrome-headless-shell 131 missing"
total_frames = max(1, round(dur * meta["fps"]))
print(f"total frames: {total_frames} (dur {dur:.2f}s @ {meta['fps']}fps)", flush=True)
CHUNK = 287
ranges = []
s = 0
while s < total_frames:
    e = min(s + CHUNK - 1, total_frames - 1)
    ranges.append((s, e))
    s = e + 1
print(f"chunks: {ranges}", flush=True)
chunk_files = []
for ci, (f0, f1) in enumerate(ranges):
    out = REMO / "out" / f"ep017-boxed-1080p-chunk{ci}.mp4"
    out.unlink(missing_ok=True)
    t0 = time.time()
    r = run(["npx", "remotion", "render", "Boxed", str(out),
             "--props", json.dumps({"accent": "#F59E0B"}),
             "--browser-executable", BROWSER, "--concurrency=1", "--crf=18",
             "--frames", f"{f0}-{f1}", "--muted"],
            check=False, cwd=str(REMO))
    (WORK / f"render-chunk{ci}.log").write_text(r.stdout + "\n---STDERR---\n" + r.stderr)
    print(f"chunk {ci} frames {f0}-{f1}: exit={r.returncode} wall={time.time()-t0:.0f}s", flush=True)
    if r.returncode != 0:
        print("CHUNK RENDER FAILED, last 3000 chars:")
        print((r.stdout + r.stderr)[-3000:])
        raise SystemExit(1)
    assert out.exists() and out.stat().st_size > 500_000, f"chunk {ci} output missing/too small"
    cinfo = probe(out)
    cdur = float(cinfo["format"]["duration"])
    expect = (f1 - f0 + 1) / meta["fps"]
    print(f"  chunk {ci}: size={out.stat().st_size} dur={cdur:.2f}s (expect {expect:.2f}s)", flush=True)
    assert abs(cdur - expect) < 0.3, f"chunk {ci} duration {cdur} != {expect}"
    mid_t = ((f1 - f0) / 2) / meta["fps"]
    m = frame_mean(out, mid_t)
    print(f"  chunk {ci} mean frame @ {mid_t:.2f}s: {m:.1f}", flush=True)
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
print(f"boxed video-only: fmt={float(probe(boxed_video)['format']['duration']):.2f}s", flush=True)
boxed_tmp = REMO / "out" / "ep017-boxed-1080p-tmp.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_video), "-i", str(asm),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", str(boxed_tmp)])
binfo = probe(boxed_tmp)
bvdur = float([s for s in binfo["streams"] if s["codec_type"] == "video"][0]["duration"])
print(f"boxed tmp: {boxed_tmp} size={boxed_tmp.stat().st_size} vdur={bvdur:.2f}s (expect {dur:.2f}s)", flush=True)
assert abs(bvdur - dur) < 0.5, f"boxed duration {bvdur} != {dur}"

# ============ STAGE 3: laugh after the sh040 punchline ============
print("== stage 3: laugh track 1 after sh040 punchline ==", flush=True)
LAST_WORD_END = caps[-1]["endMs"] / 1000
print(f"last word '{caps[-1]['text']}' ends {LAST_WORD_END:.2f}s", flush=True)
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_tmp), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "boxed-48k.wav")])
dlg, _, _ = wav_read(WORK / "boxed-48k.wav")
run(["ffmpeg", "-v", "error", "-y", "-i", str(LAUGH),
     "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(WORK / "laugh1-48k.wav")])
laugh, _, _ = wav_read(WORK / "laugh1-48k.wav")
if laugh.ndim == 1:
    laugh = np.stack([laugh, laugh], axis=1)
laugh_dur = len(laugh) / SR
print(f"dialogue {len(dlg)/SR:.3f}s peak {np.abs(dlg).max():.3f}; laugh {laugh_dur:.2f}s peak {np.abs(laugh).max():.3f}", flush=True)
hop100 = SR // 100
m = np.abs(laugh).max(axis=1)
buckets = np.array([m[i*hop100:(i+1)*hop100].max() for i in range(len(m)//hop100)])
onset = float(np.where(buckets > 0.05)[0][0] / 100)
print(f"laugh onset in file: {onset:.2f}s", flush=True)
LAUGH_AUDIBLE_AT = round(LAST_WORD_END + 0.15, 2)
stem_start = round(LAUGH_AUDIBLE_AT - onset, 2)
total = bvdur  # laugh file ends ~0.44s before the video end (sh040 tail trimmed); no freeze tail needed
print(f"stem_start={stem_start}s (audible ~{LAUGH_AUDIBLE_AT:.2f}s), laugh ends ~{stem_start + laugh_dur:.2f}s, "
      f"video={total:.2f}s", flush=True)
assert stem_start + laugh_dur < total - 0.2, "laugh would run past the video end"

# numpy mix (NO adelay — the one-channel-leak lesson; both channels get the stem)
full = np.zeros((int(total * SR), 2), dtype=np.float32)
full[:len(dlg)] += dlg
s0 = int(stem_start * SR)
full[s0:s0 + len(laugh)] += laugh
peak = np.abs(full).max()
print(f"mixed peak: {peak:.3f}", flush=True)
if peak > 0.98:
    gain = 0.98 / peak
    full = np.zeros((int(total * SR), 2), dtype=np.float32)
    full[:len(dlg)] += dlg
    full[s0:s0 + len(laugh)] += laugh * gain
    print(f"scaled laugh by {gain:.3f}; new peak {np.abs(full).max():.3f}", flush=True)
wav_write(WORK / "full-audio.wav", full, SR)

tmp = WORK / "final-tmp.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_tmp), "-i", str(WORK / "full-audio.wav"),
     "-map", "0:v", "-map", "1:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(total), str(tmp)])
final = DELIVERY / "ep017-master-1080p.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(total), str(final)])
finfo = probe(final)
print(f"FINAL: {final} fmt={float(finfo['format']['duration']):.2f}s", flush=True)
for s in finfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} dur={float(s.get('duration', 0)):.2f} " +
          (f"{s['width']}x{s['height']} fps={s.get('avg_frame_rate')}" if s["codec_type"] == "video" else
           f"ch={s.get('channels')} sr={s.get('sample_rate')}"), flush=True)
r = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("final loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "), flush=True)

# ============ QC: energy per shot on final audio ============
print("== QC: energy per shot (final) ==", flush=True)
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "final-48k.wav")])
d, _, _ = wav_read(WORK / "final-48k.wav")
mm = np.abs(d).max(axis=1)
hop10 = SR // 10
for sh, _, _, _ in SEGS:
    t0, t1 = BOUNDS[sh]
    seg = mm[int(t0*SR):int(t1*SR)]
    bmax = [float(mm[b*hop10:(b+1)*hop10].max()) for b in range(int(t0*10), int(t1*10))]
    print(f"  {sh} {t0:.1f}-{t1:.1f}s peak={seg.max():.3f} mean={seg.mean():.4f} "
          f"buckets0.1s: {' '.join(f'{x:.2f}' for x in bmax)}", flush=True)
print("  laugh zone (last-word-end to laugh end):", flush=True)
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(int(LAUGH_AUDIBLE_AT*10), int((stem_start + laugh_dur)*10))), flush=True)

# ============ QC: SFX per-channel check (the adelay-leak lesson) ============
print("== QC: laugh per channel ==", flush=True)
L, R = d[:, 0], d[:, 1]
lz0, lz1 = int(LAUGH_AUDIBLE_AT * SR), int((stem_start + laugh_dur) * SR)
pre0, pre1 = int((LAST_WORD_END - 1.0) * SR), int(LAST_WORD_END * SR)
def rms(x):
    return float(np.sqrt((x.astype(np.float64) ** 2).mean()))
print(f"  laugh zone {LAUGH_AUDIBLE_AT:.2f}-{stem_start + laugh_dur:.2f}s: RMS L={rms(L[lz0:lz1]):.4f} R={rms(R[lz0:lz1]):.4f} "
      f"ratio={rms(L[lz0:lz1])/max(rms(R[lz0:lz1]), 1e-6):.2f}", flush=True)
print(f"  pre-laugh 1s ({LAST_WORD_END-1.0:.2f}-{LAST_WORD_END:.2f}s): RMS L={rms(L[pre0:pre1]):.4f} "
      f"R={rms(R[pre0:pre1]):.4f}", flush=True)
diff = L[lz0:lz1].astype(np.float64) - R[lz0:lz1].astype(np.float64)
summ = L[lz0:lz1].astype(np.float64) + R[lz0:lz1].astype(np.float64)
print(f"  laugh zone L-R RMS / L+R RMS = {rms(diff)/max(rms(summ), 1e-6):.3f} (small = both channels carry the laugh)", flush=True)
def env(x):
    h = SR // 100
    return np.array([np.abs(x[i*h:(i+1)*h]).max() for i in range(len(x)//h)])
eL, eR = env(L[lz0:lz1]), env(R[lz0:lz1])
cc = float(np.corrcoef(eL, eR)[0, 1])
print(f"  laugh-zone L/R envelope correlation = {cc:.3f} (near 1 = same laugh both channels)", flush=True)
assert 0.7 < rms(L[lz0:lz1])/max(rms(R[lz0:lz1]), 1e-6) < 1.4, "laugh L/R imbalance — one-channel leak?"
assert cc > 0.9, "laugh L/R envelopes uncorrelated — check the mix"

# ============ QC: frame means ============
print("== QC: frame means ==", flush=True)
qc_times = [0.5, 1.0, 3.0, 5.0, 5.6, 6.43, 8.0, 10.0, 11.0, 12.73, 14.0, 16.0, 18.0, 19.38, 21.0, 23.0, 25.0, 26.5, 27.2]
for t in qc_times:
    if t < total:
        print(f"  t={t:.1f}s mean={frame_mean(final, t):.1f}", flush=True)

# ============ QC: contact sheet (mid per shot + around cuts) ============
print("== QC: contact sheet ==", flush=True)
qcd = WORK / "qc"
qcd.mkdir(exist_ok=True)
def grab(t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", str(out)])
mids = []
for sh, _, _, _ in SEGS:
    t0, t1 = BOUNDS[sh]
    fp = qcd / f"final-mid-{sh}.png"
    grab((t0 + t1) / 2, fp)
    mids.append(Image.open(fp).convert("RGB"))
cuts = []
for sh, _, _, _ in SEGS[1:]:
    t0, _ = BOUNDS[sh]
    for dt, tag in [(-0.06, "pre"), (0.06, "post")]:
        fp = qcd / f"final-cut-{sh}-{tag}.png"
        grab(t0 + dt, fp)
        cuts.append(Image.open(fp).convert("RGB"))
sheet = Image.new("RGB", (270*4, 480*3), "white")
for i, im in enumerate(mids[:4]):
    sheet.paste(im.resize((270, 480), Image.LANCZOS), (i*270, 0))
for i, im in enumerate(cuts[:4]):
    sheet.paste(im.resize((270, 480), Image.LANCZOS), (i*270, 480))
for i, im in enumerate(cuts[4:]):
    sheet.paste(im.resize((270, 480), Image.LANCZOS), (i*270, 960))
sheet.save(WORK / "qc-contact.png")
print(f"contact sheet: {WORK / 'qc-contact.png'} (row1 mids sh010-sh040, row2/3 cut frames)", flush=True)

# ============ QC: Whisper transcript of final (48 words in order) ============
print("== QC: whisper transcript (final) ==", flush=True)
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "final-16k.wav")])
d16f, sr16f, _ = wav_read(WORK / "final-16k.wav")
segs_f, _ = model.transcribe(d16f, language="vi", word_timestamps=True, beam_size=5)
heard_final = []
for s in segs_f:
    for wd in (s.words or []):
        heard_final.append((wd.start, wd.end, wd.word.strip()))
        print(f"  {wd.start:.2f}-{wd.end:.2f} {wd.word.strip()!r} p={wd.probability:.2f}", flush=True)
print(f"whisper final words: {len(heard_final)} (script: 48)", flush=True)

# ============ QC: SRT diff vs script ============
print("== QC: SRT vs script ==", flush=True)
srt_text = (DELIVERY / "ep017-subtitles.srt").read_text(encoding="utf-8")
srt_lines = [ln.strip() for ln in srt_text.splitlines() if ln.strip() and not ln.strip().isdigit()
             and "-->" not in ln]
script_lines = ["Tết này về, cô Hai chắc chắn hỏi: Bao giờ lấy chồng?",
                "Dạ chưa cô, con đang ế nhưng ế có chọn lọc ạ.",
                "Dạ con không kén, con chỉ cần anh ấy giàu, đẹp, ngoan thôi ạ.",
                "Thôi, năm nay con về quê ăn Tết với mẹ."]
print(f"  SRT cue lines: {srt_lines}", flush=True)
assert srt_lines == script_lines, f"SRT text != script:\n{srt_lines}\nvs\n{script_lines}"
print("  SRT matches script exactly", flush=True)

# ============ build report ============
report = f"""# ep017 master 1080p — build report

## Outputs
- Final: `delivery/ep017-master-1080p.mp4` sha256 `{sha(final)}`
- SRT: `delivery/ep017-subtitles.srt` (4 cues, UTF-8)
- Script: `edit/build_master_ep017.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p/` (segments, assembly, bounds.json, captions-PROBLEMS.txt,
  render-chunk*.log, qc-contact.png, qc/ mids + cut frames)
- Remotion inputs backed up to: `{backup}` (the ep016 1080p inputs)

## Sources (all dubbed clone ThaoMy, Richard approved 30/11 14:40)
- sh010 generated/sh010-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-6.43s (file already cut 1.5s tail per 09:05 order)
- sh020 generated/sh020-take002-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-6.3s
- sh030 generated/sh030-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-6.65s
- sh040 generated/sh040-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-5.60s (Richard 30/11 15:16 "cat duoi di cho tu nhien": cat duoi im lang sau laugh track, master ket ~0.44s sau laugh)
- No end card, no title card (not ordered).
- Nominal total {TOTAL:.2f}s (assembly measured {asm_dur:.2f}s). Bounds: {BOUNDS}

## Voice — ALL 4 SHOTS DUBBED CLONE ThaoMy (native muted completely)
- Richard ordered dubs for all 4: sh010 09:05, sh020 take002 14:30, sh030+sh040 14:30;
  approved all 4 dubs 14:40 ("ok do"). Native muted completely per ai_sitcom_dubbing
  skill + repo AGENTS.md (no ducking, no bed). Dub QC per shot in episode.yaml notes
  (Whisper 12/12, 12/12, 14/14, 10/10 words; per-channel corr ~0; F0 matches clone).

## Stage 1 commands (per segment)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,<crop>,scale=1080:1920:flags=lanczos,fps=30"
  -af "atrim=0:<T>,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t <T> seg-<sh>.mp4
Concat: filter_complex "[0:v][0:a]...[3:v][3:a]concat=n=4:v=1:a=1[v][a]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {seg_durs}

## Crop decision
- "Veo" text: y~1255-1275, x~680-715, all 4 shots (seen on frames).
- "AI" pill: sh020 only, y~1215-1260, x~640-700.
- Gemini star: sh030 brightest, top y~1120 (x~565-629, on sleeve, pulses over time);
  sh020 top y~1150 (x~560-620, on hair/shoulder); sh040 top y~1150 (x~490-560, on hand mirror).
  sh010 no clear star in video (only "Veo").
- Crop crop=594:1056:63:0 = x 63..657, y 0..1056, lanczos to 1080x1920
  (scale x1.818, 9:16 exact 594/1056=0.5625). Margin 64px above highest star top (1120).
  One uniform crop for all 4 shots. Face/hands/props kept; only lost 63px each side
  + 224px bottom (sofa/floor, dress hem, sh040 hand mirror top y~1060).
  Corner check per segment (edit/build1080p/corner-*.png): no text/pill/star.
- Sh030 star note: bright on sleeve at t2s/t4s/t7s, ~150px above bottom — crop bottom
  cut at y1056 removes it entirely (verified in corner checks).

## Trims (measured, not guessed — Whisper base + 48kHz energy envelope on dubbed files)
- sh010 dubbed speech 1.64-2.40, 3.50-4.85, 5.70-6.40 -> 6.43s (already cut file)
- sh020 dubbed speech 1.15-5.20 -> 6.3s (speech end + 1.1s beat; tail eyes closed, slight smile)
- sh030 dubbed speech 0.64-1.65, 2.24-4.19, 4.80-5.54 -> 6.65s (speech end + 1.11s beat; tail closed-lip smile)
- sh040 dubbed speech 0.35-3.15 -> 5.60s (Richard 30/11 15:16 cat duoi; thoai het ~22.55s master, laugh ket ~24.54s, master ket ~24.98s)

## Captions (Remotion Boxed, NO title card)
- Whisper base word timestamps RE-RUN on the assembly audio, aligned to script
  words IN ORDER, energy-refined, clamped to shot bounds. 48 words.
- One SPLIT: sh030 "thôi ạ" heard by Whisper (unprompted) as one word "thuêa."
  (17.76-18.24s) -> split into two script words, span halved. Without it the
  leading-grunt fix misfires and all 14 sh030 words shift one position.
  Whisper heard exactly the script word counts per shot after the split
  (12/12/14/10). Known homophones relabelled, not re-timed (artifact of Whisper
  on the clone voice): sh010 Dep->Tết, ngày->này, trùng->chồng; sh020 Rạch->Dạ,
  chữ->chưa, bạn->ạ; sh030 Giạc->Dạ, kến->kén, còn->con, sầu->giàu, hoàn->ngoan,
  thuêa->thôi+ạ (split); sh040 việc->về, quay->quê, tếp->Tết.
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep017-boxed-1080p-chunk<N>.mp4 --props '{{"accent":"#F59E0B"}}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: {ranges} (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep017-boxed-1080p-tmp.mp4.
- Caption problems (if any): see edit/build1080p/captions-PROBLEMS.txt.
- Whisper base on FINAL: {len(heard_final)} words heard (script 48).

## Stage 3 laugh (Laugh Track 1 after the sh040 punchline)
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Last word '{caps[-1]['text']}' ends {LAST_WORD_END:.2f}s; laugh audible at
  {LAUGH_AUDIBLE_AT:.2f}s (stem_start {stem_start:.2f}s, onset {onset:.2f}s),
  laugh file ends ~{stem_start + laugh_dur:.2f}s, video {total:.2f}s.
- numpy mix, NO adelay (both channels get the stem). Per-channel QC below.
"""
(EDIT / "build-report-ep017.md").write_text(report, encoding="utf-8")
print(f"report: {EDIT / 'build-report-ep017.md'}", flush=True)
print("BUILD DONE", flush=True)
