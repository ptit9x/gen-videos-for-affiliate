"""Fix ep009 captions: rebuild word timings from MEASURED sources, re-render
Remotion Boxed, re-run stage 3. The first build's Whisper-only alignment was
wrong: Whisper merges number words into single digit tokens ('Mười hai'->'12',
'Ba mươi'->'30', 'bảy trăm ngàn'->'700.000', 'hai triệu'->'2 chiều'), so the
positional assignment shifted later words by up to ~1.5s (e.g. sh020 'sau.'
timed 8.18s but spoken ~6.5s; sh040 'Chỉ' shown 1.8s early; sh010 'món.' timed
5.62-5.67s, 0.17s past the shot cut). Boxed highlights word-by-word, so the
error is visible.

Corrected timings (local seconds per shot) were derived from three measured
sources, cross-checked against each other:
  - Whisper word timestamps on the CLEAN clone TTS wavs (heard the words
    correctly, incl. 'Ba mươi', 'mua'/'món') -> relative word boundaries.
  - Whisper word timestamps on the dubbed/native files in the native timeline.
  - Energy envelope (48kHz, 10ms RMS) on the dubbed/native files -> sentence
    windows + inter-word dips. Merged digit tokens were split by clone
    proportions; smeared tokens were clamped to the active energy run.
  Agreement between sources is within ~0.1s for every word.

This script does NOT redo stage 1 (segments + assembly are correct) and does
NOT touch public/cut.mp4 (same assembly). It overwrites: public/captions.json,
delivery/ep009-master-2k.srt, out/ep009-boxed-2k-chunk*.mp4,
out/ep009-boxed-2k-tmp.mp4, delivery/ep009-master-2k.mp4.
"""
import json, pathlib, shutil, subprocess, time, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep009-gio-hang")
EDIT = EP / "edit"
WORK = EDIT / "build2k"
DELIVERY = EP / "delivery"
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
LAUGH = pathlib.Path("/home/hatch/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3")
SR = 48000

# (word, local start, local end) per shot — see docstring for derivation.
WORDS = {
    "sh010": [("Mười", 1.11, 1.40), ("hai", 1.40, 1.70), ("giờ.", 1.70, 2.04),
              ("Tôi", 3.49, 3.60), ("hứa", 3.60, 3.96), ("chỉ", 3.96, 4.06),
              ("mua", 4.06, 4.32), ("một", 4.32, 4.49), ("món.", 4.58, 4.85)],
    "sh020": [("Ba", 0.12, 0.29), ("mươi", 0.29, 0.46), ("phút", 0.46, 0.71),
              ("sau.", 0.71, 0.98),
              ("Giỏ", 2.49, 2.80), ("hàng", 2.80, 3.04), ("có", 3.04, 3.21),
              ("bảy", 3.21, 3.39), ("món.", 3.39, 3.65)],
    "sh030": [("Tôi", 0.51, 0.77), ("xóa", 0.77, 0.93), ("hết.", 0.93, 1.13),
              ("Rồi", 2.58, 2.82), ("thêm", 2.82, 3.15), ("lại.", 3.15, 3.42),
              ("Rồi", 4.66, 4.80), ("xóa.", 4.80, 5.25)],
    "sh040": [("Tiết", 0.20, 0.46), ("kiệm", 0.46, 0.80), ("bảy", 0.80, 1.16),
              ("trăm", 1.16, 1.44), ("ngàn.", 1.44, 1.86),
              ("Chỉ", 3.16, 3.70), ("tốn", 3.70, 3.98), ("hai", 3.98, 4.42),
              ("triệu.", 4.42, 4.84)],
}
SRT_LINES = {
    "sh010": ["Mười hai giờ. Tôi hứa chỉ mua một món."],
    "sh020": ["Ba mươi phút sau. Giỏ hàng có bảy món."],
    "sh030": ["Tôi xóa hết. Rồi thêm lại. Rồi xóa."],
    "sh040": ["Tiết kiệm bảy trăm ngàn. Chỉ tốn hai triệu."],
}
BOUNDS = {"sh010": (0.0, 5.5), "sh020": (5.5, 9.9), "sh030": (9.9, 15.9), "sh040": (15.9, 22.4)}
TOTAL_VIDEO = 22.4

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

