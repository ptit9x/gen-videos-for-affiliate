# ep017 master 1080p — build report

## Outputs
- Final: `delivery/ep017-master-1080p.mp4` sha256 `74516aefbc1b3198d51633f6a1958b137ed460501745a554b6931fad83e0c8ab`
- SRT: `delivery/ep017-subtitles.srt` (4 cues, UTF-8)
- Script: `edit/build_master_ep017.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p/` (segments, assembly, bounds.json, captions-PROBLEMS.txt,
  render-chunk*.log, qc-contact.png, qc/ mids + cut frames)
- Remotion inputs backed up to: `/home/hatch/workspace/remotion-captions-test/public-ep016-1080p-backup-2` (the ep016 1080p inputs)

## Sources (all dubbed clone ThaoMy, Richard approved 30/11 14:40)
- sh010 generated/sh010-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-6.43s (file already cut 1.5s tail per 09:05 order)
- sh020 generated/sh020-take002-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-6.3s
- sh030 generated/sh030-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-6.65s
- sh040 generated/sh040-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT) — trim 0-5.60s (Richard 30/11 15:16 "cat duoi di cho tu nhien": cat duoi im lang sau laugh track, master ket ~0.44s sau laugh)
- No end card, no title card (not ordered).
- Nominal total 24.98s (assembly measured 25.10s). Bounds: {'sh010': (0.0, 6.43), 'sh020': (6.43, 12.73), 'sh030': (12.73, 19.380000000000003), 'sh040': (19.380000000000003, 24.980000000000004)}

## Voice — ALL 4 SHOTS DUBBED CLONE ThaoMy (native muted completely)
- Richard ordered dubs for all 4: sh010 09:05, sh020 take002 14:30, sh030+sh040 14:30;
  approved all 4 dubs 14:40 ("ok do"). Native muted completely per ai_sitcom_dubbing
  skill + repo AGENTS.md (no ducking, no bed). Dub QC per shot in episode.yaml notes
  (Whisper 12/12, 12/12, 14/14, 10/10 words; per-channel corr ~0; F0 matches clone).

## Stage 1 commands (per segment)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,<crop>,scale=1080:1920:flags=lanczos,fps=30"
  -af "atrim=0:<T>,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t <T> seg-<sh>.mp4
Concat: filter_complex "[0:v][0:a]...[3:v][3:a]concat=n=4:v=1:a=1[v][a]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {'sh010': 6.433333, 'sh020': 6.3, 'sh030': 6.666667, 'sh040': 5.6}

## Crop decision
- "Veo" text: y~1255-1275, x~680-715, all 4 shots (seen on frames).
- "AI" pill: sh020 only, y~1215-1260, x~640-700.
- Gemini star: sh030 brightest, top y~1120 (x~565-629, on sleeve, pulses over time);
  sh020 top y~1150 (x~560-620, on hair/shoulder); sh040 top y~1150 (x~490-560, on hand mirror).
  sh010 no clear star in video (only "Veo").
- Crop crop=594:1056:63:0 = x 63..657, y 0..1056, lanczos to 1080x1920
  (scale x1.818, 9:16 exact 594/1056=0.5625). Margin 64px above highest star top (1120).
  One uniform crop for all 4 shots. Face/hands/props kept; only lost 63px each side
  + 224px bottom (sofa/floor, dress hem, sh040 hand mirror top y~1060).
  Corner check per segment (edit/build1080p/corner-*.png): no text/pill/star.
- Sh030 star note: bright on sleeve at t2s/t4s/t7s, ~150px above bottom — crop bottom
  cut at y1056 removes it entirely (verified in corner checks).

## Trims (measured, not guessed — Whisper base + 48kHz energy envelope on dubbed files)
- sh010 dubbed speech 1.64-2.40, 3.50-4.85, 5.70-6.40 -> 6.43s (already cut file)
- sh020 dubbed speech 1.15-5.20 -> 6.3s (speech end + 1.1s beat; tail eyes closed, slight smile)
- sh030 dubbed speech 0.64-1.65, 2.24-4.19, 4.80-5.54 -> 6.65s (speech end + 1.11s beat; tail closed-lip smile)
- sh040 dubbed speech 0.35-3.15 -> 5.60s (Richard 30/11 15:16 cat duoi; thoai het ~22.55s master, laugh ket ~24.54s, master ket ~24.98s)

## Captions (Remotion Boxed, NO title card)
- Whisper base word timestamps RE-RUN on the assembly audio, aligned to script
  words IN ORDER, energy-refined, clamped to shot bounds. 48 words.
- One SPLIT: sh030 "thôi ạ" heard by Whisper (unprompted) as one word "thuêa."
  (17.76-18.24s) -> split into two script words, span halved. Without it the
  leading-grunt fix misfires and all 14 sh030 words shift one position.
  Whisper heard exactly the script word counts per shot after the split
  (12/12/14/10). Known homophones relabelled, not re-timed (artifact of Whisper
  on the clone voice): sh010 Dep->Tết, ngày->này, trùng->chồng; sh020 Rạch->Dạ,
  chữ->chưa, bạn->ạ; sh030 Giạc->Dạ, kến->kén, còn->con, sầu->giàu, hoàn->ngoan,
  thuêa->thôi+ạ (split); sh040 việc->về, quay->quê, tếp->Tết.
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep017-boxed-1080p-chunk<N>.mp4 --props '{"accent":"#F59E0B"}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: [(0, 286), (287, 573), (574, 752)] (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep017-boxed-1080p-tmp.mp4.
- Caption problems (if any): see edit/build1080p/captions-PROBLEMS.txt.
- Whisper base on FINAL: 47 words heard (script 48).

## Stage 3 laugh (Laugh Track 1 after the sh040 punchline)
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Last word 'mẹ.' ends 22.55s; laugh audible at
  22.70s (stem_start 22.44s, onset 0.26s),
  laugh file ends ~24.54s, video 25.10s.
- numpy mix, NO adelay (both channels get the stem). Per-channel QC below.
