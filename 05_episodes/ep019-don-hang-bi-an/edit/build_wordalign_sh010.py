"""Wordalign dub for ep018 sh010 take003: clone ThaoMyVeo over native take003.

Method (proven ep008-ep017, Richard-approved; adapted from ep016
build_wordalign_sh020.py):
- Native phrase windows measured by ENERGY envelope (48kHz stereo, 0.05s
  buckets) on the native take; Whisper word timestamps only for word
  ORDER/count (Whisper smeared the line to 2.10-3.62; energy proves the
  true windows below). Two phrases, clean silence gap 1.85-2.30s:
  P1 "Ủa?" 1.55-1.85,
  P2 "Mình có đặt gì đâu ta?" 2.30-4.35.
  Spectral check: P1 burst (1.55-1.85) has F0 ~246 Hz, centroid 1216 Hz,
  ZCR 0.028 -> voiced female speech, not a box thud. Tail energy 5.0-7.5s
  has no F0 (ac 0.13-0.21) and Whisper hears nothing there -> box rustle,
  not voice; it is muted with the native track.
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep018-dub-sh010:
  /home/hatch/workspace/colab-t4-test/ep018-dub-sh010/thaomy-ep018-sh010.wav
  (3.44s, 48kHz mono). Whisper base hears "Uo! Mình có đặt gì đâu ta?"
  ("Ủa"->"Uo" is the known Whisper artifact on clone voice). TTS structure:
  P1 0.00-0.42, pause 0.42-1.40, P2 1.38-3.02, trailing silence to 3.44.
- P1 TTS 0.42s -> native 0.30s (atempo 1.400). P2 TTS 1.64s -> native 2.05s
  (atempo 0.800). Both ratios inside the ep011 proven range (0.60x-1.70x).
- Gain +4dB on the clone (native speech is ~1.5-2x louder than the raw
  TTS); aligned peak checked < 0.99.
- Output: video copy from take003, audio replaced entirely by the clone
  mono 48kHz AAC 192k track. Native audio is muted completely per
  ai_sitcom_dubbing skill + ep014 method. No lip-sync work (nobody on
  screen; My speaks off-screen). No adelay: the aligned track is placed
  sample-accurately with numpy (an earlier ffmpeg adelay attempt misplaced
  both phrases, so it was discarded).
"""
import hashlib
import json
import pathlib
import subprocess
import wave

import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep018-don-hang-bi-an")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh010-take003.mp4"
TTS = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep018-dub-sh010/thaomy-ep018-sh010.wav")
OUT = GEN / "sh010-take003-dubbed.mp4"
SR = 48000
DUR = 7.85  # take003 video duration
GAIN = 10 ** (4.0 / 20)  # +4dB

# (label, native window start/end, TTS slice start/end, atempo)
PHRASES = [
    ("P1 Ua?", 1.55, 1.85, 0.00, 0.42, 0.42 / 0.30),
    ("P2 Minh co dat gi dau ta?", 2.30, 4.35, 1.38, 3.02, 1.64 / 2.05),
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


def write_wav_s16(path, data):
    w = wave.open(str(path), "wb")
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(data, -1, 1) * 32767).astype(np.int16).tobytes())
    w.close()


assert VIDEO.exists(), f"missing video {VIDEO}"
assert TTS.exists(), f"missing TTS wav {TTS}"
vinfo = probe(VIDEO)
print(f"video: {vinfo['streams'][0]['width']}x{vinfo['streams'][0]['height']} "
      f"dur={float(vinfo['format']['duration']):.2f}s")

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []
for label, ns, ne, ts, te, atempo in PHRASES:
    pad = 0.05
    s0, s1 = max(0.0, ts - pad), te + pad
    raw = WORK / f"tts-{label.split()[0]}-raw.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(TTS),
         "-af", f"atrim={s0:.2f}:{s1:.2f},asetpts=PTS-STARTPTS,atempo={atempo:.3f},aresample=48000",
         "-c:a", "pcm_s16le", str(raw)])
    d = read_wav_f32(raw)
    lead_pad = int(round((ts - s0) / atempo * SR))
    if lead_pad > 0:
        d = d[lead_pad:]
    target_len = int(round((ne - ns) * SR))
    if len(d) > target_len:
        d = d[:target_len]
    elif len(d) < target_len:
        d = np.concatenate([d, np.zeros(target_len - len(d), dtype=np.float32)])
    d = d * GAIN
    o0 = int(round(ns * SR))
    full[o0:o0 + target_len] += d
    stretch = (ne - ns) / (te - ts)
    report.append(f"{label}: native {ns:.2f}-{ne:.2f}s ({ne-ns:.2f}s) <- "
                  f"TTS {ts:.2f}-{te:.2f}s ({te-ts:.2f}s) stretch {stretch:.3f}x "
                  f"(atempo {atempo:.3f}), placed at {ns:.2f}s")
    print(" ", report[-1])

peak = float(np.abs(full).max())
print(f"aligned track: {len(full)/SR:.2f}s peak={peak:.3f} (gain +4dB applied)")
assert peak < 0.99, "aligned track clips"

buckets = np.array([float(np.sqrt(np.mean(full[i*4800:(i+1)*4800] ** 2)))
                    for i in range(int(len(full) / 4800))])
for i, b in enumerate(buckets):
    t = i / 10
    inside = any(ns - 0.1 <= t < ne + 0.1 for _, ns, ne, _, _, _ in PHRASES)
    if not inside and b > 0.005:
        print(f"WARNING: energy {b:.4f} outside phrase windows at {t:.1f}s")
print("outside-window energy max:",
      max([b for i, b in enumerate(buckets)
           if not any(ns - 0.1 <= i / 10 < ne + 0.1 for _, ns, ne, _, _, _ in PHRASES)],
          default=0.0))

aligned = WORK / "sh010-aligned.wav"
write_wav_s16(aligned, full)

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
(EDIT / "wordalign-sh010-report.md").write_text(
    "# ep018 sh010 take003 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS: {TTS} (VieNeu v3 Turbo, clone ThaoMyVeo, session ep018-dub-sh010)\n"
    f"Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method.\n"
    "No lip-sync (off-screen voice). Onset verified by energy envelope, not Whisper.\n")
print("WORDALIGN SH010 DONE")
