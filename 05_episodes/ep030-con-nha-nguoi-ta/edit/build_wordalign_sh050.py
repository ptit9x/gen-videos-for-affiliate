"""Wordalign dub for ep030 sh050 take001: clone ThaoMyVeo over native take001.

Method (proven ep027/ep029, Richard-approved):
- Native cluster windows measured by ENERGY envelope (48kHz stereo,
  0.02s buckets) on native take001; Whisper only for word order/count.
  A "Ten toi."                   0.04-0.80,
  B "Du tung thang ba trieu,"   1.78-3.18,
  C "chua rut dong nao."         3.52-4.50,
  D "De danh cho may lay chong." 5.42-6.70.
  (Pauses: 0.80-1.78, 3.18-3.52, 4.50-5.42; tail after 6.70 quiet.)
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep030-dub-sh050 (T4, stopped after download,
  no orphan). Takes chosen by speech span vs native window:
  a (0.68s/0.76s), b2 (1.58s/1.40s), c2 (1.10s/0.98s), d2 (1.82s/1.28s).
  (c rejected: Whisper base heard "su dung dong nao"; c2 heard
  "chua rut dong nao" correctly — intelligibility over exact fit.)
- Per-cluster atempo <= 1.15x, natural speed where it fits, NO truncation:
  A 1.00, B 1.08, C 1.10, D 1.15 (capped; overflows ~0.30s into the
  silent tail — precedent ep029 sh050 overflow +0.42s approved).
- Output: video copy from take001 (1080x1920), audio replaced entirely
  by the clone track. Native muted COMPLETELY (no ducking, no bed,
  no adelay — numpy sample-accurate placement).
- WAV: float32 IEEE header (format tag 3), verified offset-20 tag,
  ffprobe pcm_f32le, read-back diff 0 / corr ~1.0.
"""
import hashlib
import json
import pathlib
import struct
import subprocess

import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep030-con-nha-nguoi-ta")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh050" / "sh050-take001-1080p.mp4"
TTS_DIR = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep030-dub-sh050")
OUT = GEN / "sh050" / "sh050-take001-dubbed.mp4"
SR = 48000
DUR = 8.00

# (label, native start, native end, TTS file, atempo)
CLUSTERS = [
    ("A Ten toi.", 0.04, 0.80, "thaomy-ep030-sh050-a.wav", 1.00),
    ("B Du tung thang ba trieu,", 1.78, 3.18, "thaomy-ep030-sh050-b2.wav", 1.08),
    ("C chua rut dong nao.", 3.52, 4.50, "thaomy-ep030-sh050-c2.wav", 1.10),
    ("D De danh cho may lay chong.", 5.42, 6.70, "thaomy-ep030-sh050-d2.wav", 1.15),
]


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
    d = read_wav_f32(path)
    n = int(bucket * SR)
    nb = len(d) // n
    rms = np.array([float(np.sqrt(np.mean(d[i * n:(i + 1) * n] ** 2)))
                    for i in range(nb)])
    idx = np.where(rms > thresh)[0]
    assert len(idx), f"no speech above {thresh} in {path}"
    return idx[0] * bucket, (idx[-1] + 1) * bucket


def write_wav_f32_ieee(path, data):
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
for _, _, _, tts, _ in CLUSTERS:
    assert (TTS_DIR / tts).exists(), f"missing TTS wav {tts}"