# ============ 1. corrected captions + SRT ============
print("== corrected captions (measured timings) ==")
caps = []
for sh, words in WORDS.items():
    off = BOUNDS[sh][0]
    for w, s, e in words:
        assert e > s, f"{sh} {w}: empty span {s}-{e}"
        assert s >= -0.01 and e <= (BOUNDS[sh][1] - BOUNDS[sh][0]) + 0.01, f"{sh} {w} outside bounds (local {s}-{e})"
        caps.append({"text": w, "startMs": round((off + s) * 1000),
                     "endMs": round((off + e) * 1000),
                     "timestampMs": round((off + s) * 1000), "confidence": 0.9,
                     "_shot": sh})
for a, b in zip(caps, caps[1:]):
    assert a["endMs"] <= b["startMs"] + 1, f"overlap {a['text']} -> {b['text']}"
print(f"caps: {len(caps)} words (expect 35)")
for c in caps:
    print(f"  {c['_shot']} {c['startMs']/1000:.2f}-{c['endMs']/1000:.2f} {c['text']!r}")

def srt_time(ms):
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues = []
for i, (sh, words) in enumerate(WORDS.items(), 1):
    mine = [c for c in caps if c["_shot"] == sh]
    cues.append(f"{i}\n{srt_time(mine[0]['startMs'])} --> {srt_time(mine[-1]['endMs'])}\n" +
                "\n".join(SRT_LINES[sh]) + "\n")
(DELIVERY / "ep009-master-2k.srt").write_text("\n".join(cues), encoding="utf-8")
print(f"SRT: {len(cues)} cues -> {DELIVERY / 'ep009-master-2k.srt'}")
print("\n".join(cues))

for c in caps:
    c.pop("_shot", None)
json.dump(caps, open(PUB / "captions.json", "w"), ensure_ascii=False, indent=1)
meta = json.load(open(PUB / "meta.json"))
print("meta (unchanged cut.mp4):", meta)
dur = meta["duration"]
assert abs(dur - TOTAL_VIDEO) < 0.5, f"assembly duration {dur} != {TOTAL_VIDEO}"

# ============ 2. Remotion Boxed re-render (chunked) ============
print("== remotion boxed re-render (chunked, concurrency=1, muted) ==")
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"
assert pathlib.Path(BROWSER).exists(), "chrome-headless-shell 131 missing"
asm = WORK / "assembly-norm.mp4"
assert asm.exists(), "assembly missing — rerun build_master_2k.py"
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
    out = REMO / "out" / f"ep009-boxed-2k-chunk{ci}.mp4"
    out.unlink(missing_ok=True)
    t0 = time.time()
    r = run(["npx", "remotion", "render", "Boxed", str(out),
             "--props", json.dumps({"accent": "#F59E0B"}),
             "--browser-executable", BROWSER, "--concurrency=1", "--crf=18",
             "--frames", f"{f0}-{f1}", "--muted"],
            check=False, cwd=str(REMO))
    (WORK / f"render-chunk{ci}-fix.log").write_text(r.stdout + "\n---STDERR---\n" + r.stderr)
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

boxed_video = WORK / "boxed-video-only-fix.mp4"
inputs = []
for f in chunk_files:
    inputs += ["-i", str(f)]
fc = "".join(f"[{i}:v]" for i in range(len(chunk_files))) + f"concat=n={len(chunk_files)}:v=1:a=0[v]"
run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", str(boxed_video)])
print(f"boxed video-only: fmt={float(probe(boxed_video)['format']['duration']):.2f}s")
boxed_tmp = REMO / "out" / "ep009-boxed-2k-tmp.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_video), "-i", str(asm),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", str(boxed_tmp)])
binfo = probe(boxed_tmp)
bvdur = float([s for s in binfo["streams"] if s["codec_type"] == "video"][0]["duration"])
print(f"boxed tmp: {boxed_tmp} size={boxed_tmp.stat().st_size} vdur={bvdur:.2f}s (expect {dur:.2f}s)")
assert abs(bvdur - dur) < 0.5, f"boxed duration {bvdur} != {dur}"

