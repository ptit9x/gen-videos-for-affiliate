"""Build ep020 master v4 — fix 3 caption tails (user order: Richard "sua di").

Richard approved the v3 fix in principle but the v3 master has ONE remaining
defect, already documented in build-report-v3.md: 3 voice tails run past
their SRT v1 cue ends (the burned-in captions come from the reused v1 video).
Fix ONLY this — nothing else changes.

DEFECT (voice ends measured by Bee, 50ms envelope on the v3 final, 48k stereo):
- cue 3 "The Bap? Mochi?": voice ends ~6.60s (6.55s still rms 0.0503,
  6.60s back to 0.0000); SRT v1 cue ends 6.40s -> extend to 6.60s.
- cue 5 "The em muon chi goi em la gi?": voice ends ~13.85s; SRT v1 ends
  13.72s -> extend to 13.85s.
- cue 7 "Sep cai dau em!": voice ends ~22.24-22.25s; SRT v1 ends 22.03s
  -> extend to 22.25s.
This script re-measures the tails on the v3 final itself and asserts the
numbers above before building (use measured numbers, not the v3 log's).

WHAT CHANGES:
- SRT: new file delivery/ep020-subtitles-v4.srt — only the 3 cue ends move
  (6.40->6.60, 13.72->13.85, 22.03->22.25); the other 5 cues are byte-identical
  to v1. No overlap: next cues start 6.70 / 16.00 / 22.35.
- Remotion word timings: the last word of each cue in public/captions.json
  ("Mochi?" 6400->6600, "gi?" 13720->13850, "em!" 22030->22250 ms); all
  other 52 words untouched. Re-render Boxed captions (chunked, <=287 frames,
  --concurrency=1, --muted, crf 18, accent #F59E0B, chrome-headless-shell 131)
  -> boxed-video-only-v4.mp4 (27.10s).
- Audio: REUSE full-audio-v3.wav EXACTLY (no re-mix, no new clones, no SFX
  change). Video source for Remotion is the same cut.mp4 (v1 assembly).
- Mux: boxed-video-only-v4.mp4 + black-tail.mp4 (0.5s) + full-audio-v3.wav
  -> loudnorm I=-15.5:TP=-1.0:LRA=11 -> delivery/ep020-master-1080p-v4.mp4
  (27.50s). v1/v2/v3 files are NOT overwritten or deleted.

MECHANISM NOTE (honest): in the Boxed template, pageByWords extends each
page to min(next.startMs, endMs+500ms), so the 3 pages were already VISIBLE
past the voice ends in v3 (Mochi? page to 6.70, "la gi?" page to 14.22,
"em!" page to 22.35). The visible defect is the accent HIGHLIGHT leaving
the last word 0.13-0.23s before the voice ends (word active window =
[word.startMs, word.endMs)), plus the SRT cue ending early in players that
use the .srt. v4 fixes both: the highlight now stays on the last word until
the voice ends, and the SRT matches. QC therefore checks the orange accent
(#F59E0B) still present on the last word at 6.55 / 13.80 / 22.20s in v4
(and absent at the same frames in v3).

RUN WITH: python3 edit/build_ep020_master_v4.py
OUTPUT: delivery/ep020-master-1080p-v4.mp4 + delivery/ep020-subtitles-v4.srt
"""
import hashlib, json, pathlib, shutil, subprocess, time, wave
import numpy as np
from PIL import Image

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep020-em-co-ten-roi")
WORK = EP / "edit" / "build1080p"
DELIVERY = EP / "delivery"
REMO = pathlib.Path("/home/hatch/workspace/remotion-captions-test")
PUB = REMO / "public"
SR = 48000
TOTAL_VIDEO = 27.0
BLACK_TAIL = 0.5
TOTAL = TOTAL_VIDEO + BLACK_TAIL
BOUNDS = {"sh010": (0.0, 5.0), "sh020": (5.0, 11.0), "sh030": (11.0, 15.0),
          "sh040": (15.0, 21.0), "sh050": (21.0, 27.0)}
