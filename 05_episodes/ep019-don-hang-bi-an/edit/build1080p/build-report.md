# ep018 master v1 (1080p) — build report

## Outputs
- Final: `delivery/ep018-master-1080p.mp4` sha256 `cea5c787d54cb082433f285ae8e713c863486257e05ee0aa2361dc9aeaebf66e`
- SRT: `delivery/ep018-subtitles.srt` (4 cues; sh040 has NO cue — no spoken audio in v1)
- Script: `edit/build_master_1080p.py` (this file, stages 1-3 + QC)
- Work dir: `edit/build1080p/` (segments, assembly, bounds.json, captions-PROBLEMS.txt,
  render-chunk*.log, qc-contact.png, mid/cut frames in qc/)
- Remotion inputs backed up to: `already installed (re-run, backup skipped)` (the ep017 1080p inputs)

## Sources (all approved)
- sh010 generated/sh010-take003-dubbed.mp4 (clone ThaoMyVeo, video+audio) — trim 0-6.0s
- sh020 generated/sh020-take002-dubbed-cut3s.mp4 (sneeze + clone "Ua?", video+audio) — 3.0s as-is
- sh030 generated/sh030-take001.mp4 (Veo native, video+audio) — trim 0-6.0s
- sh040 input/frames/sh040-frame-v1.png (blank paper still) — zoompan 4.0s, SILENT
- sh050 generated/sh050-take001.mp4 (Veo native Golden, video+audio) — full 7.93s
- Nominal video 27.00s + 0.50s black tail = 27.50s total.
  Bounds: {'sh010': (0.0, 6.0), 'sh020': (6.0, 9.0), 'sh030': (9.0, 15.0), 'sh040': (15.0, 19.0), 'sh050': (19.0, 27.0)}

## Stage 1 commands (per segment)
ffmpeg -i <source> -vf "trim=0:<T>,setpts=PTS-STARTPTS,<CROP>,scale=1080:1920:flags=lanczos,fps=30"
  -af "atrim=0:<T>,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo"
  -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t <T> seg-<sh>.mp4
sh040: ffmpeg -i <png> -f lavfi -i anullsrc=r=48000:cl=stereo
  -vf "crop=1333:2370:101:0,zoompan=z='min(zoom+0.001,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=120:s=1080x1920:fps=30"
  -map 0:v -map 1:a -frames:v 120 -t 4.0 seg-sh040.mp4
Concat: filter_complex "[0:v][0:a]...[4:v][4:a]concat=n=5:v=1:a=1[v][a]" (FILTER, never demuxer+copy)
Loudnorm: loudnorm=I=-15.5:TP=-1.0:LRA=11, video copy.
Segment durations measured: {'sh010': 6.0, 'sh020': 3.0, 'sh030': 6.0, 'sh050': 7.933333, 'sh040': 4.0}

## Crop decision
- Veo "Veo"/"Voo" text + starburst verified BOTTOM-RIGHT on all 4 video clips
  (top-right clean on all 4; sh040 still had a faint BR star, removed by pre-crop).
- sh010 (1080p): crop=960:1707:60:0 = x 60..1020, y 0..1707, then lanczos to 1080x1920.
- sh020/sh030/sh050 (720p): crop=640:1138:40:0 = x 40..680, y 0..1138, then lanczos to 1080x1920.
- sh040 still: crop=1333:2370:101:0 = x 101..1434, y 0..2370, then zoompan.
- Verified on cropped segments (edit/build1080p/qc/crop-*-br.png): sh020/sh050
  CLEAN; sh010 keeps a faint ray tip + tiny blue dot at the bottom edge;
  sh030 keeps a tiny white star tip (~15px) at the very bottom edge. No
  faces/hands/props or joke beats cut. Framing intact (box bottoms sit at the
  frame edge). Remnants documented here, not hidden.

## Trims (measured, not guessed)
- sh010 dubbed speech P1 1.55-1.85 + P2 2.30-4.35 -> 6.0s (beat 1.65s)
- sh020 sneeze 0.05-0.75 + voice 2.00-2.45 -> 3.0s as-is (beat 0.55s)
- sh030 native speech 0.0-2.8s (envelope) -> 6.0s (head tilt ~4.5s kept + ~1.5s)
- sh040 still -> 4.0s (no audio; paper text NOT burned, CapCut later)
- sh050 native speech strong bursts end ~4.6s, Whisper [0.00-5.00] -> full 7.93s

## Stage 2 captions (Remotion Boxed, NO title card)
- Whisper base word timestamps RE-RUN on the assembly audio, aligned to script
  words IN ORDER, energy-refined, clamped to shot bounds.
- sh020 timing from known dub (voice 2.00-2.45s in cut file); sh010 fallback to
  known dub phrase windows if Whisper count mismatches (see PROBLEMS file).
- Render: cd remotion-captions-test && npx remotion render Boxed
  out/ep018-boxed-1080p-chunk<N>.mp4 --props '{"accent":"#F59E0B"}'
  --browser-executable <chrome-headless-shell-131> --concurrency=1 --crf=18
  --frames <chunk range> --muted. Chunks: [(0, 286), (287, 573), (574, 809)] (<=287 frames each — the
  full-render-at-concurrency-2 lesson: exits 0 but goes BLACK from ~13.7s,
  Chrome OOM). Each chunk verified (exit code + size + duration + mean frame
  at chunk middle) before use. Video-only chunks concatenated, then muxed with
  assembly-norm audio -> out/ep018-boxed-1080p-tmp.mp4.
- Caption problems (if any): see edit/build1080p/captions-PROBLEMS.txt.

## Stage 3 laugh + black tail
- Laugh Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3 (2.1s,
  Freesound LittleRainySeasons, CC BY — attribution required in descriptions).
- Placement: numpy mix right after the sh050 punchline, audible onset
  23.74s (last word ends 23.59s + 0.15s),
  stem_start=23.48s, laugh gain 1.000, laugh ends 25.58s.
- Black tail 0.50s (script "cat den" at end of sh050); video ends
  27.00s, total 27.50s.
- Final loudnorm I=-15.5:TP=-1.0:LRA=11, aresample=48000, video copy.

## FLAGS (v1 gaps, for the owner to decide)
- sh040 has NO spoken audio and NO subtitle/SRT cue in v1: its scripted line
  "Khoan... không cho đổi trả là sao?" was never recorded or dubbed, and the
  paper text is NOT burned (CapCut later per script.md). The 4.0s paper shot
  is silent with no caption. If the line should be heard, dub it (clone) for v2.
- Crop remnants (see above): faint ray tip + blue dot on sh010, tiny white
  star tip on sh030, both at the extreme bottom edge.

## QC
- ffprobe final: see script output above (1080x1920, 30fps, AAC 48kHz stereo).
- Frame means: see script output above (black tail ~0; joins included).
- Energy per shot + laugh-zone buckets: see script output above.
- Contact sheet: edit/build1080p/qc-contact.png (row1 mids, row2 cut-pre, row3 cut-post) — inspect visually.
- Whisper transcript of final: see script output above (record only; script words govern captions).