# ============ 3. stage 3: laugh after punchline + freeze tail ============
print("== stage 3: laugh track 1 after sh040 punchline ==")
LAST_WORD_END = caps[-1]["endMs"] / 1000
print(f"last word '{caps[-1]['text']}' ends {LAST_WORD_END:.2f}s")
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_tmp), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "boxed-48k-fix.wav")])
dlg, _, _ = wav_read(WORK / "boxed-48k-fix.wav")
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
total = round(stem_start + laugh_dur, 2)
vdur = bvdur
freeze = total - vdur
print(f"stem_start={stem_start}s (audible ~{LAUGH_AUDIBLE_AT:.2f}s), total={total}s, "
      f"video={vdur:.2f}s, freeze={freeze:.2f}s")
assert 0.2 < freeze < 2.0, f"freeze {freeze:.2f}s out of range"

full = np.zeros((int(total * SR), 2), dtype=np.float32)
full[:len(dlg)] += dlg
s0 = int(stem_start * SR)
full[s0:s0 + len(laugh)] += laugh
peak = np.abs(full).max()
print(f"mixed peak: {peak:.3f}")
if peak > 0.98:
    gain = 0.98 / peak
    full = np.zeros((int(total * SR), 2), dtype=np.float32)
    full[:len(dlg)] += dlg
    full[s0:s0 + len(laugh)] += laugh * gain
    print(f"scaled laugh by {gain:.3f}; new peak {np.abs(full).max():.3f}")
wav_write(WORK / "full-audio-fix.wav", full, SR)

still = WORK / "lastframe-fix.png"
run(["ffmpeg", "-v", "error", "-y", "-ss", f"{vdur - 0.05:.2f}", "-i", str(boxed_tmp),
     "-frames:v", "1", str(still)])
print("still:", Image.open(still).size)

tmp = WORK / "final-tmp-fix.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_tmp),
     "-loop", "1", "-framerate", "30", "-t", f"{freeze:.2f}", "-i", str(still),
     "-i", str(WORK / "full-audio-fix.wav"),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(total), str(tmp)])
