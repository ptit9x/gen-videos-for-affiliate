# ep018 sh020 take002 — dub QC (clone ThaoMy + sneeze SFX)

- Source: `generated/sh020-take002.mp4` (clip `bd305adf…`, Veo 3.1 Lite,
  8.00s, 720×1280, 24fps). Clip is COMPLETELY SILENT — generated with
  audio off (Flow failed audio on the first attempt, refunded, retry
  succeeded). So there is NO native speech onset to measure — placement
  is from the VIDEO, frame by frame. Owner provisionally approved the
  first 3s of this take ("tạm được 3s đầu") and ordered the dub.
- Line: "Ủa?" (1 word, verbatim).
- TTS: REUSED from the take001 dub — NO new Colab session, NO new TTS.
  File: `colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav`
  (VieNeu v3 Turbo, clone `ThaoMyVeo`, session `ep018-dub-sh020`,
  0.80s, 48kHz mono). Whisper base hears "Ủa." [0.00-0.50]. Envelope:
  speech only 0.05–0.50s; trailing 0.50–0.80s is silence.
  Build script: `edit/build_wordalign_sh020_take002.py`.
- Sneeze SFX: REUSED the committed trim
  `edit/wordalign-sh020/sneeze-trim.wav` — Freesound "sneeze.wav" by
  jes5ika, **CC0 (public domain)**,
  https://freesound.org/people/jes5ika/sounds/370761/ — single female
  sneeze, 0.70s burst (0.65–1.35s of the source). The /tmp preview mp3
  is gone; the committed trim is used directly (same audio as take001).
- Output: `generated/sh020-take002-dubbed.mp4`
  sha256 `db53278209f52e63ecf3ddb431e0372e8ffcd26ca06633a5f1838c9fd6c8f6c2`
  8.00s, 720×1280, 24fps, AAC mono 48kHz. Video stream copied from take002.
  No native audio to mute (clip was silent).

## Placement (from video frames, 24fps)

Measured on take002 itself (NOT copied from take001 — the timing is
different). Evidence: `edit/qc-take002/face-grid5-0-1.5s.png` (frames
n=0..35) and `edit/qc-take002/mouth-strip2-0.25-0.67s.png` (frames n=6..16):

- Mouth closed 0.00–0.33s (frames n=0..8); first parting frame n=9 =
  0.38s; mouth fully open "O" by ~0.67s; flinch (lean back, hand lift,
  eyes wide) develops ~1.0–2.5s; the wide-"O" surprised expression holds
  through the rest of the clip.
- The reaction is MUCH earlier than take001 (mouth opened 2.29s, flinch
  3.4–4.0s). Consequence: the 0.70s sneeze CANNOT end before the mouth
  opens (it would have to start before 0.00s). The owner's rule
  ("hắt xì xong mới ủa chứ") is about the VOICE — the sneeze must
  clearly finish, then a beat, then "Ủa?" — and that rule IS kept, with
  the same gasp-first-word-later pattern as take001 v2:
- Sneeze: trimmed burst, gain 0.36, placed at 0.05s →
  sneeze 0.05–0.75s. The gasp at 0.38s overlaps the sneeze tail — she
  hears the sneeze and gasps mid-sneeze, which is the natural order.
- Voice: TTS slice 0.05–0.50s (0.45s), gain +4dB (same as sh010/take001),
  placed at 2.00s → voice 2.00–2.45s, on the flinch peak, 1.25s after
  the sneeze ends (a clearer beat than take001 v2's 1.15s), while the
  mouth is wide open. No atempo needed (mouth stays open long).
  Peak of mixed track 0.513 (< 0.99). Placed sample-accurately with
  numpy (no adelay).

## QC on the dubbed clip

- Whisper base, prompted with "Ủa?": hears **"Ủa"** (correct word; its
  [0.00-8.00] timestamp is smeared as usual — not used for placement).
  The sneeze is not transcribed as words.
- Energy envelope of the dubbed clip (0.1s buckets, 48kHz): sound ONLY
  in 0.1–0.7 (sneeze, two bursts) and 2.0–2.4 (voice); silence (below
  0.005) everywhere else, including the 1.25s beat 0.75–2.00s between
  sneeze and voice.
- Frame-by-frame boundary check (face crops at 1.90 / 2.00 / 2.10 / 2.30 /
  2.45s, `edit/qc-take002/lip-strip-1.9-2.45s.png`): mouth wide open "O"
  with wide eyes at ALL five checkpoints — the voice starts and runs
  entirely while the mouth is wide open. Lip sync confirmed.
- F0: TTS "Ủa?" median 174 Hz vs dubbed voice 174 Hz (identical — no
  atempo, no pitch shift; same audio). Corr dubbed voice window vs TTS
  slice: 0.999998 (mux is exactly the placed track).
- Note: the sneeze is a female human sneeze (the box's occupant in-story);
  same SFX as the take001 dub. If the owner wants it swapped, it is a
  one-line change in `build_wordalign_sh020_take002.py`.

QC: PASS. Awaiting the owner's listen.