ORDER = ["sh010", "sh020", "sh030", "sh040", "sh050"]
V3_FINAL = DELIVERY / "ep020-master-1080p-v3.mp4"
V3_SHA = "550a7a7a7365e3ad932f26fe7cbdb55a7e3b9bec4b06ce89596bb64451b0e3cc"
FULL_AUDIO_V3 = WORK / "full-audio-v3.wav"
BOXED_V1 = WORK / "boxed-video-only.mp4"
BLACK = WORK / "black-tail.mp4"
SRT_V1 = DELIVERY / "ep020-subtitles.srt"
BROWSER = "/home/hatch/.cache/hyperframes/chrome/chrome-headless-shell/linux-131.0.6778.85/chrome-headless-shell-linux64/chrome-headless-shell"

# The 3 fixes: (word text, word startMs, old endMs, NEW endMs)
WORD_FIXES = [("Mochi?", 5800, 6400, 6600),
              ("gì?", 13480, 13720, 13850),
              ("em!", 21610, 22030, 22250)]
# SRT cues v1 (from build_ep020_master.py), with the 3 ends extended.
SRT_CUES_V4 = [
    (["Từ nay chị gọi em là Bơ nhé!"], 0.65, 2.40),
    (["Em phản đối."], 4.05, 4.71),
    (["Thế Bắp? Mochi?"], 5.05, 6.60),
    (["Chị đang đặt tên hay", "lên thực đơn đấy?"], 6.70, 8.83),
    (["Thế em muốn chị gọi em là gì?"], 12.25, 13.85),
    (["Em tên Báo, nhưng ở nhà,", "chị cứ gọi em là sếp."], 16.00, 19.94),
    (["Sếp cái đầu em!"], 21.05, 22.25),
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

def wav_read_s16(p):
    w = wave.open(str(p))
    n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
    d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        d = d.reshape(-1, ch)
    return d, sr, ch

def frame_mean(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True)
    a = np.frombuffer(r.stdout, dtype=np.uint8)
    return float(a.mean()) if len(a) else -1.0

def grab_rgb(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(p),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.uint8).reshape(1920, 1080, 3).astype(np.int32)

ACCENT = np.array([245, 158, 11])  # #F59E0B
def accent_pixels(rgb, y0=1200, y1=1600, tol=25):
    band = rgb[y0:y1, :, :]
    d = np.abs(band - ACCENT).max(axis=2)
    return int((d <= tol).sum())

# ============ verify inputs ============
print("== verify inputs ==")
assert sha(V3_FINAL) == V3_SHA, f"v3 final sha changed! {sha(V3_FINAL)}"
print(f"  v3 final sha {V3_SHA[:12]}... OK (untouched)")
for p in [FULL_AUDIO_V3, BOXED_V1, BLACK, SRT_V1]:
    assert p.exists(), f"missing {p}"
    print(f"  {p.name} sha {sha(p)[:12]}...")
assert abs(float(probe(BOXED_V1)["format"]["duration"]) - 27.10) < 0.05
assert abs(float(probe(BLACK)["format"]["duration"]) - BLACK_TAIL) < 0.05
assert pathlib.Path(BROWSER).exists(), "chrome-headless-shell 131 missing"
caps_path = PUB / "captions.json"
caps = json.load(open(caps_path))
assert len(caps) == 55, f"captions.json has {len(caps)} words, expect 55 (v1)"
for text, s, old_e, _ in WORD_FIXES:
    m = [c for c in caps if c["text"] == text and c["startMs"] == s]
    assert len(m) == 1 and m[0]["endMs"] == old_e, f"word {text}@{s} not at expected endMs {old_e}: {m}"
print("  captions.json: 55 words, 3 target words at v1 ends — OK")
print("  (v1/v2/v3 masters are inputs only; none will be overwritten)")

# ============ STEP 0: re-measure the 3 voice tails on the v3 final ============
print("== step 0: re-measure 3 voice tails on v3 final (48k stereo, 50ms buckets) ==")
run(["ffmpeg", "-v", "error", "-y", "-i", str(V3_FINAL), "-vn", "-ac", "2", "-ar", "48000",
     "-c:a", "pcm_s16le", str(WORK / "final-48k-v3-recheck.wav")])
d, sr, _ = wav_read_s16(WORK / "final-48k-v3-recheck.wav")
mm = np.abs(d).max(axis=1)
def bucket_rms(t):
    i = int(t * 20)
    seg = mm[i * (sr // 20):(i + 1) * (sr // 20)]
    return float(np.sqrt(np.mean(seg ** 2)))
for tag, t_voice, t_silent, new_end in [
        ("cue3 'Mochi?'", 6.55, 6.60, 6.60),
        ("cue5 'gì?'", 13.80, 13.85, 13.85),
        ("cue7 'em!'", 22.20, 22.25, 22.25)]:
    rv, rs = bucket_rms(t_voice), bucket_rms(t_silent)
    print(f"  {tag}: voice @{t_voice}s rms={rv:.4f} (want >0.02), silent @{t_silent}s rms={rs:.4f} (want 0.0000) -> new end {new_end}s")
    assert rv > 0.02, f"{tag}: no voice at {t_voice}s (rms {rv})"
    assert rs == 0.0, f"{tag}: not silent at {t_silent}s (rms {rs})"

# ============ STEP 1: SRT v4 ============
print("== step 1: SRT v4 (only the 3 cue ends move) ==")
def srt_time(ms):
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
cues = []
for i, (lines, s, e) in enumerate(SRT_CUES_V4, 1):
    assert len(lines) <= 2
    cues.append(f"{i}\n{srt_time(round(s*1000))} --> {srt_time(round(e*1000))}\n" + "\n".join(lines) + "\n")
srt_v4 = DELIVERY / "ep020-subtitles-v4.srt"
srt_v4.write_text("\n".join(cues), encoding="utf-8")
raw = srt_v4.read_bytes()
assert not raw.startswith(b"\xef\xbb\xbf"), "SRT v4 has BOM!"
for a, b in zip(SRT_CUES_V4, SRT_CUES_V4[1:]):
    assert a[2] <= b[1], f"SRT v4 overlap: {a} vs {b}"
assert all(e <= TOTAL for _, _, e in SRT_CUES_V4)
print(f"  SRT v4: 8 cues -> {srt_v4.name}")
for i, (lines, s, e) in enumerate(SRT_CUES_V4, 1):
    mark = "  <-- EXTENDED" if (i, e) in [(3, 6.60), (5, 13.85), (7, 22.25)] else ""
    print(f"    cue {i}: {s:.2f}-{e:.2f}s {' / '.join(lines)}{mark}")
# byte-check: only the 3 end times differ from v1
v1_text = SRT_V1.read_text(encoding="utf-8")
v4_text = srt_v4.read_text(encoding="utf-8")
diff_lines = [l for l in v4_text.splitlines() if l not in v1_text.splitlines()]
print(f"  lines in v4 not in v1 (expect exactly the 3 new end timestamps): {diff_lines}")
assert len(diff_lines) == 3 and all("-->" in l for l in diff_lines)

# ============ STEP 2: captions.json — extend the 3 word ends ============
print("== step 2: captions.json (backup v1 inputs, extend 3 word ends) ==")
backup = REMO / "public-ep020-v1-backup"
if backup.exists():
    i = 1
    while (REMO / f"public-ep020-v1-backup-{i}").exists():
        i += 1
    backup = REMO / f"public-ep020-v1-backup-{i}"
backup.mkdir(exist_ok=True)
for f in ["captions.json", "cut.mp4", "meta.json"]:
    if (PUB / f).exists():
        shutil.copy2(PUB / f, backup / f)
print(f"  backed up v1 remotion inputs to {backup}")
for text, s, old_e, new_e in WORD_FIXES:
    for c in caps:
        if c["text"] == text and c["startMs"] == s:
            assert c["endMs"] == old_e
            c["endMs"] = new_e
            print(f"  word {text!r} {s}ms: endMs {old_e} -> {new_e}")
caps_sorted = sorted(caps, key=lambda c: c["startMs"])
for a, b in zip(caps_sorted, caps_sorted[1:]):
    assert a["endMs"] <= b["startMs"], f"caption word overlap after fix: {a} vs {b}"
json.dump(caps, open(caps_path, "w"), ensure_ascii=False, indent=1)
print(f"  captions.json updated: {len(caps)} words, no overlaps (cut.mp4/meta.json untouched)")

# ============ STEP 3: Remotion Boxed render, chunked ============
print("== remotion boxed render v4 (chunked <=287f, concurrency=1, muted) ==")
meta = json.load(open(PUB / "meta.json"))
total_frames = max(1, round(meta["duration"] * meta["fps"]))
print(f"  total frames: {total_frames} (dur {meta['duration']:.2f}s @ {meta['fps']}fps)")
CHUNK = 287
ranges = []
s = 0
while s < total_frames:
    e = min(s + CHUNK - 1, total_frames - 1)
    ranges.append((s, e))
    s = e + 1
print(f"  chunks: {ranges}")
chunk_files = []
for ci, (f0, f1) in enumerate(ranges):
    out = REMO / "out" / f"ep020-boxed-1080p-v4-chunk{ci}.mp4"
    out.unlink(missing_ok=True)
    t0 = time.time()
    r = run(["npx", "remotion", "render", "Boxed", str(out),
             "--props", json.dumps({"accent": "#F59E0B"}),
             "--browser-executable", BROWSER, "--concurrency=1", "--crf=18",
             "--frames", f"{f0}-{f1}", "--muted"],
            check=False, cwd=str(REMO))
    (WORK / f"render-v4-chunk{ci}.log").write_text(r.stdout + "\n---STDERR---\n" + r.stderr)
    print(f"  chunk {ci} frames {f0}-{f1}: exit={r.returncode} wall={time.time()-t0:.0f}s")
    if r.returncode != 0:
        print("CHUNK RENDER FAILED, last 3000 chars:")
        print((r.stdout + r.stderr)[-3000:])
        raise SystemExit(1)
    assert out.exists() and out.stat().st_size > 500_000, f"chunk {ci} output missing/too small"
    cinfo = probe(out)
    cdur = float(cinfo["format"]["duration"])
    expect = (f1 - f0 + 1) / meta["fps"]
    print(f"    chunk {ci}: size={out.stat().st_size} dur={cdur:.2f}s (expect {expect:.2f}s)")
    assert abs(cdur - expect) < 0.3, f"chunk {ci} duration {cdur} != {expect}"
    mid_t = ((f1 - f0) / 2) / meta["fps"]
    m = frame_mean(out, mid_t)
    print(f"    chunk {ci} mean frame @ {mid_t:.2f}s: {m:.1f}")
    assert m > 10, f"chunk {ci} looks BLACK (mean {m})"
    chunk_files.append(out)

# concat video-only chunks -> boxed-video-only-v4.mp4
boxed_v4 = WORK / "boxed-video-only-v4.mp4"
inputs = []
for f in chunk_files:
    inputs += ["-i", str(f)]
fc = "".join(f"[{i}:v]" for i in range(len(chunk_files))) + f"concat=n={len(chunk_files)}:v=1:a=0[v]"
run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", "[v]",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", str(boxed_v4)])
bdur = float(probe(boxed_v4)["format"]["duration"])
print(f"  boxed video-only v4: fmt={bdur:.2f}s (expect 27.10s)")
assert abs(bdur - 27.10) < 0.05

# ============ STEP 4: mux + loudnorm -> v4 final ============
print("== step 4: mux boxed-v4 + black tail + full-audio-v3 -> loudnorm -> v4 final ==")
tmp = WORK / "final-tmp-v4.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(boxed_v4), "-i", str(BLACK),
     "-i", str(FULL_AUDIO_V3),
     "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-map", "2:a",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(tmp)])