final = DELIVERY / "ep009-master-2k.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(total), str(final)])
finfo = probe(final)
print(f"FINAL: {final} fmt={float(finfo['format']['duration']):.2f}s")
for s in finfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} dur={float(s.get('duration', 0)):.2f} " +
          (f"{s['width']}x{s['height']} fps={s.get('avg_frame_rate')}" if s["codec_type"] == "video" else
           f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
r = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("final loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))

# ============ QC ============
print("== QC: energy per shot (final) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "final-48k-fix.wav")])
d, _, _ = wav_read(WORK / "final-48k-fix.wav")
mm = np.abs(d).max(axis=1)
hop10 = SR // 10
for sh, (t0, t1) in BOUNDS.items():
    seg = mm[int(t0*SR):int(t1*SR)]
    bmax = [float(mm[b*hop10:(b+1)*hop10].max()) for b in range(int(t0*10), int(t1*10))]
    print(f"  {sh} {t0:.1f}-{t1:.1f}s peak={seg.max():.3f} mean={seg.mean():.4f} "
          f"buckets0.1s: {' '.join(f'{x:.2f}' for x in bmax)}")
print("  laugh zone (last-word-end to total):")
print("   ", " ".join(f"{b/10:.1f}:{mm[b*hop10:(b+1)*hop10].max():.3f}"
                      for b in range(int(LAST_WORD_END*10), int(total*10))))

print("== QC: frame means ==")
for t in [0.5, 2.0, 5.4, 5.6, 7.0, 9.8, 10.0, 12.0, 15.8, 16.0, 19.0, 21.0, 22.3, 22.8, total - 0.1]:
    print(f"  t={t:.1f}s mean={frame_mean(final, t):.1f}")

print("== QC: contact sheet ==")
qcd = WORK / "qc-fix"
qcd.mkdir(exist_ok=True)
def grab(t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", str(out)])
mids = []
for sh, (t0, t1) in BOUNDS.items():
    fp = qcd / f"final-mid-{sh}.png"
    grab((t0 + t1) / 2, fp)
    mids.append(Image.open(fp).convert("RGB"))
cuts = []
for sh in ["sh020", "sh030", "sh040"]:
    t0, _ = BOUNDS[sh]
    for dt, tag in [(-0.06, "pre"), (0.06, "post")]:
        fp = qcd / f"final-cut-{sh}-{tag}.png"
        grab(t0 + dt, fp)
        cuts.append(Image.open(fp).convert("RGB"))
sheet = Image.new("RGB", (270*4, 480 + 480), "white")
for i, im in enumerate(mids):
    sheet.paste(im.resize((270, 480), Image.LANCZOS), (i*270, 0))
for i, im in enumerate(cuts):
    sheet.paste(im.resize((270, 480), Image.LANCZOS), (i*270, 480))
sheet.save(WORK / "qc-contact-fix.png")
print(f"contact sheet: {WORK / 'qc-contact-fix.png'} (row1 mids, row2 cut frames)")

print("== QC: whisper transcript (final, record only) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(final), "-vn", "-ac", "1", "-ar", "16000",
     "-c:a", "pcm_s16le", str(WORK / "final-16k-fix.wav")])
d16f, sr16f, _ = wav_read(WORK / "final-16k-fix.wav")
from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8", local_files_only=True)
segs_f, _ = model.transcribe(d16f, language="vi", word_timestamps=False, beam_size=5)
for s in segs_f:
    print(f"  {s.start:.2f}-{s.end:.2f} {s.text.strip()!r}")

report = f"""# ep009 captions FIX — build report (v2, corrected word timings)

## What was wrong in v1
- v1 captions came from Whisper-only word alignment on the assembly audio.
  Whisper merges number words into single digit tokens ('Mười hai'->'12',
  'Ba mươi'->'30', 'bảy trăm ngàn'->'700.000', 'hai triệu'->'2 chiều'), so the
  positional assignment shifted later words by up to ~1.5s. Worst cases:
  sh020 'sau.' timed 8.18s but spoken ~6.5s; sh040 'Chỉ' shown 1.8s early;
  sh010 'món.' timed 5.62-5.67s, 0.17s past the shot cut. Boxed highlights
  word-by-word, so the error is visible. v1 master + v1 SRT were overwritten
  by this fix (v1 files not kept; the assembly and all sources are unchanged).
- v1 caption problems file: edit/build2k/captions-PROBLEMS.txt (kept for the record).

## Fix method (measured, three sources cross-checked to ~0.1s)
- Whisper word timestamps on the CLEAN clone TTS wavs (correct words) ->
  relative word boundaries; mapped proportionally into the native sentence
  windows; internal boundaries snapped to energy dips (>=0.09s, move <=0.08s).
- Whisper word timestamps on the dubbed/native files in the native timeline.
- Energy envelope (48kHz, 10ms RMS) on the dubbed/native files -> sentence
  windows + inter-word dips; merged digit tokens split by clone proportions;
  smeared tokens clamped to the active energy run.
- Corrected word table is hardcoded in edit/fix_captions_2k.py (WORDS).
- sh040 from standalone Whisper (clean 9 words) + energy onset 0.20s.

## Outputs (overwritten)
- Final: `delivery/ep009-master-2k.mp4` sha256 `{sha(final)}`
- SRT: `delivery/ep009-master-2k.srt` (4 cues: 1.11-4.85 / 5.62-9.15 / 10.41-15.15 / 16.10-20.74)
- Script: `edit/fix_captions_2k.py` (this file)
- Work dir: `edit/build2k/` (render-chunk*-fix.log, qc-contact-fix.png, mid/cut frames in qc-fix/)
- Remotion public/captions.json overwritten with corrected timings (cut.mp4 unchanged).

## Stage 3 laugh (PROPOSED position — not yet confirmed by the user)
- Laugh Track 1 audible onset {LAUGH_AUDIBLE_AT:.2f}s (last word 'triệu.' ends
  {LAST_WORD_END:.2f}s + 0.15s), stem_start={stem_start:.2f}s, laugh ends
  {total:.2f}s. Freeze-frame tail {freeze:.2f}s (video ends {vdur:.2f}s).
- Final loudnorm I=-15.5:TP=-1.0:LRA=11 (see script output above).
"""
(WORK / "captions-fix-report.md").write_text(report)
print(report)
print("CAPTIONS FIX DONE")
