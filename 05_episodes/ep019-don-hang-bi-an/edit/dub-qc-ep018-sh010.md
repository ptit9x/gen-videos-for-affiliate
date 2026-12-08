# ep018 sh010 take003 — dub QC (clone ThaoMy)

- Source: `generated/sh010-take003.mp4` (clip `3dac9e14…`, Veo 3.1 Lite,
  7.85s, 1080×1920, 24fps). Reverted box-only shot, no person on screen,
  My speaks off-screen.
- Line: "Ủa? Mình có đặt gì đâu ta?" (7 words, verbatim).
- TTS: VieNeu v3 Turbo, Colab T4 session `ep018-dub-sh010` (created, used,
  stopped — slot freed), clone `ThaoMyVeo` enrolled from
  `chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav`.
  File: `colab-t4-test/ep018-dub-sh010/thaomy-ep018-sh010.wav`
  (3.44s, 48kHz mono). Build script: `edit/build_wordalign_sh010.py`.
- Output: `generated/sh010-take003-dubbed.mp4`
  sha256 `7eb62d9621b441335ebc9ccdbeed3350ebf269a60f7fc433bc09369a1930256d`
  7.85s, 1080×1920, 24fps, AAC mono 48kHz. Video stream copied from take003.
  Native audio muted completely (mute, not ducking) per skill + ep014.

## Timing (energy envelope, 48kHz stereo, 0.05s buckets)

- Native speech windows (NOT Whisper timestamps — Whisper smeared the line
  to 2.10–3.62): P1 "Ủa?" **1.55–1.85s** (onset 1.55), gap 1.85–2.30,
  P2 "Mình có đặt gì đâu ta?" **2.30–4.35s**.
- P1 burst is voiced speech, not a box thud: F0 ~246 Hz, centroid 1216 Hz,
  ZCR 0.028. Tail energy 5.0–7.5s has no F0 and Whisper hears nothing
  there — box rustle, muted with the native track.
- Placement: P1 TTS 0.00–0.42 → native 1.55–1.85 (atempo 1.400);
  P2 TTS 1.38–3.02 → native 2.30–4.35 (atempo 0.800). Both ratios inside
  the ep011 proven range (0.60–1.70). Gain +4dB on the clone; aligned
  peak 0.946 (< 0.99). Placed sample-accurately with numpy (no adelay —
  an ffmpeg adelay attempt misplaced both phrases and was discarded).
- Note: the clone's P2 vowel onset lands ~0.09s after the window start
  (2.39 vs 2.30 — the "M" consonant is quiet); the phrase still fills the
  full 2.30–4.35 window. No lip sync needed (off-screen voice).

## QC on the dubbed clip

- Whisper base, prompted with the line: **all 7 words, correct order**
  ("Ủa? Mình có đặt gì đâu ta?").
- Whisper base, unprompted: 6/7 — misses short "Ủa?" (0.30s interjection,
  sped up 1.4×) and hears "đặt" as "đạt" (known đặt/đạt homophone
  artifact). Energy envelope confirms P1 is present at full level
  (1.6s 0.178, 1.7s 0.157) in the right window.
- Energy envelope of the dubbed clip: speech ONLY in 1.55–1.85 and
  2.30–4.35; silence (0.0000) everywhere else, including the 1.9–2.2 gap.
- Leak check (per-channel corr dubbed vs native): P1 L +0.028 / R +0.029,
  P2 L +0.002 / R +0.001 — native fully off, no leak.
- Corr dubbed vs aligned wav: +1.000 (mux is exactly the aligned track).
- F0: dubbed P1 204 Hz vs TTS P1 202 Hz; dubbed P2 frame values match
  the TTS P2 frame values (211–302 Hz contour preserved through atempo +
  AAC; median 258 vs 232 is only frame sampling on the higher "ta?" tail,
  not a pitch shift). Native P2 was 331 Hz — clearly a different voice.

QC: PASS. Awaiting the owner's listen.
