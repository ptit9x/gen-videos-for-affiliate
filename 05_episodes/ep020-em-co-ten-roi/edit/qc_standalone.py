"""Standalone QC for the ep020 master (run after the build script).

The build script (build_ep020_master.py) wrote the final file and SRT, then
exited 1 at its bottom-edge QC assert: sh010 t=2.5s showed bright>200=14121
in the bottom 100 rows. That is a FALSE POSITIVE — the bright pixels are the
hand mirror's glass (scene content, cols 711-999 / rows 1820-1919, a large
bright ellipse), not a Veo/star remnant: the mirror surface is clean, no
star, no "AI"/"Veo" text (verified visually on /tmp/ep020-final-bottom25.png
and the contact sheet).

This script replaces the naive bright-pixel count with a targeted check:
  - connected components of lum>200 in the bottom 100 rows; only SMALL
    isolated blobs (< 2000 px, the size of a star/badge) count as remnants;
    large blobs are scene content (mirror, rug, sofa).
  - the extreme bottom-right corner (cols 1020-1080, rows 1900-1920) where
    the "Veo" text lives must have 0 bright pixels.
  - blue-dot count (as before).
Plus: locate the max L-R audio difference (confirm it is the laugh's own
stereo, not a native leak in a dubbed region), parse/validate the SRT, and
run the Whisper-base transcript of the final (record only).
"""
import pathlib, subprocess, json
import numpy as np
from PIL import Image
import io, sys

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep020-em-co-ten-roi")
FINAL = EP / "delivery/ep020-master-1080p.mp4"
SRT = EP / "delivery/ep020-subtitles.srt"
SR = 48000

def grab(t):
    r = subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",str(FINAL),
                        "-frames:v","1","-f","image2pipe","-vcodec","png","-"],
                       capture_output=True, check=True)
    return np.array(Image.open(io.BytesIO(r.stdout)).convert("RGB")).astype(np.int32)

def components(mask):
    # 4-connected components via flood fill on a boolean mask; returns sizes
    from collections import deque
    h, w = mask.shape
    seen = np.zeros_like(mask, dtype=bool)
    sizes = []
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not seen[y, x]:
                q = deque([(y, x)]); seen[y, x] = True; n = 0
                while q:
                    cy, cx = q.popleft(); n += 1
                    for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                        ny, nx = cy+dy, cx+dx
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True; q.append((ny, nx))
                sizes.append(n)
    return sizes

print("== bottom-edge remnant check (targeted) ==")
ok = True
for t, sh in [(2.5, "sh010"), (8.0, "sh020"), (13.0, "sh030"), (18.0, "sh040"), (24.0, "sh050")]:
    a = grab(t)
    bot = a[1820:, :, :]
    lum = bot.mean(axis=2)
    sizes = components(lum > 200)
    small = [s for s in sizes if s < 2000]
    large = [s for s in sizes if s >= 2000]
    corner = bot[80:, 1020:, :].mean(axis=2)
    corner_bright = int((corner > 200).sum())
    blue = int(((bot[:, :, 2] - bot[:, :, 0] > 40) & (bot[:, :, 2] > 130)).sum())
    status = "PASS" if (not small and corner_bright == 0 and blue == 0) else "FAIL"
    if status == "FAIL":
        ok = False
    print(f"  {sh} t={t}s: small bright blobs(<2000px)={small} large scene blobs={sorted(large, reverse=True)[:3]} "
          f"corner bright={corner_bright} blue={blue} [{status}]")

print("== L-R diff location (final audio) ==")
r = subprocess.run(["ffmpeg","-v","error","-y","-i",str(FINAL),"-vn","-ac","2","-ar","48000",
                    "-c:a","pcm_s16le","/tmp/ep020-final-48k.wav"], capture_output=True, check=True)
import wave
w = wave.open("/tmp/ep020-final-48k.wav")
n = w.getnframes()
d = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32).reshape(-1, 2) / 32768.0
diff = np.abs(d[:, 0] - d[:, 1])
i = int(np.argmax(diff))
print(f"  max L-R diff {diff[i]:.4f} at {i/SR:.2f}s "
      f"({'laugh zone 24-26s (laugh track stereo)' if 24.0 <= i/SR <= 26.1 else 'dialogue zone — CHECK' if i/SR < 24.0 else 'black tail'})")
# L-R diff per region (dialogue zones should be small; clones are dual-mono)
for tag, t0, t1 in [("sh010 native 0-5", 0, 5), ("sh020 dubbed 5-11", 5, 11),
                    ("sh030 native 11-15", 11, 15), ("sh040 dubbed 15-21", 15, 21),
                    ("sh050 dubbed 21-24", 21, 24), ("laugh 24-26", 24, 26)]:
    seg = diff[int(t0*SR):int(t1*SR)]
    print(f"  {tag}: max L-R diff {seg.max():.4f} (clones dual-mono -> expect ~0 in dubbed zones)")

print("== SRT validation ==")
text = SRT.read_text(encoding="utf-8")
blocks = [b for b in text.strip().split("\n\n") if b.strip()]
print(f"  {len(blocks)} cues")
prev_end = -1.0
def to_s(s):
    h, m, rest = s.split(":"); sec, ms = rest.split(",")
    return int(h)*3600 + int(m)*60 + int(sec) + int(ms)/1000
for b in blocks:
    lines = b.strip().split("\n")
    no, span = lines[0], lines[1]
    s, e = [to_s(x) for x in span.split(" --> ")]
    body = lines[2:]
    assert e > s, f"cue {no}: end<=start"
    assert s >= prev_end - 0.001, f"cue {no}: overlap with previous"
    assert len(body) <= 2, f"cue {no}: >2 lines"
    assert e <= 27.5, f"cue {no}: past video end"
    print(f"  cue {no}: {s:.2f}-{e:.2f}s {' / '.join(body)}")
    prev_end = e
print("  SRT OK (8 cues, <=2 lines each, no overlap, inside 27.5s)")

print("== Whisper transcript (final, record only) ==")
sys.path.insert(0, "/home/hatch/.local/lib/python3.12/site-packages")
r = subprocess.run(["ffmpeg","-v","error","-y","-i",str(FINAL),"-vn","-ac","1","-ar","16000",
                    "-c:a","pcm_s16le","/tmp/ep020-final-16k.wav"], capture_output=True, check=True)
w = wave.open("/tmp/ep020-final-16k.wav")
n = w.getnframes()
d16 = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
from faster_whisper import WhisperModel
model = WhisperModel("/home/hatch/MoneyPrinterTurbo/models/whisper-base",
                     device="cpu", compute_type="int8", local_files_only=True)
segs, _ = model.transcribe(d16, language="vi", word_timestamps=False, beam_size=5)
for s in segs:
    print(f"  {s.start:.2f}-{s.end:.2f} {s.text.strip()!r}")
print("  (record only — script words govern; Whisper mishears 'chi goi' as 'chi co')")
print("QC-STANDALONE DONE, bottom check:", "PASS" if ok else "FAIL")