final = DELIVERY / "ep020-master-1080p-v4.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp),
     "-af", "loudnorm=I=-15.5:TP=-1.0:LRA=11,aresample=48000",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), str(final)])
finfo = probe(final)
fdur = float(finfo["format"]["duration"])
print(f"FINAL v4: {final} fmt={fdur:.2f}s sha {sha(final)}")
for s in finfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} dur={float(s.get('duration', 0)):.2f} " +
          (f"{s['width']}x{s['height']} fps={s.get('avg_frame_rate')}" if s["codec_type"] == "video" else
           f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
assert abs(fdur - TOTAL) < 0.05, f"final duration {fdur} != {TOTAL}"
r = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        check=False)
js = r.stderr[r.stderr.find("{"):r.stderr.find("}") + 1]
print("final loudnorm measure:", js.replace("\\n", " ").replace("\\t", " "))

# ============ QC: audio v4 must be IDENTICAL to v3 (only captions changed) ============
print("== QC: audio v4 vs v3 (must be identical — only captions changed) ==")
for tag, src, dst in [("v3", V3_FINAL, WORK / "final-48k-v3-recheck.wav"),
                      ("v4", final, WORK / "final-48k-v4.wav")]:
    if tag == "v4":
        run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-ac", "2", "-ar", "48000",
             "-c:a", "pcm_s16le", str(dst)])
    print(f"  {tag} decoded PCM sha {sha(dst)[:16]}...")
