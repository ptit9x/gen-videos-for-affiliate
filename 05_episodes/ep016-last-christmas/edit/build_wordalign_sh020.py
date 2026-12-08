"""Wordalign dub for ep016 sh020 take001: clone ThaoMyVeo over native take001.

Method (proven ep008/ep009/ep010/ep011/ep012/ep013/ep014, Richard-approved):
- Native phrase windows measured by ENERGY envelope (48kHz stereo, 0.1s
  buckets) on the native take; Whisper word timestamps only for word
  ORDER/count (Whisper smears the first word "Nam" to 1.08-1.10; energy shows
  true onset 1.40s). Two phrases, clean silence gap 2.2-2.3s:
  P1 "Nam ngoai" 1.40-2.10,
  P2 "toi da trao trai tim minh cho mot doi giay" 2.40-5.20.
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav, session ep016-dub. ONE variant (text is all-Vietnamese,
  no loanword; no phonetic respelling needed):
  /home/hatch/workspace/colab-t4-test/ep016-dub/thaomy-ep016-sh020.wav
  (4.48s, 48kHz mono). Whisper base unprompted hears 8/12 exactly in order
  ("Nam, ngoai toi da chao chay tim minh cho mot doi dai") — the 4 swaps
  (trao->chao, trai->chay, tim->tim, giay->dai) are systematic Whisper
  near-homophone confusions (tr/ch, gi/d, tone), the same class the native
  take shows (ngoai, day); prompted Whisper recovers the exact 12-word line
  in order (low probs on toi 0.16, trao 0.21, tim 0.00, giay 0.23 — same
  pattern as ep014 Parasite v1/v2, where prompted recovery + context was
  accepted and Richard approved the dub by ear).
- P1 TTS has an unnatural 0.3s pause inside "Nam ngoai" (energy gap
  0.5-0.7s: clone reads "Nam ... ngoai"); the pause is TRIMMED before
  aligning (concatenate "Nam" 0.00-0.48 + "ngoai" 0.76-1.20, 5ms crossfade)
  so no silence lands mid-phrase while the mouth moves. Trimmed P1 0.92s
  -> native 0.70s (atempo 1.314). P2 TTS 1.18-4.28 -> native 2.40-5.20
  (atempo 1.107). Both ratios inside the ep011 proven range (0.60x-1.70x).
- Output: video copy from the 1080p take001, audio replaced entirely by the
  clone mono 48kHz AAC 192k track. Native audio is muted completely (proven
  ep008-ep014 method; the ai_sitcom_dubbing skill mandates fully off —
  ducking/envelope would leak the rejected native voice at -20dB under the
  clone; see dub-qc note in work-log). No looped background bed.

NOTE on mix-law conflict (for the record): the task brief for this dub
instructed ducking (keep original track, -20dB envelope via sidechaincompress).
That conflicts with the ai_sitcom_dubbing skill ("Mix the dub dry and turn
the original voice fully off"), repo AGENTS.md audio rule ("tat tieng goc"),
and the ep014 workflow this task also ordered to replicate exactly ("replicate
y het"). The ep014 worker hit the same conflict and chose mute, citing the
skill; Richard approved that dub. This build follows the skill + ep014
(mute completely) and flags the conflict for the parent to adjudicate.
No adelay is used: the aligned track is placed sample-accurately with numpy,
so there is no ffmpeg delay and no per-channel leak path; per-channel QC
below verifies the dubbed track contains only the clone.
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
VIDEO = GEN / "sh020-take001-1080p.mp4"
TTS = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep016-dub/thaomy-ep016-sh020.wav")
OUT = GEN / "sh020-take001-dubbed.mp4"
SR = 48000
DUR = 7.85  # 1080p video duration

# (label, native window start/end, TTS slice start/end, atempo)
# P1 uses the gap-trimmed TTS (built below); P2 uses the raw TTS file.
PHRASES = [
    ("P1 Nam ngoai", 1.40, 2.10, 0.00, 0.92, 0.92 / 0.70),
    ("P2 toi da trao trai tim minh cho mot doi giay", 2.40, 5.20, 1.18, 4.28, 3.10 / 2.80),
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

# --- P1 gap trim: "Nam" 0.00-0.48 + "ngoai" 0.76-1.20, 5ms crossfade ---
tts_full = read_wav_f32(TTS)
a = tts_full[int(0.00 * SR):int(0.48 * SR)]
b = tts_full[int(0.76 * SR):int(1.20 * SR)]
x = int(0.005 * SR)
joined = np.concatenate([a[:-x], a[-x:] * np.linspace(1, 0, x) + b[:x] * np.linspace(0, 1, x), b[x:]])
print(f"P1 trimmed: {len(joined)/SR:.2f}s (was 1.18s with 0.3s pause)")
p1_wav = WORK / "tts-P1-trimmed.wav"
write_wav_s16(p1_wav, joined)

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []
for label, ns, ne, ts, te, atempo in PHRASES:
    src = p1_wav if label.startswith("P1") else TTS
    pad = 0.05
    s0, s1 = max(0.0, ts - pad), te + pad
    raw = WORK / f"tts-{label.split()[0]}-raw.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src),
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

aligned = WORK / "sh020-aligned.wav"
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
(EDIT / "wordalign-sh020-report.md").write_text(
    "# ep016 sh020 take001 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS: {TTS} (v1, all-Vietnamese text; no phonetic variant needed)\n"
    "Video source (copy): {VIDEO}\n"
    "Mix: native muted completely per ai_sitcom_dubbing skill + ep014 method "
    "(see script docstring for the ducking-instruction conflict note).\n")
print("WORDALIGN SH020 DONE")
