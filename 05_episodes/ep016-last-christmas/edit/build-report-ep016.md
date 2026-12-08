# ep016 master 1080p — build report

## Outputs
- Final: `delivery/ep016-master-1080p.mp4` sha256 `5a75a6a17642551f3a09315a27b377363a0ce1c17467f748cab6d155c2a2ebe2`
- SRT: `delivery/ep016-subtitles.srt` (4 cues, UTF-8)
- Script: `edit/build_master_ep016.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p/` (segments, assembly, bounds.json, captions-PROBLEMS.txt,
  render-chunk*.log, qc-contact.png, qc/ mids + cut frames)
- Remotion inputs backed up to: `/home/hatch/workspace/remotion-captions-test/public-ep014-1080p-backup-1` (the ep014 1080p inputs)

## Sources (all accepted by Richard 29/11)
- sh010 generated/sh010-take001-1080p.mp4 (NATIVE, giu goc — xem quyet dinh giong duoi) — trim 0-6.2s
- sh020 generated/sh020-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT, Richard duyet 10:59) — trim 0-6.3s
- sh030 generated/sh030-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT, Richard duyet 15:40) — trim 0-5.2s
- sh040 generated/sh040-take001-dubbed.mp4 (clone ThaoMy wordalign, QC DAT, Richard duyet 16:19) — trim 0-6.0s
- No end card, no title card (not ordered).
- Nominal total 23.70s (assembly measured 23.80s — 0.1s concat rounding). Bounds: {'sh010': (0.0, 6.2), 'sh020': (6.2, 12.5), 'sh030': (12.5, 17.7), 'sh040': (17.7, 23.7)}

## SH010 voice decision — GIU GIONG GOC (khong long)
- Richard duyet take001 bang tai 09:59 29/11 ("duyet luon") va KHONG lenh long,
  khac 3 shot kia (deu lenh long clone). F0 median giong goc sh010 = 219 Hz
  (Q1 204, Q3 234, n=127 voiced frames, autocorrelation) — nu, cung band voi
  clone ThaoMy (227 Hz) va 3 giong goc khac (241-259 Hz). Whisper base nghe du
  khung 12 tu dung thu tu, khong marker mien Nam. Han che: F0 khong chung minh
  duoc mien — Richard xac nhan bang tai tren ban master preview.
- Audio handling: sh010 giu stereo goc; sh020/sh030/sh040 MUTE giong goc hoan
  toan, long clone ThaoMy (wordalign, VieNeu v3 Turbo Colab T4, QC per-channel
  corr ~0, im tuyet doi ngoai 2 nhip thoai).

## Stage 1 commands (per segment)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,<crop>,scale=1080:1920:flags=lanczos,fps=30"
  -af "atrim=0:<T>,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t <T> seg-<sh>.mp4
Concat: filter_complex "[0:v][0:a]...[3:v][3:a]concat=n=4:v=1:a=1[v][a]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {'sh010': 6.2, 'sh020': 6.3, 'sh030': 5.2, 'sh040': 6.0}

## Crop decision
- "Voo"/"Veo" text: y~1870-1915, x~1010-1080, ca 4 shot (do pixel).
- "AI" pill: chi sh030, y~1820-1890, x~950-1060.
- Gemini star: chi sh020, ANIMATE — core sang x~863-933, y~1701-1781 (t>=5.5);
  tia tren cung y~1610 (t=7.0). Do bang near-white (>248) cluster scan +
  strip anh o 11 moc thoi gian.
- Crop crop=888:1580:96:0 = x 96..984, y 0..1580, lanczos ve 1080x1920
  (scale x1.216, 9:16). Margin 30px tren dinh tia sao cao nhat. Mot crop
  thong nhat cho ca 4 shot. Mat/tay/dao cu/cu cuoi giu nguyen; chi mat 90px
  hai ben + 320px day (sofa/san, nguc/ao, vay duoi, ria cay thong sh040).
  Corner check per segment (edit/build1080p/corner-*.png) + star-check
  (starcheck-seg-sh020-55.png): khong con text/pill/star.
- Sh010 frame co sao Gemini nho goc duoi phai (ghi trong frame QC) nhung trong
  video khong thay (scan >248 khong co) — crop day loai luon vung do.

## Trims (measured, not guessed — Whisper base + 48kHz energy envelope + 1fps frames)
- sh010 native speech 0.5-5.1s (P1 0.5-2.3, P2 3.1-5.1) -> 6.2s (speech end + 1.1s beat; tail mat nham yen)
- sh020 dubbed speech 1.4-5.2s -> 6.3s (speech end + 1.1s beat; tail mat nham, dau cui nhe)
- sh030 dubbed speech 0.9-3.7s (P1 0.9-2.2, P2 2.7-3.7) -> 5.2s (speech end + 1.5s beat; nhin xuong doi giay)
- sh040 dubbed speech 0.4-3.6s (P1 0.4-2.2, P2 2.5-3.6) -> 6.0s (speech end + 2.4s smile reaction + cho laugh)

## Captions (Remotion Boxed, NO title card)
- Whisper base word timestamps RE-RUN on the assembly audio, aligned to script
  words IN ORDER, energy-refined, clamped to shot bounds. 47 words.
- Merge (1 script word heard as several): sh010 "Noel" <- "nuôi"+"em".
- Split (1 whisper word = 2 script words): sh030 "70" -> "bảy"+"mươi" (same timing).
- Known homophones relabelled, not re-timed (artifact cua Whisper): sh010
  "nghe nuôi em nằm" cho "ngay Noel năm", "last" p=0.18; sh020 "Nằm/chào/cháy/dày"
  cho "Năm/trao/trái/giày"; sh030 "Sau/70/chăm/dùi/sai" cho "Sale/bảy mươi/trăm/rồi/size";
  sh040 "mắt" cho "mắc".
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep016-boxed-1080p-chunk<N>.mp4 --props '{"accent":"#F59E0B"}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: [(0, 286), (287, 573), (574, 713)] (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep016-boxed-1080p-tmp.mp4.
- Caption problems (if any): see edit/build1080p/captions-PROBLEMS.txt.
- Whisper base on FINAL: 47 words heard (script 47).

## Stage 3 laugh (Laugh Track 1 after the sh040 punchline)
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Last word 'đó.' ends 21.31s; laugh audible at
  21.46s (stem_start 21.20s, onset 0.26s),
  laugh file ends ~23.30s, video 23.80s.
- numpy mix, NO adelay (both channels get the stem). Per-channel QC below.
