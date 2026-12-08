"""Wordalign dub for ep018 sh020 take002: clone ThaoMyVeo + sneeze SFX.

Adapted from build_wordalign_sh020.py (take001 v2). take002 is COMPLETELY
SILENT, so there is NO native speech onset to measure with an energy
envelope. Placement is from the VIDEO, frame by frame (24fps).

Measured timing for take002 (face crops, 24fps grids
edit/qc-take002/face-grid5-0-1.5s.png + mouth-strip2-0.25-0.67s.png):
- mouth closed 0.00-0.33s (frames n=0..8); first parting frame n=9 = 0.38s;
  mouth fully open "O" by ~0.67s; flinch (lean back, hand lift, eyes wide)
  develops ~1.0-2.5s and the wide-"O" surprised expression holds through
  the rest of the clip. The reaction is MUCH earlier than take001 (mouth
  opened 2.29s, flinch 3.4-4.0s).
- Consequence: the 0.70s sneeze CANNOT end before the mouth opens (it would
  have to start before 0.00s). The owner's rule ("hat xi xong moi ua chu")
  is about the VOICE: the sneeze must clearly finish, then a beat, then
  "Ua?". Same pattern as take001 v2 (gasp first, word later): sneeze
  0.05-0.75s, clear 1.25s beat, voice 2.00-2.45s on the flinch peak while
  the mouth is wide open. The gasp at 0.38s overlaps the sneeze tail —
  she hears the sneeze and gasps mid-sneeze, which is the natural order.
- TTS: REUSED from the take001 dub (NO new Colab session, NO new TTS):
  /home/hatch/workspace/colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav
  (VieNeu v3 Turbo, clone ThaoMyVeo, session ep018-dub-sh020, 0.80s).
  Voiced slice 0.05-0.50s (0.45s), gain +4dB, no atempo (mouth stays open
  long). Placed at 2.00s -> voice 2.00-2.45s.
- Sneeze SFX: REUSED the committed trim
  edit/wordalign-sh020/sneeze-trim.wav (Freesound "sneeze.wav" by jes5ika,
  CC0, https://freesound.org/people/jes5ika/sounds/370761/; burst
  0.65-1.35s of the source, 0.70s). The /tmp preview mp3 is gone; the trim
  is used directly (same audio as take001 v1/v2). Gain 0.36. Placed at
  0.05s -> sneeze 0.05-0.75s.
- Output: video copy from take002, audio = sneeze + clone voice, mono
  48kHz AAC 192k. No native audio to mute (clip was silent).
  Placed sample-accurately with numpy (no adelay — see sh010 lesson).
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import wave

import numpy as np

EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep018-don-hang-bi-an")
GEN = EP / "generated"
EDIT = EP / "edit"
WORK = EDIT / "wordalign-sh020-take002"
WORK.mkdir(parents=True, exist_ok=True)
VIDEO = GEN / "sh020-take002.mp4"
TTS = pathlib.Path("/home/hatch/workspace/colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav")
SNEEZE_TRIM = EDIT / "wordalign-sh020" / "sneeze-trim.wav"
OUT = GEN / "sh020-take002-dubbed.mp4"
SR = 48000
DUR = 8.00  # take002 video duration
VOICE_GAIN = 10 ** (4.0 / 20)  # +4dB, same as sh010 / take001
SNEEZE_GAIN = 0.36
MOUTH_OPEN = 0.38  # first mouth-parting frame (24fps, n=9)
VOICE_AT = 2.00    # voice on the flinch peak, 1.25s after sneeze ends;
                   # mouth wide "O" from ~0.67s, holds through the clip
SNEEZE_AT = 0.05   # sneeze 0.05-0.75s; gasp at 0.38s overlaps its tail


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
assert SNEEZE_TRIM.exists(), f"missing sneeze trim {SNEEZE_TRIM}"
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
              f'{VOICE_AT + len(vd)/SR:.2f}s (on the flinch peak, 1.25s after '
              f'sneeze ends 0.75s; mouth open 0.38s, wide "O" from ~0.67s)')
print(" ", report[-1])

# --- sneeze: committed trim (0.70s), gain, place at SNEEZE_AT ---
sneeze_raw = WORK / "sneeze-trim.wav"
shutil.copyfile(SNEEZE_TRIM, sneeze_raw)
sd = read_wav_f32(sneeze_raw) * SNEEZE_GAIN
o1 = int(round(SNEEZE_AT * SR))
full[o1:o1 + len(sd)] += sd
report.append(f"sneeze: jes5ika burst 0.65-1.35s ({len(sd)/SR:.2f}s) gain "
              f"{SNEEZE_GAIN} placed at {SNEEZE_AT:.2f}s -> sneeze "
              f"{SNEEZE_AT:.2f}-{SNEEZE_AT + len(sd)/SR:.2f}s (mouth first "
              f"parts at {MOUTH_OPEN:.2f}s, overlapping the sneeze tail — "
              f"she gasps on hearing it; the VOICE still comes 1.25s after "
              f"the sneeze ends, per the owner's rule)")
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

aligned = WORK / "sh020-take002-aligned.wav"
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
(EDIT / "wordalign-sh020-take002-report.md").write_text(
    "# ep018 sh020 take002 wordalign dub — build report\n\n" + "\n".join(report) +
    f"\n\nOutput: {OUT}\nTTS: {TTS} (VieNeu v3 Turbo, clone ThaoMyVeo, session ep018-dub-sh020 — reused from take001 dub, no new Colab session)\n"
    f"Sneeze: {SNEEZE_TRIM} (Freesound jes5ika sneeze.wav, CC0, "
    "https://freesound.org/people/jes5ika/sounds/370761/)\n"
    f"Video source (copy): {VIDEO}\n"
    "Mix: take002 was silent — no native audio to mute. Placement from video\n"
    "frames (mouth first parts at 0.38s, wide O from ~0.67s, flinch ~1.0-2.5s),\n"
    "not from any audio onset.\n")
print("WORDALIGN SH020 TAKE002 DONE")
