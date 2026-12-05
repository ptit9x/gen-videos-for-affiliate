"""Wordalign dub for ep018 sh020 take001: clone ThaoMyVeo + sneeze SFX.

Method (same pattern as build_wordalign_sh010.py, adapted):
- take001 is COMPLETELY SILENT (Flow failed to create audio 3x), so there
  is NO native speech onset to measure with an energy envelope. Placement
  is from the VIDEO, frame by frame (24fps, face crop 2.00-2.75s):
  mouth closed through 2.25s; first parting frame 8 = 2.29s; mouth fully
  open "O" by ~2.46s; flinch (lean back) 3.4-4.0s. REVISION 2026-12-01
  18:19 (Richard: "hat xi xong moi ua chu" — sneeze must CLEARLY finish
  before the "Ua?"): v1 placed the voice at 2.29s, only 0.04s after the
  sneeze ended at 2.25s — they ran together with no beat, and the word
  came before the flinch. v2 places the voice at 3.40s, on the flinch,
  1.15s after the sneeze ends; the mouth stays open 2.29s to ~6s, so the
  word still lands inside the open-mouth window (gasp first, word after).
- TTS: VieNeu v3 Turbo on Colab T4, clone ThaoMyVeo enrolled from
  ref-clip2.wav (same setup as sh010, NO new enrollment), session
  ep018-dub-sh020:
  /home/hatch/workspace/colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav
  (0.80s, 48kHz mono). Whisper base hears "Ủa." [0.00-0.50]. Speech
  content measured by envelope (0.05s buckets): voiced 0.05-0.50s only
  (peak 0.324); trailing 0.50-0.80s is silence. Trimmed slice 0.05-0.50s
  (0.45s) placed at 2.29s -> voice 2.29-2.74s, inside the open-mouth
  window (2.29s to ~6s). No atempo needed (mouth stays open long).
- Sneeze SFX: Freesound "sneeze.wav" by jes5ika, CC0 (public domain),
  https://freesound.org/people/jes5ika/sounds/370761/ — single female
  sneeze, unedited, 1.706s. Preview mp3 downloaded (full WAV needs login).
  Envelope: main burst 0.70-1.05s + second burst 1.15-1.25s. Trimmed
  0.65-1.35s (0.70s) placed at 1.55s -> sneeze 1.55-2.25s, ending just
  before the mouth opens at 2.29s (story: sneeze from inside the box,
  she flinches, then says "Ủa?"). Gain 0.36 so its max bucket RMS
  (~0.18) matches the voice level; it reads as coming from inside the box.
- Gain +4dB on the clone voice (same as sh010); aligned peak checked < 0.99.
- Output: video copy from take001, audio = clone voice + sneeze SFX,
  mono 48kHz AAC 192k. No native audio to mute (clip was silent).
  Placed sample-accurately with numpy (no adelay — see sh010 lesson).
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
WORK = EDIT / "wordalign-sh020"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh020-take001.mp4"
TTS = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav")
SNEEZE = pathlib.Path("/tmp/sneeze/jes5ika-sneeze.mp3")
OUT = GEN / "sh020-take001-dubbed.mp4"
SR = 48000
DUR = 8.00  # take001 video duration
VOICE_GAIN = 10 ** (4.0 / 20)  # +4dB, same as sh010
SNEEZE_GAIN = 0.36
MOUTH_OPEN = 2.29  # first mouth-parting frame (24fps, frame 8 from 2.00s)
VOICE_AT = 3.40    # v2: voice on the flinch, 1.15s after sneeze ends (2.25s);
                   # mouth stays open 2.29s to ~6s, so lip-sync still holds
SNEEZE_AT = 1.55   # sneeze burst 1.55-2.25s, ends just before mouth opens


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
# SNEEZE mp3 may be gone from /tmp (v2 fallback reuses the committed trim)
vinfo = probe(VIDEO)
print(f"video: {vinfo['streams'][0]['width']}x{vinfo['streams'][0]['height']} "
      f"dur={float(vinfo['format']['duration']):.2f}s "
      f"streams={len(vinfo['streams'])} (expect video only — silent clip)")

full = np.zeros(int(DUR * SR), dtype=np.float32)
report = []

# --- voice: trim TTS voiced slice 0.05-0.50s, place at VOICE_AT ---
voice_raw = WORK / "tts-Ua-raw.wav"
run(["ffmpeg", "-v", "error", "-y", "-i", str(TTS),
     "-af", "atrim=0.05:0.50,asetpts=PTS-STARTPTS,aresample=48000",
     "-c:a", "pcm_s16le", str(voice_raw)])
vd = read_wav_f32(voice_raw) * VOICE_GAIN
o0 = int(round(VOICE_AT * SR))
full[o0:o0 + len(vd)] += vd
report.append(f'voice "Ủa?": TTS slice 0.05-0.50s ({len(vd)/SR:.2f}s) placed at '
              f'{VOICE_AT:.2f}s -> voice {VOICE_AT:.2f}-'
              f'{VOICE_AT + len(vd)/SR:.2f}s (v2: on the flinch 3.4-4.0s, '
              f'1.15s after sneeze ends 2.25s; mouth open 2.29s to ~6s)')
print(" ", report[-1])

# --- sneeze: trim burst 0.65-1.35s, gain, place at SNEEZE_AT ---
# The preview mp3 lived in /tmp (wiped since v1). The trimmed 0.70s burst
# is committed at WORK/"sneeze-trim.wav" — reuse it directly when the mp3
# is gone; it is exactly the audio v1 used (same trim, same gain).
sneeze_raw = WORK / "sneeze-trim.wav"
if SNEEZE.exists():
    run(["ffmpeg", "-v", "error", "-y", "-i", str(SNEEZE),
         "-af", "atrim=0.65:1.35,asetpts=PTS-STARTPTS,aresample=48000",
         "-c:a", "pcm_s16le", str(sneeze_raw)])
else:
    print(f"  (sneeze mp3 gone from /tmp — reusing committed {sneeze_raw})")
    assert sneeze_raw.exists(), f"missing sneeze trim {sneeze_raw}"
sd = read_wav_f32(sneeze_raw) * SNEEZE_GAIN
o1 = int(round(SNEEZE_AT * SR))
full[o1:o1 + len(sd)] += sd
report.append(f"sneeze: jes5ika burst 0.65-1.35s ({len(sd)/SR:.2f}s) gain "
              f"{SNEEZE_GAIN} placed at {SNEEZE_AT:.2f}s -> sneeze "
              f"{SNEEZE_AT:.2f}-{SNEEZE_AT + len(sd)/SR:.2f}s (ends just "
              f"before mouth opens at {MOUTH_OPEN:.2f}s)")
print(" ", report[-1])

peak = float(np.abs(full).max())
print(f"mixed track: {len(full)/SR:.2f}s peak={peak:.3f}")
assert peak < 0.99, "mixed track clips"

buckets = np.array([float(np.sqrt(np.mean(full[i*2400:(i+1)*2400] ** 2)))
                    for i in range(int(len(full) / 2400))])
windows = [(SNEEZE_AT, SNEEZE_AT + 0.70), (VOICE_AT, VOICE_AT + 0.45)]
outside = [(i / 20, b) for i, b in enumerate(buckets)
           if b > 0.005 and not any(ws - 0.05 <= i / 20 < we + 0.05
                                    for ws, we in windows)]
print("outside-window energy max:",
      max([b for _, b in outside], default=0.0))
for t, b in outside:
    print(f"WARNING: energy {b:.4f} outside windows at {t:.2f}s")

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
    "# ep018 sh020 take001 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS: {TTS} (VieNeu v3 Turbo, clone ThaoMyVeo, session ep018-dub-sh020)\n"
    f"Sneeze: {SNEEZE} (Freesound jes5ika sneeze.wav, CC0, "
    "https://freesound.org/people/jes5ika/sounds/370761/)\n"
    f"Video source (copy): {VIDEO}\n"
    "Mix: take001 was silent — no native audio to mute. Placement from video\n"
    "frames (mouth first parts at 2.29s), not from any audio onset.\n")
print("WORDALIGN SH020 DONE")
