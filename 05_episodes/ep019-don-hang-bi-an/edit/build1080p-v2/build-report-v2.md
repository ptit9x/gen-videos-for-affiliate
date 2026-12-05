# ep018 master v2 (1080p) — build report

## Outputs
- Final: `delivery/ep018-master-1080p-v2.mp4` sha256 `99ff2b2b2196fdd388d23e22fdb58c01fea112bb15625dd4b956b0828df57ded`
- SRT: `delivery/ep018-subtitles-v2.srt` (5 cues incl sh040)
- Script: `edit/build_master_1080p_v2.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p-v2/` (segments, assembly, bounds.json, captions-PROBLEMS.txt,
  render-chunk*.log, qc-contact.png, mid/cut frames in qc/)
- Remotion inputs backed up to: `/home/hatch/workspace/remotion-captions-test/public-ep018-v1-1080p-backup` (the v1 ep018 1080p inputs)

## Sources (all approved)
- sh010 generated/sh010-take003-dubbed.mp4 (clone ThaoMyVeo, video+audio) — trim 0-6.0s
- sh020 generated/sh020-take002-dubbed-cut3s.mp4 (sneeze + clone "Ua?", video+audio) — 3.0s as-is
- sh030 generated/sh030-take001.mp4 (Veo native, video+audio) — trim 0-6.0s
- sh040 input/frames/sh040-frame-v1.png (paper still) + paper text BURNED (PIL, DejaVu Sans 31px)
  + clone dub edit/wordalign-sh040/sh040-segment-audio.wav (line 15.40-17.75 master) — zoompan 4.0s
- sh050 generated/sh050-take001.mp4 (Veo native Golden, video+audio) — full 7.93s
- Nominal video 27.00s + 0.50s black tail = 27.50s total.
  Bounds: {'sh010': (0.0, 6.0), 'sh020': (6.0, 9.0), 'sh030': (9.0, 15.0), 'sh040': (15.0, 19.0), 'sh050': (19.0, 27.0)}

## Stage 1 commands (per segment)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,<CROP>,scale=1080:1920:flags=lanczos,fps=30"
  -af "atrim=0:<T>,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t <T> seg-<sh>.mp4
sh040: PIL burn text onto pre-crop crop=1333:2370:101:0 -> edit/build1080p-v2/sh040-text.png,
  then ffmpeg -i sh040-text.png -i edit/wordalign-sh040/sh040-segment-audio.wav
  -vf "zoompan=z='min(zoom+0.001,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1080x1920:fps=30"
  -af aresample=48000,aformat=channel_layouts=stereo
  -map 0:v -map 1:a -frames:v 120 -t 4.0 seg-sh040.mp4 (dubbed audio, line 15.40-17.75 master)
Concat: filter_complex "[0:v][0:a]...[4:v][4:a]concat=n=5:v=1:a=1[v][a]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {'sh010': 6.0, 'sh020': 3.0, 'sh030': 6.0, 'sh050': 7.933333, 'sh040': 4.0}

## Crop decision
- Veo "Veo"/"Voo" text + starburst verified BOTTOM-RIGHT on all 4 video clips
  (top-right clean on all 4; sh040 still had a faint BR star, removed by pre-crop).
- sh010 (1080p): crop=906:1610:87:0 = x 87..993, y 0..1610, then lanczos to 1080x1920.
  (v1 crop=960:1707:60:0 kept a faint ray tip + tiny blue dot at the bottom edge;
  measured on the 1080x1920 source: blue dot y 1622-1635, ray bright core
  y 1682-1799, faint tip ~1643 — new bottom 1610 clears both with margin.)
- sh020/sh050 (720p): crop=640:1138:40:0 = x 40..680, y 0..1138 (unchanged, clean in v1).
- sh030 (720p): crop=619:1100:50:0 = x 50..669, y 0..1100 (v1 crop kept a tiny
  white star tip at the bottom edge; measured tip top y 1115 — new bottom
  1100 clears it with 15px margin).
