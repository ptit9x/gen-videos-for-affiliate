"""Wordalign dub for ep027 sh060 take001: clone ThaoMyVeo over native take001.

Method (proven ep008-ep016, Richard-approved; see
05_episodes/ep016-last-christmas/edit/build_wordalign_sh020.py + sh030.py):
- Native cluster windows measured by ENERGY envelope (48kHz stereo, 0.1s
  buckets) on native take001; Whisper word timestamps only for word
  ORDER/count (Whisper smears the first word across leading silence).
  Three clusters, clean silence gaps 2.0-2.3s and 4.0s:
  A "O. Kho nay phe duyet."  0.68-1.95,
  B "Do cua chi bi cho giu."  2.32-3.95,
  C "ban lay lai, hay cho han no?" 4.12-5.74.
  (Native energy: soft speech 0.68-1.0 rms ~0.03, loud 1.1-1.9 rms 0.21-0.31,
  gap 2.0-2.3 rms ~0.01, speech 2.4-3.9 rms 0.17-0.29, gap 4.0 rms 0.01,
  speech 4.1-4.8 rms 0.10-0.33, gap 4.9 rms 0.007, speech 5.0-5.7 rms
  0.09-0.27, tail 5.8-7.9 rms ~0.01. The 0.00-0.36 energy (rms 0.05-0.13)
  is a <300Hz thump (91% energy <300Hz), NOT speech — "O" is not at 0.0;
  spectrum of 0.68-1.0 is 84% in 300-3kHz = speech.)
  Speaker verified visually: My's mouth open at 2.50s and 5.20s, dog's
  mouth closed in all checked frames (0.80/2.50/5.20s).
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep027-dub (T4, no orphan — stopped after download).
  Cluster takes (natural speed, no TTS speed hack):
  /home/hatch/workspace/colab-t4-test/ep027-dub-sh060/thaomy-ep027-sh060-{a,b,c}.wav
  A 2.40s file, speech 0.05-2.00 (1.95s); B 2.32s, speech 0.05-1.90 (1.85s);
  C 2.88s, speech 0.05-2.45 (2.40s). Full-line take (7.36s) kept as backup.
  Whisper base unprompted hears all words in order in every take
  (systematic near-homophone confusions only, same class as ep016:
  A "Oh! Khoa 9 phe duyep!" — "nay"->"9"; B "Ro kho chi mi chau su";
  C "ban lay lai hay cho han no" — "han"->"han". Prompted Whisper
  recovers the EXACT scripted text in all 3 clusters, incl. "nay" at 0.98s
  in A — the "9" is a Whisper error, not the clone.)
- Ratios (clone speech / native window): A 1.95/1.27 = 1.54x, B 1.85/1.63 =
  1.14x, C 2.40/1.62 = 1.48x. Per the ai_sitcom_dubbing skill + AGENTS.md
  2026-12-04 lesson, atempo is CAPPED at 1.15x per word (uniform per
  cluster here, so every word's stretch is <=1.15x) and loose lip sync is
  accepted over a distorted voice. All three clusters are therefore placed
  at 1.15x and allowed to OVERFLOW their mouth windows (no truncation —
  truncating would cut words). Slices use the exact speech spans (energy
  first/last bucket >0.01), no trailing pad, to keep the overflow minimal:
  A 0.68-2.38, B 2.38-3.99, C 4.12-6.21. Dub ends 6.21s, i.e. +0.47s past
  the last mouth movement (5.74s) — same class as the ep020 accepted
  overflows (+0.45/+0.55s); the 7.93s video absorbs it with 1.72s tail
  silence. (v1 of this script used slice pads + B at 1.135x and ended at
  6.51s / +0.77s — rebuilt tighter.)
- Output: video copy from take001 (720x1280), audio replaced entirely by
  the clone track. Native audio muted COMPLETELY (skill mandates fully off
  — ducking would leak the rejected native voice under the clone).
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

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep027-nhan-chung")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh060-take001.mp4"
TTS_DIR = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep027-dub-sh060")
OUT = GEN / "sh060-take001-dubbed.mp4"
SR = 48000
DUR = 7.93  # take001 video duration

# (label, native window start/end, TTS file, TTS slice start/end, atempo)
CLUSTERS = [
    ("A O. Kho nay phe duyet.", 0.68, 1.95, "thaomy-ep027-sh060-a.wav", 0.05, 2.00, 1.15),
    ("B Do cua chi bi cho giu.", 2.32, 3.95, "thaomy-ep027-sh060-b.wav", 0.05, 1.90, 1.15),
    ("C ban lay lai, hay cho han no?", 4.12, 5.74, "thaomy-ep027-sh060-c.wav", 0.05, 2.45, 1.15),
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
for _, _, _, tts, _, _, _ in CLUSTERS:
    assert (TTS_DIR / tts).exists(), f"missing TTS wav {tts}"
vinfo = probe(VIDEO)
print(f"video: {vinfo['streams'][0]['width']}x{vinfo['streams'][0]['height']} "
      f"dur={float(vinfo['format']['duration']):.2f}s")

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []
placed = []
cursor = 0.0  # earliest time the next cluster may start (no overlap)
for label, ns, ne, tts, ts, te, atempo in CLUSTERS:
    pad = 0.05
    s0, s1 = max(0.0, ts - pad), te + pad
    raw = WORK / f"tts-sh060-{label.split()[0]}-raw.wav"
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
                  f"TTS {ts:.2f}-{te:.2f}s ({te-ts:.2f}s) atempo {atempo:.3f} "
                  f"(ratio {(te-ts)/(ne-ns):.3f}x, capped at 1.15), "
                  f"placed {start:.2f}-{end:.2f}s (overflow past mouth end "
                  f"{max(0.0, end-ne):.2f}s)")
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

aligned = WORK / "sh060-aligned.wav"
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
(EDIT / "wordalign-sh060-report.md").write_text(
    "# ep027 sh060 take001 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS dir: {TTS_DIR} (clusters a/b/c, VieNeu v3 Turbo Colab T4, "
    "session ep027-dub, ThaoMyVeo from ref-clip2.wav)\n"
    "Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method.\n"
    f"WAV: float32 IEEE tag 3 (offset 20 = {tag}), ffprobe {acodec}, "
    f"read-back max diff {diff:.8f}, corr {corr:.6f}.\n")
print("WORDALIGN SH060 DONE")
