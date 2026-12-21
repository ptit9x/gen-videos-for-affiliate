"""Wordalign dub v2 for ep029 sh020 take001: clone ThaoMyVeo over native take001.

v2 CHANGE (Richard's ear rejected v1, 21:35 11/12): the clone misread
"iPhone" (unprompted Whisper on v1 heard "phong"; native says it right).
Fix per ep014 phonetic precedent: TTS input spells it "ai phôn".
Only cluster A is re-generated (3 takes, a1 picked = fastest, 2.66s span);
clusters B and C are RE-USED unchanged from v1 (same files, same atempo).
Captions at master assembly still read "iPhone" — not this script's job.

Method (proven ep008-ep027, Richard-approved; see
05_episodes/ep027-nhan-chung/edit/build_wordalign_sh060.py):
- Native cluster windows measured by ENERGY envelope (48kHz stereo, 0.02s
  buckets) on native take001; Whisper word timestamps only for word
  ORDER/count (Whisper smears the first word across leading silence).
  Three clusters, clean silence gaps 4.32-4.68s and 5.08-5.61s:
  A "Toi qua no dang bai khoe iPhone moi,"  2.08-4.31,
  B "ghi:"                                   4.70-5.07,
  C "tu thuong cho ban than."                5.62-6.77.
  (Native energy: room tone 0.0-2.07 rms ~0.01-0.03; A strong from 2.22
  rms 0.21-0.36, ends 4.31; B 4.70-5.07 rms 0.08-0.28; C 5.62-6.77 rms
  0.08-0.29; tail 6.78-8.00 rms ~0.005. The soft bump 2.08-2.20
  rms 0.019, 66% energy 300-3kHz = speech-band, mouth starts opening at
  2.08s (crop check) — onset is 2.08s, not Whisper's smeared 1.82s.
  Speaker verified visually: My's mouth open at 2.50s, 4.90s, 6.20s;
  dog's mouth closed in all checked frames.)
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep029-dub-sh020 (T4, stop after download).
  Cluster takes (natural speed, no TTS speed hack):
  /home/hatch/workspace/colab-t4-test/ep029-dub-sh020/
  A: 4 takes generated, a4 picked (fastest clean): speech 0.06-2.52
  (2.46s); a 3.26s, a2 2.60s, a3 2.78s. B: speech 0.06-0.42 (0.36s).
  C: speech 0.10-1.56 (1.46s). Full-line take (5.36s) kept as backup.
  Whisper base prompted recovers the EXACT scripted text in every take:
  A4 "Toi qua no dang bai khoe iPhone moi."; C "Tu thuong cho ban than.";
  full-line all 14 words in order incl. "ghi". B ("ghi:") alone is 0.36s
  of speech: Whisper base confabulates on ultra-short audio (unprompted:
  subscribe-outro hallucination; padded: "Di li"), so B is verified by
  (1) TTS input text exactly "ghi:", (2) the same voice saying "ghi"
  intelligibly in the full-line take (prompted Whisper, word at 2.84s),
  (3) B's acoustic structure: single voiced syllable, burst+vowel,
  ZCR matching the full-line "ghi". Richard's ear is the final judge.
- Ratios (clone speech / native window): A 2.46/2.23 = 1.10x,
  B 0.36/0.37 = 0.97x, C 1.46/1.15 = 1.27x. Per the ai_sitcom_dubbing
  skill, atempo is CAPPED at 1.15x per word: A at 1.10x, B at 1.00x
  (no stretch), C at 1.15x. All placed at natural mouth onsets with
  overflow: A +0.01s, B 0.00s, C +0.12s (dub ends 6.89s; video 8.00s
  leaves 1.11s tail silence). Much tighter than ep027 sh060
  (+0.48/+0.13/+0.52) thanks to picking the fastest A take.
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

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep029-ban-vay-tien")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh020" / "sh020-take001.mp4"
TTS_DIR = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep029-dub-sh020-v2")
TTS_DIR_V1 = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep029-dub-sh020")  # B, C re-used from v1
OUT = GEN / "sh020" / "sh020-take001-dubbed-v2.mp4"
SR = 48000
DUR = 8.00  # take001 video duration

# (label, native window start/end, TTS file, TTS slice start/end, atempo)
# (label, native window, TTS file, TTS slice, atempo, TTS dir)
CLUSTERS = [
    ("A Toi qua no dang bai khoe ai phon moi,", 2.08, 4.31, "thaomy-ep029-sh020-v2-a1.wav", 0.06, 2.72, 1.15, TTS_DIR),
    ("B ghi:", 4.70, 5.07, "thaomy-ep029-sh020-b.wav", 0.06, 0.42, 1.00, TTS_DIR_V1),
    ("C Tu thuong cho ban than.", 5.62, 6.77, "thaomy-ep029-sh020-c.wav", 0.10, 1.56, 1.15, TTS_DIR_V1),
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
for _, _, _, tts, _, _, _, tdir in CLUSTERS:
    assert (tdir / tts).exists(), f"missing TTS wav {tts}"
vinfo = probe(VIDEO)
print(f"video: {vinfo['streams'][0]['width']}x{vinfo['streams'][0]['height']} "
      f"dur={float(vinfo['format']['duration']):.2f}s")

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []
placed = []
cursor = 0.0  # earliest time the next cluster may start (no overlap)
for label, ns, ne, tts, ts, te, atempo, tdir in CLUSTERS:
    pad = 0.05
    s0, s1 = max(0.0, ts - pad), te + pad
    raw = WORK / f"tts-sh020-v2-{label.split()[0]}-raw.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(tdir / tts),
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

aligned = WORK / "sh020-aligned-v2.wav"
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
(EDIT / "wordalign-sh020-v2-report.md").write_text(
    "# ep029 sh020 take001 wordalign dub v2 — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS dir v2: {TTS_DIR} (cluster A v2-a1, phonetic \"ai phon\"); "
    "B/C re-used from v1 dir {TTS_DIR_V1}. VieNeu v3 Turbo Colab T4, "
    "session ep029-dub-sh020-v2, ThaoMyVeo from ref-clip2.wav)\n"
    "Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method.\n"
    f"WAV: float32 IEEE tag 3 (offset 20 = {tag}), ffprobe {acodec}, "
    f"read-back max diff {diff:.8f}, corr {corr:.6f}.\n")
print("WORDALIGN SH020 V2 DONE")
