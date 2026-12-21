"""Wordalign dub for ep029 sh050 take001: clone ThaoMyVeo over native take001.

Method (proven ep027 sh050/sh060, Richard-approved; see
05_episodes/ep027-nhan-chung/edit/build_wordalign_sh050.py):
- Native cluster windows measured by ENERGY envelope (48kHz stereo,
  0.02s buckets) on native take001; Whisper word timestamps only for word
  ORDER/count (Whisper smears the first word across leading silence).
  Main sentence (16 words):
  A "Sang nay no tra du,"    0.10-1.18,
  B "ghi dung cau:"          1.44-2.18,
  C "Tra cho dua tinh toan," 2.54-3.60,
  D "roi chan toi."          3.94-4.78.
  (Native energy: onset 0.10s — 0.02-0.10s buckets rms 0.011-0.019 are room
  floor, jump 0.032 at 0.10s then 0.076 at 0.12s; Whisper "Sang" 0.00 =
  smear. Gaps: 1.20-1.42, 2.20-2.52, 3.62-3.92; tail after 4.78s quiet.
  Speaker verified visually: My's mouth open at 0.5/1.7/3.0/4.3s,
  dog's mouth closed in all checked frames.)
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep029-dub-sh050 (T4, stopped after download,
  no orphan). Cluster takes (natural speed, no TTS speed hack):
  /home/hatch/workspace/colab-t4-test/ep029-dub-sh050/thaomy-ep029-sh050-{a,b,c,d}.wav
  + full-line backup thaomy-ep029-sh050-full.wav.
  TTS speech spans are auto-measured here by the same energy method
  (0.02s buckets, threshold 0.01) — same measurement ep027 did by hand.
- Ratios (clone speech / native window): capped at atempo 1.15x per word
  (uniform per cluster, so every word's stretch is <=1.15x), NO truncation
  — loose lip sync is accepted over a distorted voice. Clusters are placed
  at 1.15x and allowed to OVERFLOW their mouth windows; cursor logic pushes
  a later cluster past its native onset if the previous one overflows.
- Output: video copy from take001 (720x1280), audio replaced entirely by
  the clone track. Native audio muted COMPLETELY (skill mandates fully
  off — ducking would leak the rejected native voice under the clone).
  No looped background bed. No adelay: the aligned track is placed
  sample-accurately with numpy, so no ffmpeg delay and no per-channel
  leak path.
- WAV: float32 with IEEE float header (format tag 3) written by struct —
  never float32 samples under a PCM header (that bug halved amplitude on
  four masters). Verified: bytes at offset 20 read 3, ffprobe reports
  pcm_f32le (not pcm_s32le), read-back diff vs mix is 0 and corr ~1.0.
"""
import hashlib
import json
import pathlib
import struct
import subprocess

import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep029-ban-vay-tien")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh050" / "sh050-take001.mp4"
TTS_DIR = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep029-dub-sh050")
OUT = GEN / "sh050" / "sh050-take001-dubbed.mp4"
SR = 48000
DUR = 8.00  # take001 video duration

# (label, native window start/end, TTS file)
CLUSTERS = [
    ("A Sang nay no tra du,", 0.10, 1.18, "thaomy-ep029-sh050-a.wav"),
    ("B ghi dung cau:", 1.44, 2.18, "thaomy-ep029-sh050-b.wav"),
    ("C Tra cho dua tinh toan,", 2.54, 3.60, "thaomy-ep029-sh050-c.wav"),
    ("D roi chan toi.", 3.94, 4.78, "thaomy-ep029-sh050-d.wav"),
]
ATEMPO = 1.15


def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print("FAILED:", " ".join(str(c) for c in cmd))
        print(r.stderr[-3000:])
        raise SystemExit(1)
    return r


def probe(p):
    return json.loads(run(["ffprobe", "-v", "quiet", "-print_format", "json",
                           "-show_format", "-show_streams", str(p)]).stdout)


def read_wav_f32(path):
    return np.frombuffer(subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(SR),
         "-f", "f32le", "-"], capture_output=True, check=True).stdout, dtype=np.float32)


def speech_span(path, thresh=0.01, bucket=0.02):
    """First/last bucket (seconds) whose RMS exceeds thresh — ep027 method."""
    d = read_wav_f32(path)
    n = int(bucket * SR)
    nb = len(d) // n
    rms = np.array([float(np.sqrt(np.mean(d[i * n:(i + 1) * n] ** 2)))
                    for i in range(nb)])
    idx = np.where(rms > thresh)[0]
    assert len(idx), f"no speech above {thresh} in {path}"
    return idx[0] * bucket, (idx[-1] + 1) * bucket


def write_wav_f32_ieee(path, data):
    """Write mono float32 WAV with a proper IEEE float header (format tag 3)."""
    data = np.asarray(data, dtype=np.float32)
    n = len(data)
    header = struct.pack("<4sI4s4sIHHIIHH4sI",
                         b"RIFF", 36 + n * 4, b"WAVE", b"fmt ", 16, 3, 1,
                         SR, SR * 4, 4, 32, b"data", n * 4)
    assert len(header) == 44
    with open(path, "wb") as f:
        f.write(header)
        f.write(data.astype("<f4").tobytes())