vinfo = probe(VIDEO)
print(f"video: {vinfo['streams'][0]['width']}x{vinfo['streams'][0]['height']} "
      f"dur={float(vinfo['format']['duration']):.2f}s")

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []
placed = []
cursor = 0.0
for label, ns, ne, tts, atempo in CLUSTERS:
    assert atempo <= 1.15
    ts, te = speech_span(TTS_DIR / tts)
    pad = 0.05
    s0, s1 = max(0.0, ts - pad), te + pad
    raw = WORK / f"tts-sh050-{label.split()[0]}-raw.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(TTS_DIR / tts),
         "-af", f"atrim={s0:.2f}:{s1:.2f},asetpts=PTS-STARTPTS,atempo={atempo:.3f},aresample=48000",
         "-c:a", "pcm_s16le", str(raw)])
    d = read_wav_f32(raw)
    lead_pad = int(round((ts - s0) / atempo * SR))
    if lead_pad > 0:
        d = d[lead_pad:]
    start = max(ns, cursor)
    o0 = int(round(start * SR))
    full[o0:o0 + len(d)] += d
    end = start + len(d) / SR
    cursor = end
    placed.append((start, end))
    report.append(f"{label}: native {ns:.2f}-{ne:.2f}s ({ne-ns:.2f}s) <- "
                  f"TTS {tts} {ts:.2f}-{te:.2f}s ({te-ts:.2f}s) atempo {atempo:.2f} "
                  f"(ratio {(te-ts)/(ne-ns):.3f}x), "
                  f"placed {start:.2f}-{end:.2f}s (overflow past mouth end "
                  f"{max(0.0, end-ne):.2f}s, start delay vs native "
                  f"{max(0.0, start-ns):.2f}s)")
    print(" ", report[-1])

peak = float(np.abs(full).max())
print(f"aligned track: {len(full)/SR:.2f}s peak={peak:.3f}")
assert peak < 0.99, "aligned track clips"

buckets = np.array([float(np.sqrt(np.mean(full[i*4800:(i+1)*4800] ** 2)))
                    for i in range(int(len(full) / 4800))])
outside = [b for i, b in enumerate(buckets)
           if not any(s - 0.05 <= i / 10 < e + 0.05 for s, e in placed)]
print(f"outside-window energy max: {max(outside):.6f} (must be 0.000000)")

aligned = WORK / "sh050-aligned.wav"
write_wav_f32_ieee(aligned, full)
print(f"wrote {aligned} ({aligned.stat().st_size} bytes)")

tag = struct.unpack("<H", aligned.read_bytes()[20:22])[0]
print(f"WAV format tag at offset 20: {tag} (must be 3)")
assert tag == 3, f"bad WAV format tag {tag}"
ainfo = probe(aligned)
acodec = ainfo["streams"][0]["codec_name"]
print(f"ffprobe aligned wav codec: {acodec} (must be pcm_f32le)")
assert acodec == "pcm_f32le", f"bad codec {acodec}"

back = read_wav_f32(aligned)
assert len(back) == len(full)
diff = float(np.abs(back - full).max())
corr = float(np.corrcoef(back, full)[0, 1])
print(f"read-back: max abs diff={diff:.8f}, corr={corr:.6f}")
assert diff < 1e-6 and corr > 0.999999

run(["ffmpeg", "-v", "error", "-y", "-i", str(VIDEO), "-i", str(aligned),
     "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
     str(OUT)])
oinfo = probe(OUT)
print(f"DUBBED: {OUT} fmt={float(oinfo['format']['duration']):.2f}s")
for s in oinfo["streams"]:
    print(f"  {s['codec_type']}: {s['codec_name']} " +
          (f"{s['width']}x{s['height']}" if s["codec_type"] == "video"
           else f"ch={s.get('channels')} sr={s.get('sample_rate')}"))
sha = hashlib.sha256(OUT.read_bytes()).hexdigest()
print(f"  sha256: {sha}")
(EDIT / "wordalign-sh050-report.md").write_text(
    "# ep030 sh050 take001 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS dir: {TTS_DIR} (clusters a/b2/c2/d2, VieNeu v3 Turbo Colab T4, "
    "session ep030-dub-sh050, ThaoMyVeo from ref-clip2.wav)\n"
    f"Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method.\n"
    f"WAV: float32 IEEE tag 3 (offset 20 = {tag}), ffprobe {acodec}, "
    f"read-back max diff {diff:.8f}, corr {corr:.6f}.\n"
    f"SHA256: {sha}\n")
print("WORDALIGN SH050 DONE")