h3, h4 = sha(WORK / "final-48k-v3-recheck.wav"), sha(WORK / "final-48k-v4.wav")
d3, _, _ = wav_read_s16(WORK / "final-48k-v3-recheck.wav")
d4, _, _ = wav_read_s16(WORK / "final-48k-v4.wav")
print(f"  PCM sha v3={h3[:16]}... v4={h4[:16]}... identical={h3 == h4}")
maxdiff = float(np.abs(d3 - d4).max()) if d3.shape == d4.shape else -1.0
print(f"  max |sample diff| v3 vs v4: {maxdiff:.6f} (shapes {d3.shape} vs {d4.shape})")
assert h3 == h4, f"AUDIO DIFFERS between v3 and v4! max diff {maxdiff}"
print("  assert audio v4 == v3 bit-identical: OK")

# ============ QC: energy per shot + silent zones on final v4 ============
print("== QC: energy per shot (final v4) ==")
d, _, _ = wav_read_s16(WORK / "final-48k-v4.wav")
mm = np.abs(d).max(axis=1)
def region_stats(t0, t1):
    seg = mm[int(t0 * SR):int(t1 * SR)]
    return float(seg.max()), float(np.sqrt(np.mean(seg ** 2)))
hop10 = SR // 10
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    seg = mm[int(t0 * SR):int(t1 * SR)]
    print(f"  {sh} {t0:.1f}-{t1:.1f}s peak={seg.max():.3f} mean={seg.mean():.4f}")
