"""Wordalign dub for ep016 sh030 take001: clone ThaoMyVeo over native take001.

Method (proven ep008-ep014 + sh020, Richard-approved):
- Native phrase windows measured by ENERGY envelope (48kHz stereo, 0.1s
  buckets) on the native take; Whisper word timestamps only for word
  ORDER/count (Whisper smears the first word across leading silence).
  Two phrases, clean silence gap 2.3-2.6s:
  P1 "Sale bay muoi phan tram" 0.90-2.20,
  P2 "roi no het size" 2.70-3.70.
  (Native energy: speech 0.9-2.2 rms 0.14-0.33, gap 2.3-2.6 rms ~0.01,
  speech 2.7-3.7 rms 0.14-0.37; low floor ~0.02 elsewhere is room tone.)
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep016-dub-sh030.
  v1 (exact text): /home/hatch/workspace/colab-t4-test/ep016-dub-sh030/thaomy-ep016-sh030.wav
  (3.52s, 48kHz mono). Whisper base unprompted hears all 9 words in order
  ("Sao 70 phan cham, roi no het size") — garbles Sale->Sao, tram->cham
  are systematic Whisper near-homophone confusions on the clone (same class
  as sh020 trao->chao, giay->dai); prompted Whisper recovers 8/9 exactly
  (Sale stays "Sao", p=0.56 — the clone's vowel on the loanword is open).
  v2 (phonetic "Xeo ... size", same session) was REJECTED: unprompted
  Whisper heard WORSE ("xe 70% roi no het xay" — loses "bay muoi phan tram"
  detail and "size"->"xay"); prompted recovery forces both loanwords at
  p=0.00 (prompt hallucination, not acoustic evidence). v1 kept.
  No unnatural internal pause in v1 (unlike sh020's 0.3s pause inside
  "Nam ngoai"): energy shows a clean natural inter-phrase gap 1.5-1.8s
  only, and P1/P2 are sliced separately, so no gap trim is needed.
  TTS spans (Whisper words + energy): P1 0.00-1.50, P2 1.80-3.00.
- P1 TTS 1.50s -> native 1.30s (atempo 1.154). P2 TTS 1.20s -> native
  1.00s (atempo 1.200). Both ratios inside the ep011 proven range
  (0.60x-1.70x).
- Output: video copy from the 1080p take001, audio replaced entirely by the
  clone mono 48kHz AAC 192k track. Native audio is muted completely (proven
  ep008-ep014 + sh020 method; the ai_sitcom_dubbing skill mandates fully off
  — ducking/envelope would leak the rejected native voice under the clone).
  No looped background bed.

No adelay is used: the aligned track is placed sample-accurately with numpy,
so there is no ffmpeg delay and no per-channel leak path; per-channel QC
verifies the dubbed track contains only the clone.
"""
import hashlib
import json
import pathlib
import subprocess
import wave

import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep016-last-christmas")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh030-take001-1080p.mp4"
TTS = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep016-dub-sh030/thaomy-ep016-sh030.wav")
OUT = GEN / "sh030-take001-dubbed.mp4"
SR = 48000
DUR = 7.85  # 1080p video duration

# (label, native window start/end, TTS slice start/end, atempo)
PHRASES = [
    ("P1 Sale bay muoi phan tram", 0.90, 2.20, 0.00, 1.50, 1.50 / 1.30),
    ("P2 roi no het size", 2.70, 3.70, 1.80, 3.00, 1.20 / 1.00),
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
    raw = WORK / f"tts-sh030-{label.split()[0]}-raw.wav"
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
    o0 = int(round(ns * SR))
    full[o0:o0 + target_len] += d
    stretch = (ne - ns) / (te - ts)
    report.append(f"{label}: native {ns:.2f}-{ne:.2f}s ({ne-ns:.2f}s) <- "
                  f"TTS {ts:.2f}-{te:.2f}s ({te-ts:.2f}s) stretch {stretch:.3f}x "
                  f"(atempo {atempo:.3f}), placed at {ns:.2f}s")
    print(" ", report[-1])

peak = float(np.abs(full).max())
print(f"aligned track: {len(full)/SR:.2f}s peak={peak:.3f}")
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

aligned = WORK / "sh030-aligned.wav"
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
(EDIT / "wordalign-sh030-report.md").write_text(
    "# ep016 sh030 take001 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS: {TTS} (v1, exact text; phonetic v2 rejected — see script docstring)\n"
    "Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014/sh020 method.\n")
print("WORDALIGN SH030 DONE")
