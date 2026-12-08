# ep018 sh020 take001 — dub QC (clone ThaoMy + sneeze SFX)

- Source: `generated/sh020-take001.mp4` (clip `8c966ea7…`, Veo 3.1 Lite,
  8.00s, 720×1280, 24fps). Clip is COMPLETELY SILENT — Flow failed to
  create audio 3 times (2× original prompt, 1× reworded without sneeze),
  all refunded; generated with audio off. So there is NO native speech
  onset to measure — placement is from the VIDEO, frame by frame.
- Line: "Ủa?" (1 word, verbatim).
- TTS: VieNeu v3 Turbo, Colab T4 session `ep018-dub-sh020` (created, used,
  stopped — slot freed), clone `ThaoMyVeo` enrolled from
  `chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav` (same setup as sh010,
  NO new enrollment).
  File: `colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav`
  (0.80s, 48kHz mono). Whisper base hears "Ủa." [0.00-0.50]. Envelope:
  speech only 0.05–0.50s (peak 0.324); trailing 0.50–0.80s is silence.
  Build script: `edit/build_wordalign_sh020.py`.
- Sneeze SFX: Freesound "sneeze.wav" by jes5ika, **CC0 (public domain)**,
  https://freesound.org/people/jes5ika/sounds/370761/ — single female
  sneeze, unedited, 1.706s. Preview mp3 used (full WAV needs Freesound
  login). Envelope: main burst 0.70–1.05s + second burst 1.15–1.25s.
- Output: `generated/sh020-take001-dubbed.mp4`
  sha256 `28fa66912b0f71a1277420d598fd9aed8f6eb1f08f9672afefacff2a9f44ba18`
  8.00s, 720×1280, 24fps, AAC mono 48kHz. Video stream copied from take001.
  No native audio to mute (clip was silent).

## Placement (from video frames, 24fps face crop 2.00–2.75s)

- Mouth closed through 2.25s; first parting frame = 2.29s; mouth fully
  open "O" by ~2.46s; flinch (lean back) 3.4–4.0s.
- Sneeze: trimmed burst 0.65–1.35s (0.70s), gain 0.36, placed at 1.55s →
  sneeze 1.55–2.25s, ending just before the mouth opens (story: sneeze
  from inside the box, she flinches, then says "Ủa?"). Gain set so its
  max bucket RMS (~0.18) matches the voice level — reads as coming from
  inside the box.
- Voice: TTS slice 0.05–0.50s (0.45s), gain +4dB (same as sh010), placed
  at 2.29s → voice 2.29–2.74s, inside the open-mouth window (2.29s to
  ~6s). No atempo needed (mouth stays open long). Peak of mixed track
  0.513 (< 0.99). Placed sample-accurately with numpy (no adelay).

## QC on the dubbed clip

- Whisper base, prompted with "Ủa?": hears **"Ủa"** (correct word; its
  [0.00-2.00] timestamp is smeared as usual — not used for placement).
  The sneeze is not transcribed as words.
- Energy envelope of the dubbed clip: sound ONLY in 1.60–2.15 (sneeze,
  two bursts) and 2.30–2.65 (voice); silence (0.0000) everywhere else,
  including the 2.15–2.30 gap between sneeze and voice.
- Frame-by-frame boundary check (face crops at 2.20 / 2.29 / 2.40 / 2.60 /
  2.74s): 2.20 mouth closed; 2.29 first parting; 2.40 open; 2.60 and 2.74
  wide "O" — the voice starts exactly as the mouth opens and runs while
  it is wide open. Lip sync confirmed.
- F0: TTS "Ủa?" median 186 Hz vs dubbed voice 181 Hz (no atempo, no
  pitch shift — 3% is frame-sampling noise). Corr dubbed voice window vs
  TTS slice: 0.999998 (mux is exactly the placed track).
- Note: the sneeze is a female human sneeze (the box's occupant in-story);
  a dog sneeze was not used — no clean free one was at hand, and a human
  sneeze reads as the comic beat. If the owner wants it swapped, it is a
  one-line change in `build_wordalign_sh020.py`.

QC: PASS. Awaiting the owner's listen.

## v2 (2026-12-01 18:19) — Richard: "hắt xì xong mới ủa chứ"

- v1 đặt giọng ở 2.29s, chỉ cách hắt xì (hết 2.25s) 0.04s — hai tiếng chạy
  dính nhau không có nhịp, và giọng đến trước lúc giật mình (3.4–4.0s).
- v2 dời giọng sang **3.40–3.85s** (đúng lúc ngả về sau, cách hắt xì
  1.15s); miệng vẫn mở 2.29s đến ~6s nên giọng vẫn nằm trong cửa sổ
  miệng mở (hít vào trước, nói sau). Hắt xì giữ nguyên 1.55–2.25s.
- File cùng tên `generated/sh020-take001-dubbed.mp4`, sha mới
  `f94ca48787f57beac387bdc6e61fe8b5a451c0a3f47c8526a47a831f124743a7`
  (v1 sha `28fa6691…` còn trong git commit `422f334`).
- Bee tự verify bằng envelope: tiếng chỉ ở 1.6–2.2s (hắt xì) và 3.4–3.8s
  (giọng), im hoàn toàn chỗ khác; peak 0.513, ngoài cửa sổ 0.0.
- Lưu ý kỹ thuật: file mp3 hắt xì trong `/tmp` đã mất (VM restart/cleanup)
  nên script v2 dùng lại `edit/wordalign-sh020/sneeze-trim.wav` đã commit
  (đúng audio v1 đã dùng) — đã sửa script có fallback, không cần tải lại.