for tag, t0, t1 in [("2.5-4.0s", 2.5, 4.0), ("14.0-15.0s", 14.0, 15.0),
                    ("0.0-0.6s", 0.0, 0.6), ("4.8-5.0s", 4.8, 5.0),
                    ("11.0-12.2s", 11.0, 12.2), ("13.9-15.0s", 13.9, 15.0),
                    ("9.0-11.0s", 9.0, 11.0), ("26.1-27.5s", 26.1, 27.5)]:
    pk, rms = region_stats(t0, t1)
    print(f"  silent {tag}: peak={pk:.4f} rms={rms:.4f}")
    assert pk < 0.01, f"QC FAIL: {tag} not silent in final v4 (peak {pk:.4f})"
print("  assert all silent zones <0.01: OK")
for tag, t0, t1 in [("chuckle 19.95-20.75", 19.95, 20.75), ("My line 21.05-22.30", 21.05, 22.30),
                    ("final laugh 24.2-26.04", 24.2, 26.04)]:
    pk, rms = region_stats(t0, t1)
    assert pk > 0.2, f"QC FAIL: {tag} missing in final v4 (peak {pk:.3f})"
    print(f"  assert {tag} present: peak={pk:.3f} rms={rms:.4f} OK")
for tag, t0, t1 in [("My sh010 0.65-2.40", 0.65, 2.40), ("Bao tail 4.05-4.71", 4.05, 4.71),
                    ("My pre-sh020 5.05-6.60", 5.05, 6.60), ("Bao sh020 6.76-8.58", 6.76, 8.58),
                    ("My sh030 12.25-13.85", 12.25, 13.85), ("Bao sh040 16.0-19.97", 16.0, 19.97),
                    ("My sh050-pre 21.05-22.25", 21.05, 22.25), ("Bao sh050 22.40-24.07", 22.40, 24.07)]:
    pk, rms = region_stats(t0, t1)
    assert pk > 0.2, f"QC FAIL: speech missing at {tag} in final v4 (peak {pk:.3f})"
    print(f"  assert speech {tag}: peak={pk:.3f} rms={rms:.4f} OK")