assert VIDEO.exists(), f"missing video {VIDEO}"
for _, _, _, tts in CLUSTERS:
    assert (TTS_DIR / tts).exists(), f"missing TTS wav {tts}"
vinfo = probe(VIDEO)
print(f"video: {vinfo['streams'][0]['width']}x{vinfo['streams'][0]['height']} "
      f"dur={float(vinfo['format']['duration']):.2f}s")

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []
placed = []
cursor = 0.0  # earliest time the next cluster may start (no overlap)
for label, ns, ne, tts in CLUSTERS:
    ts, te = speech_span(TTS_DIR / tts)
    pad = 0.05
    s0, s1 = max(0.0, ts - pad), te + pad
    raw = WORK / f"tts-sh050-{label.split()[0]}-raw.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(TTS_DIR / tts),
         "-af", f"atrim={s0:.2f}:{s1:.2f},asetpts=PTS-STARTPTS,atempo={ATEMPO:.3f},aresample=48000",
         "-c:a", "pcm_s16le", str(raw)])
    d = read_wav_f32(raw)
    lead_pad = int(round((ts - s0) / ATEMPO * SR))
    if lead_pad > 0:
        d = d[lead_pad:]
    start = max(ns, cursor)
    o0 = int(round(start * SR))
    full[o0:o0 + len(d)] += d
    end = start + len(d) / SR
    cursor = end
    placed.append((start, end))
    report.append(f"{label}: native {ns:.2f}-{ne:.2f}s ({ne-ns:.2f}s) <- "
                  f"TTS {ts:.2f}-{te:.2f}s ({te-ts:.2f}s) atempo {ATEMPO:.3f} "
                  f"(ratio {(te-ts)/(ne-ns):.3f}x, capped at 1.15), "
                  f"placed {start:.2f}-{end:.2f}s (overflow past mouth end "
                  f"{max(0.0, end-ne):.2f}s, start delay vs native "
                  f"{max(0.0, start-ns):.2f}s)")
    print(" ", report[-1])

peak = float(np.abs(full).max())
print(f"aligned track: {len(full)/SR:.2f}s peak={peak:.3f}")
assert peak < 0.99, "aligned track clips"

# Energy outside placed clusters must be exactly zero (native muted, no bed).
buckets = np.array([float(np.sqrt(np.mean(full[i*4800:(i+1)*4800] ** 2)))
                    for i in range(int(len(full) / 4800))])
outside = [b for i, b in enumerate(buckets)
           if not any(s - 0.05 <= i / 10 < e + 0.05 for s, e in placed)]
print(f"outside-window energy max: {max(outside):.6f} (must be 0.000000)")

aligned = WORK / "sh050-aligned.wav"
write_wav_f32_ieee(aligned, full)
print(f"wrote {aligned} ({aligned.stat().st_size} bytes)")

# --- Verify the WAV header: bytes at offset 20 must read 3 (IEEE float) ---
raw20 = aligned.read_bytes()[20:22]
tag = struct.unpack("<H", raw20)[0]
print(f"WAV format tag at offset 20: {tag} (must be 3)")
assert tag == 3, f"bad WAV format tag {tag}"
ainfo = probe(aligned)
acodec = ainfo["streams"][0]["codec_name"]
print(f"ffprobe aligned wav codec: {acodec} (must be pcm_f32le, NOT pcm_s32le)")
assert acodec == "pcm_f32le", f"bad codec {acodec}"

# --- Read-back verification: decode written file, compare with in-memory mix ---
back = read_wav_f32(aligned)
assert len(back) == len(full), f"read-back length {len(back)} != mix {len(full)}"
diff = float(np.abs(back - full).max())
corr = float(np.corrcoef(back, full)[0, 1])
print(f"read-back: max abs diff={diff:.8f} (must be ~0), corr={corr:.6f} (must be ~1.0)")
assert diff < 1e-6, f"read-back diff too large {diff}"
assert corr > 0.999999, f"read-back corr too low {corr}"

run(["ffmpeg", "-v", "error", "-y", "-i", str(VIDEO), "-i", str(aligned),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     str(OUT)])
oinfo = probe(OUT)
print(f"DUBBED: {OUT} fmt={float(oinfo['format']['duration']):.2f}s")
for s in oinfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} " +
          (f"{s['width']}x{s['height']}" if s["codec_type"] == "video"
           else f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
print(f"  sha256: {hashlib.sha256(OUT.read_bytes()).hexdigest()}")
(EDIT / "wordalign-sh050-report.md").write_text(
    "# ep029 sh050 take001 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS dir: {TTS_DIR} (clusters a/b/c/d, VieNeu v3 Turbo Colab T4, "
    "session ep029-dub-sh050, ThaoMyVeo from ref-clip2.wav)\n"
    "Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method.\n"
    f"WAV: float32 IEEE tag 3 (offset 20 = {tag}), ffprobe {acodec}, "
    f"read-back max diff {diff:.8f}, corr {corr:.6f}.\n")
print("WORDALIGN SH050 DONE")