- sh040 still: crop=1333:2370:101:0 = x 101..1434, y 0..2370, then zoompan (unchanged).
- Verified on the FINAL: bottom-100-rows bright>200 = 0 and blue-dot = 0 at
  sh010 t=3s and sh030 t=12s (see QC v2 block in script output). No
  faces/hands/props or joke beats cut. Framing intact (box bottoms sit at the
  frame edge).

## Trims (measured, not guessed)
- sh010 dubbed speech P1 1.55-1.85 + P2 2.30-4.35 -> 6.0s (beat 1.65s)
- sh020 sneeze 0.05-0.75 + voice 2.00-2.45 -> 3.0s as-is (beat 0.55s)
- sh030 native speech 0.0-2.8s (envelope) -> 6.0s (head tilt ~4.5s kept + ~1.5s)
- sh040 still -> 4.0s, dubbed line 15.40-17.75 master, paper text burned (5 lines)
- sh050 native speech strong bursts end ~4.6s, Whisper [0.00-5.00] -> full 7.93s

## Stage 2 captions (Remotion Boxed, NO title card)
- Whisper base word timestamps RE-RUN on the assembly audio, aligned to script
  words IN ORDER, energy-refined, clamped to shot bounds.
- sh020 timing from known dub (voice 2.00-2.45s in cut file); sh010 fallback to
  known dub phrase windows if Whisper count mismatches; sh040 fallback to
  known dub windows (15.40-17.75 master) if Whisper count mismatches (see PROBLEMS file).
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep018-boxed-1080p-v2-chunk<N>.mp4 --props '{"accent":"#F59E0B"}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: [(0, 286), (287, 573), (574, 809)] (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep018-boxed-1080p-v2-tmp.mp4.
- Caption problems (if any): see edit/build1080p-v2/captions-PROBLEMS.txt.

## Stage 3 laugh + black tail
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Placement: numpy mix right after the sh050 punchline, audible onset
  23.72s (last word ends 23.57s + 0.15s),
  stem_start=23.46s, laugh gain 1.000, laugh ends 25.56s.
- Black tail 0.50s (script "cat den" at end of sh050); video ends
  27.00s, total 27.50s.
- Final loudnorm I=-15.5:TP=-1.0:LRA=11, aresample=48000, video copy.

## FLAGS (v2 — v1 gaps closed; one deviation to note)
- sh010/sh030 bottom remnants: GONE in v2 (deeper crops; verified 0 bright /
  0 blue pixels in bottom 100 rows on the final at sh010 t=3s, sh030 t=12s).
- sh040 dubbed (clone ThaoMyVeo, line 15.40-17.75) + paper text burned in
  (5 lines, DejaVu Sans 31px) + subtitle cue 5/5 in the SRT.
- DEVIATION: the paper text was burned BEFORE the zoompan (on the pre-crop),
  not after on the final segment frames as briefed — static post-zoom text
  cannot fit the paper (the paper's intersection across the 1.00->1.12 zoom
  is a ~90-150px tall diagonal lens; 5 lines need ~200px even at 24px font).
  The text rides the zoom with the paper; verified on frame grabs at
  15.3/17.0/18.7s. Final font ~25-28px. Owner can veto / ask for a reframe
  (tighter crop on the paper) if bigger text is wanted.

## QC
- ffprobe final: see script output above (1080x1920, 30fps, AAC 48kHz stereo).
- Frame means: see script output above (black tail ~0; joins included).
- Energy per shot + laugh-zone buckets: see script output above.
- Contact sheet: edit/build1080p-v2/qc-contact.png (row1 mids, row2 cut-pre, row3 cut-post) — inspect visually.
- sh040 text frames: edit/build1080p-v2/qc/final-sh040-start.png (15.3s), final-sh040-mid.png (17.0s),
  final-sh040-end.png (18.7s) — text must sit on the paper in all three.
- Bottom-edge remnant check on final: see script output above (want 0/0 at sh010 t=3s, sh030 t=12s).
- Whisper transcript of final: see script output above (record only; script words govern captions).