# ============ QC: caption highlight still on at the 3 tail frames ============
print("== QC: accent highlight (#F59E0B) on last word at tail frames, v4 vs v3 ==")
for tag, t in [("cue3 'Mochi?' @6.55s", 6.55), ("cue5 'gì?' @13.80s", 13.80),
              ("cue7 'em!' @22.20s", 22.20)]:
    rgb4 = grab_rgb(final, t)
    rgb3 = grab_rgb(V3_FINAL, t)
    a4, a3 = accent_pixels(rgb4), accent_pixels(rgb3)
    print(f"  {tag}: accent px v4={a4} (want >1000) vs v3={a3} (want ~0)")
    assert a4 > 1000, f"QC FAIL: no highlight on last word at {tag} in v4 ({a4}px)"
    assert a3 < 200, f"QC NOTE: v3 already had highlight at {tag} ({a3}px) — check mechanism"
print("  assert highlight present in v4, absent in v3 at all 3 tail frames: OK")
# also confirm the caption text is on screen at those frames (non-black caption band)
for tag, t in [("cue3 @6.55s", 6.55), ("cue5 @13.80s", 13.80), ("cue7 @22.20s", 22.20)]:
    rgb4 = grab_rgb(final, t)
    band = rgb4[1300:1550, :, :].astype(float)
    print(f"  caption band {tag}: mean={band.mean():.1f} (want >>0, text present)")
    assert band.mean() > 20, f"QC FAIL: caption band dark at {tag}"

# ============ QC: frame means ============
print("== QC: frame means ==")
for t in [0.5, 2.0, 4.9, 5.1, 7.5, 8.9, 10.9, 11.1, 13.0, 14.9, 15.1, 17.0, 18.9, 20.0, 20.9, 21.1, 23.0, 24.0, 26.8, 27.0, 27.3, TOTAL - 0.05]:
    print(f"  t={t:.1f}s mean={frame_mean(final, t):.1f}")

# ============ QC: contact sheet v4 ============
print("== QC: contact sheet v4 ==")
qcd = WORK / "qc-v4"
qcd.mkdir(exist_ok=True)
def grab(t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(final), "-frames:v", "1", str(out)])
mids = []
for sh in ORDER:
    t0, t1 = BOUNDS[sh]
    fp = qcd / f"v4-mid-{sh}.png"
    grab((t0 + t1) / 2, fp)
    mids.append(Image.open(fp).convert("RGB"))
for t, name in [(6.55, "v4-tail-cue3-6.55s"), (13.80, "v4-tail-cue5-13.80s"), (22.20, "v4-tail-cue7-22.20s")]:
    grab(t, qcd / f"{name}.png")
cuts_pre, cuts_post = [], []
for sh in ORDER[1:]:
    t0, _ = BOUNDS[sh]
    fp = qcd / f"v4-cut-{sh}-pre.png"
    grab(t0 - 0.06, fp)
    cuts_pre.append(Image.open(fp).convert("RGB"))
    fp = qcd / f"v4-cut-{sh}-post.png"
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
sheet.save(WORK / "qc-contact-v4.png")
print(f"contact sheet v4: {WORK / 'qc-contact-v4.png'} (row1 mids, row2 cut-pre, row3 cut-post)")
print(f"tail grabs: {qcd / 'v4-tail-cue3-6.55s.png'}, {qcd / 'v4-tail-cue5-13.80s.png'}, {qcd / 'v4-tail-cue7-22.20s.png'}")

# ============ QC: bottom-edge remnants on final v4 ============
print("== QC: bottom-edge remnants on final v4 (blue-dot assert) ==")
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
    print(f"  final v4 {sh} t={t}s bottom-100-rows: bright>200={br} (scene, info only) blue={bl} (want 0)")
    assert bl == 0, f"{sh} blue-dot remnant still visible on final v4!"

