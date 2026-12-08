# ep018 sh040 (paper shot) — dub QC (clone ThaoMy)

- Source: sh040 is a SILENT STILL in master v1 (paper shot, no person on
  screen, My speaks off-screen). There is NO native voice to mute — the
  clone goes over silence, dry. This is Change 1 of the master-v2 rebuild.
- Line: "Khoan... không cho đổi trả là sao?" (7 words, verbatim).
- TTS: VieNeu v3 Turbo, Colab T4 session `ep018-dub-sh040` (created, used,
  stopped — slot freed), clone `ThaoMyVeo` enrolled from
  `chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav`.
  File: `colab-t4-test/ep018-dub-sh040/thaomy-ep018-sh040.wav`
  (2.88s, 48kHz mono). Ellipsis kept exactly as written — no fallback
  needed. Build script: `edit/build_wordalign_sh040.py`.
- Output: `edit/wordalign-sh040/sh040-segment-audio.wav`
  sha256 `116bcdd463515292c65c6f3938b7eede04ceec124c9bee655a29cebf9eaa75b8`
  4.00s, 48kHz STEREO, pcm_s16le. The rebuild agent uses this file as the
  sh040 segment's audio track.

## Timing (energy envelope, 48kHz, 0.05s buckets)

- TTS structure: leading silence 0.00–0.10s, "Khoan..." **0.10–0.45s**,
  hesitation pause 0.50–1.00s (the "..." is a real ~0.5s pause,
  rms 0.004–0.016), "không cho đổi trả là sao?" **1.00–2.40s**, trailing
  silence 2.45–2.88s. First |x|>0.02 at 0.104s, last at 2.410s
  (speech span 2.31s).
- Placement: TTS slice 0.05–2.45s (2.40s) at offset 0.35s in the 4.0s
  segment → speech onset **~0.40s**, speech end **~2.75s**, trailing beat
  ~1.25s. No atempo (0.40 + 2.40 = 2.80s < 3.8s — natural speed kept).
  Gain +4dB on the clone (same as sh010/sh020). Placed sample-accurately
  with numpy (no adelay). No lip sync needed (off-screen voice).

## QC on the segment audio

- Whisper base, prompted with the line: **all 7 words, correct order**
  ("Khoan... không cho đổi trả là sao?").
- Whisper base, unprompted: 6/7 — hears "Hoàng không cho đổi trải là
  sao?" (misses short "Khoan..." as "Hoàng", and "trả" as "trải" — the
  known trả/trải homophone artifact, same class as sh010's unprompted
  miss of "Ủa?" and đặt/đạt). Energy envelope confirms "Khoan..." is
  present at full level (0.4–0.7s rms 0.38–0.52) in the right window.
- Energy envelope of the segment (`envelope_check.py`, 0.1s buckets):
  sound ONLY in 0.4–2.7s; silence (below 0.005) everywhere else —
  0.00–0.35s and 2.75–4.00s. The 0.8–1.3s dip (rms 0.007–0.027) is the
  "..." hesitation pause inside the line, not silence elsewhere.
- Peak: **0.934 per channel (< 0.99)**. NOTE for the rebuild agent: a
  naive `ffmpeg -ac 1` downmix of this dual-mono stereo reads peak
  1.3202 — ffmpeg's stereo→mono mix scales by √2, so it is NOT clipping
  in the delivered stereo file. Use the stereo track as-is; if a mono
  mix is ever needed, downmix with `volume=0.5` (or pan 0.5/0.5).
- Corr segment vs TTS slice (gain +4dB only): **+1.000000** (placement is
  exactly the TTS slice).
- F0: segment line median **276 Hz** vs TTS line median **276 Hz**
  (identical — no atempo, no pitch shift; same audio). TTS voiced-frame
  F0 median 273 Hz, range 182–338 Hz (same measurement, finer window).

QC: PASS. Awaiting the owner's listen.