# ============ v4 build report ============
report = f"""# ep020 master v4 (1080p) — build report

## Outputs
- Final v4: `delivery/ep020-master-1080p-v4.mp4` sha256 `{sha(final)}` ({final.stat().st_size} bytes)
- SRT v4: `delivery/ep020-subtitles-v4.srt` (8 cues; only cue 3/5/7 ends moved)
- v1 file KEPT untouched: `delivery/ep020-master-1080p.mp4` sha256 `809eef0899017f99fb2902c04716541a82eddfb171019b68cb3a67c2dfc3cd10`
- v2 file KEPT untouched: `delivery/ep020-master-1080p-v2.mp4` sha256 `4cee901533df06157887a239a8aa94b02e9d4717704f6b02806a6bb87d093bb9`
- v3 file KEPT untouched: `delivery/ep020-master-1080p-v3.mp4` sha256 `{V3_SHA}`
- Script: `edit/build_ep020_master_v4.py` (this file)
- Remotion: v1 inputs backed up to `{backup}`; captions.json updated in place
  (3 word ends only); chunks `ep020-boxed-1080p-v4-chunk{{0,1,2}}.mp4`;
  boxed video-only v4 `edit/build1080p/boxed-video-only-v4.mp4` (27.10s)
- Audio reused EXACTLY from v3: `edit/build1080p/full-audio-v3.wav` (no re-mix)
- QC: contact sheet `edit/build1080p/qc-contact-v4.png`, grabs `edit/build1080p/qc-v4/`

## What changed vs v3 (ONLY the 1 remaining defect — Richard "sua di")
- 3 voice tails ran past their SRT v1 cue ends (measured on the v3 final,
  50ms envelope, 48k stereo — re-verified in step 0 of this script):
  - cue 3 "The Bap? Mochi?": voice ends ~6.60s (6.55s rms 0.0503, 6.60s 0.0000)
    -> cue end 6.40 -> 6.60s; word "Mochi?" endMs 6400 -> 6600.
  - cue 5 "The em muon chi goi em la gi?": voice ends ~13.85s
    -> cue end 13.72 -> 13.85s; word "gi?" endMs 13720 -> 13850.
  - cue 7 "Sep cai dau em!": voice ends ~22.24-22.25s
    -> cue end 22.03 -> 22.25s; word "em!" endMs 22030 -> 22250.
- No overlap created: next cues start 6.70 / 16.00 / 22.35s.
- Audio is BIT-IDENTICAL to v3 (decoded PCM sha match — see QC). Only the
  burned-in captions changed.

## Mechanism note (honest)
- In the Boxed template, pageByWords extends each page to
  min(next.startMs, endMs+500ms), so the 3 pages were already VISIBLE past
  the voice ends in v3 (Mochi? page to 6.70, "la gi?" page to 14.22, "em!"
  page to 22.35). The visible defect was the accent HIGHLIGHT leaving the
  last word 0.13-0.23s before the voice ended, plus the SRT cue ending early
  in players that use the .srt. v4 fixes both: the highlight now stays on
  the last word until the voice ends, and the SRT matches. QC checks the
  orange accent (#F59E0B) still present on the last word at 6.55 / 13.80 /
  22.20s in v4 (and absent at the same frames in v3).

## Specs (measured)
- Duration: {fdur:.2f}s, 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz stereo.
- Loudnorm measure on final v4: see build log.
- Audio: identical to v3 (PCM sha match).

## QC
- ffprobe final v4: see build log above.
- Audio v4 == v3 bit-identical (decoded 48k stereo s16 PCM sha match).
- Energy per shot + silent zones / chuckle / laugh zones: see build log above
  (asserts passed: silent zones 0.0000, chuckle audible 19.95-20.75 and done
  by 20.75s, My line present, final laugh present, speech present in all 8
  dialogue windows incl. the 3 extended tails).
- Accent highlight present on the last word at 6.55 / 13.80 / 22.20s in v4,
  absent at the same frames in v3 (pixel counts in build log).
- Frame means: see build log above (black tail ~0; joins included).
- Contact sheet v4: edit/build1080p/qc-contact-v4.png (row1 mids, row2
  cut-pre, row3 cut-post) — inspect visually; tail grabs in edit/build1080p/qc-v4/.
- Bottom-edge remnant check on final v4: blue-dot = 0 at all 5 shots.
- SRT v4 validated: 8 cues, <=2 lines/cue, no overlap, all inside 27.5s,
  UTF-8 no BOM; only the 3 end timestamps differ from v1.
- v1/v2/v3 masters NOT overwritten or deleted; no commit/push, no posting.
"""
(WORK / "build-report-v4.md").write_text(report)
print(report)
print("EP020 MASTER V4 BUILD DONE")
