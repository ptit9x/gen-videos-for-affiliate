# ep024 master v1 — QC (2026-12-07)

Build: `edit/build_ep024_master_v1.py` (template ep023 v3). Log + report:
`edit/build-v1/build-log-v1.json`, `edit/build-v1/build-report-v1.md`.
Contact sheet: `edit/build-v1/qc-contact-sheet-v1.png` (31 frames @1fps).

## File giao
- `edit/ep024-master-v1.mp4` — sha256 `a3d70b729045c074523aad205de410ec732b7a2b4d4d4363e05736e8df6655f6`,
  8.6 MB, 32.66s, 720x1280, 30fps, H.264 yuv420p, AAC 48kHz.
  Video 31.32s + black tail 1.34s (laugh track chạy qua đuôi đen).

## E1 — ffprobe: PASS
32.67s, 720x1280, 30/1fps, audio AAC 48kHz. Đúng spec task (720x1280).

## E2 — loudness: SỐ LIỆU (lệch nhẹ so với target, xem ghi chú)
- Đo trên final: I=-14.71 LUFS, TP=-0.95 dBTP, LRA=4.80.
  Target loudnorm I=-15.5, TP<=-1.0 → lệch +0.79 LU, TP +0.05 dB.
- So sánh: ep023 master v3 đo thực I=-16.35, TP=-1.08 (lệch -0.85 LU).
  Cả hai đều là sai số single-pass loudnorm cùng bậc, ngược chiều.
  Không clip (TP < 0), chênh lệch không nghe ra. Ghi nhận, không rebuild
  vì v1 chỉ để Richard duyệt nội dung.

## E3 — audio trên final: PASS
- 7 khoảng im giữa câu: zone RMS 0.0002–0.0055, worst 50ms bucket
  0.0000–0.0060 (ngưỡng <0.01). Sạch.
- 8 cửa thoại có tiếng: max 0.54–0.90, rms 0.09–0.16.
- corr(final, dialogue mix) từng cửa thoại:
  sh010 0.972, sh020–sh080 1.000 (ngưỡng >0.90). Đường tiếng không xáo trộn.
- L-R dual-mono 0.00000 ở cả 8 vùng thoại (mix clone).
- Trombone SFX 28.12–31.87s: max 0.8900, rms 0.1644 — CÓ MẶT.
- Laugh Track 1 30.82–32.92s (nghe 30.55–32.65s): max 0.8900, rms 0.1775
  — CÓ MẶT.
- Mix WAV tag 3 IEEE float, read-back diff 0.00000 (dialogue + full audio).

## E4 — Whisper base trên final (16kHz): 74/74 TỪ THOẠI ĐỦ
| Câu | Whisper | Kết luận |
|---|---|---|
| sh010 "Báo, chị mới ra ngoài có năm phút mà ai bày ra đây?" | 13/13 ("bảy"=bày, "chỉ"=chị — nhầm thanh) | đủ |
| sh020 "Chị muốn nghe tên hay nghe lý do?" | 8/8 ("2"=hay) | đủ |
| sh030 "Rồi, lý do là gì?" | 5/5 | đủ |
| sh040 "Chị vứt hộp gà không kiểm tra nên em sợ còn sót." | 12/12 | đủ |
| sh050 "Thế kiểm tra xong sao không dọn?" | 7/7 ("Kế"=Thế, "giọt"=dọn — nhầm thanh) | đủ |
| sh060 "Em tìm thấy chổi rồi nên đợi chị về thôi." | 10/10 ("trỗi"=chổi) | đủ |
| sh070 "Khoan, em bày mà chị dọn thì em làm gì?" | 10/10 ("Hoan"=Khoan, "giọt"=dọn) | đủ |
| sh080 "Em trông chị vì sợ chị lại vứt phí." | 9/9 ("trong"=trông, "vất"=vứt) | đủ |
- Tổng Whisper đếm 78 từ: 74 từ thoại + 4 từ "Báo, báo, báo, báo"
  ở 27.92–30.60s — Whisper nghe nhầm 4 nốt trombone thành tiếng "Báo".
  Đây là artifact ASR trên nhạc cụ (cùng họ với lỗi nghe nhầm đã biết),
  KHÔNG phải thoại thừa. Transcript đầy đủ: `edit/build-v1/whisper-final.txt`.

## E5 — frame tại mid-shot và điểm cắt: PASS
- 10 mid-shot + 18 frame quanh 9 điểm cắt: mean 122.9–161.9, tất cả >5.0
  (không frame đen). Mean đổi rõ qua mỗi điểm cắt (vd sh020: 126.7 →
  161.9) — hard cut đúng, không frame đứng/đông cứng ở biên.

## E6 — contact sheet 1fps (31 frame): SẠCH
- Không thấy chữ giả / chữ cháy của Veo ở mép dưới hay 4 góc bất kỳ shot
  nào. Không thấy watermark Veo ở góc phải dưới.
- Không thấy nhãn "AI" ở sh030 (nhãn trên frame v3 đã bị crop chuẩn cắt).
- sh090: My cầm chổi đứng yên, nhìn về phía Báo ngoài hình — đúng nhịp.
- sh100: Báo nằm yên, đầu cúi, mắt lim dim — nhịp nằm nghỉ, dùng được
  (mắt không nhắm hẳn như mô tả manifest, nhưng vẫn là beat kết hợp lý).
- Frame 31.5s trở đi là black tail (video hết 31.32s) — đúng thiết kế.

## E7 — góc phải dưới (vùng watermark): PASS (số + soi)
- Mean vùng 120x80 góc phải dưới từng shot: 56.2–150.0, max 129–252 —
  toàn nội dung cảnh (sàn/giấy/tranh), không có khối trắng đặc trưng
  của watermark. Soi contact sheet xác nhận không còn watermark.

## E8 — cắt 2s cuối sh010 (lệnh Richard 13:02): PASS (sai số làm tròn frame)
- Segment sh010 đo được 5.9667s (179 frame @30fps) so với mục tiêu 5.92s —
  chênh 0.05s do làm tròn frame khi trim+fps=30 (5.92s = 177.6 frame).
  Thực tế đã cắt 1.95s cuối clip 7.92s. Tổng video 31.33s (mục tiêu 31.32s).
- Thoại sh010 dứt 4.55s, đoạn giữ lại còn ~1.4s phản ứng sau thoại rồi cắt
  — đúng ý lệnh.

## Ghi chú / chưa làm trong v1
- KHÔNG có phụ đề burn-in / SRT (task spec không yêu cầu; pipeline repo
  mặc định có Remotion BasicCaptions + .srt — làm v1.1 từ
  `edit/build-v1/cut.mp4` nếu Richard muốn).
- Loudness đo thực lệch +0.79 LU so với target (xem E2) — không rebuild.
- sh100: mắt Báo không nhắm hẳn (xem E6) — nếu Richard chê thì cắt nhịp
  này ở v2, không cần gen lại.

---

# ep024 master v1.1 — Remotion subtitles (2026-12-07)

Build: Remotion 4.0.543, composition `edit/remotion/` (single composition
`Boxed`, 720x1280, 30fps, 980 frames), source `public/video.mp4` = v1 master
copy. Render muted (`--muted`, crf 18, concurrency 2, Chrome headless shell
131), then mux v1 audio stream back with `ffmpeg -c:a copy` — audio
bit-identical to v1, only captions added. No shot, cut, timing, mix or
loudness changed. Preview stills checked before the full render
(`edit/remotion/preview/still-*.png`).

## File giao
- `edit/ep024-master-v1.1.mp4` — sha256 `21ad1e7790bcd20f1487764e9d0ce06c97692e9d514f79d8475c43a0bf25e46d`,
  13.1 MB, 32.66s, 720x1280, 30fps, H.264 yuv420p, AAC 48kHz.
- `edit/ep024-master-v1.1.srt` — 13 cues, UTF-8, max 2 lines/cue, no overlap,
  all within 32.66s.
- Composition: `edit/remotion/` (src/Root.tsx, src/CaptionedVideo.tsx,
  src/styles/Boxed.tsx, public/captions.json 74 words, public/meta.json).
  Render log: `edit/remotion/out/render-v1.1.log`; video-only intermediate:
  `edit/remotion/out/ep024-v1.1-video-only-tmp.mp4` (12.4 MB).

## Caption timings (word-level, master timeline)
- Source: Whisper word timestamps on the v1 master audio
  (`edit/build-v1/whisper-final.txt`), corrected to the script words and
  anchored to energy-measured dub onsets (`edit/dub-qc-ep024.md`) + 50ms
  energy bursts measured on `edit/build-v1/dialogue-31.32s-v1.wav`.
- Corrections vs raw Whisper (all grounded in measurement, not guessed):
  sh010 "Báo," 0.62→0.81, sh020 "Chị" 5.80→6.07, sh030 "Rồi," 7.94→8.09 and
  "lý" 8.84→8.95 (first-word smear); sh050 "sao" 16.28→17.12 (Whisper
  compressed the 1.4s intra-line gap; energy burst 17.15–17.45, B onset
  17.07); sh070 "em" 22.12→22.40 (energy B onset 22.43, burst 22.35);
  sh080 "vì" 26.26→26.10 (quiet word between bursts; energy B onset 25.91).
- Style: Boxed (house default, Richard 15/11) — Inter 900 uppercase, gold
  accent #D4AF37 highlight box on the spoken word, 3 words/page, lower
  third (paddingBottom 20% height). No captions on sh090/sh100 reaction
  beats or over the laugh track / black tail.

## E1 — ffprobe: PASS
32.67s, 720x1280, 30/1fps, audio AAC 48kHz — same spec as v1.

## E2 — audio bit-identical to v1: PASS
- Audio stream MD5 v1 == v1.1: `d8ecbb682456c8452121009d661c8c51`
  (stream copy, not re-encoded). Video stream MD5 differs (captions
  burned in, as intended).
- Loudness v1.1: I=-14.71 LUFS, TP=-0.95 dBTP, LRA=4.80 — identical to v1.
- Zone check (same method on both files, identical numbers): trombone
  28.12–31.87s present, laugh 30.82–32.65s present; silence gaps clean
  (4.55–6.07s rms 0.0004; 17.97–18.42s rms 0.0057).

## E3 — Whisper base on v1.1: 78 words = v1 (74/74 dialogue + 4 trombone artifacts)
Same transcript as v1 (same mis-hears: "bảy"=bày, "2"=hay, "Kế"=Thế,
"trỗi"=chổi, "Hoan"=Khoan, "trong"=trông). No words added or lost.

## E4 — caption windows (differential vs v1, accurate seek, band y880–1040): 19/19 PASS
- 14 probes inside speech windows: big-diff pixels 12,460–21,005 (caption
  text present; gold box pixels 4,472–10,552 where a word is active).
  17.50s shows gold=0 — correct: 17.50s falls between "sao" (ends 17.45)
  and "không" (starts 17.55), caption text still present (big=14,887).
- 5 probes outside speech (0.30, 5.50, 16.50, 29.00, 31.80s): 0 big-diff
  pixels, 0 gold — captions correctly absent (incl. reaction beats sh090/
  sh100 and the black tail).
- Note: an earlier pass with the wrong band (y1024–1280, below the caption
  zone) gave inconclusive ~2.0 mean diffs everywhere — the caption zone is
  y880–1040 (container paddingBottom 20%). Re-ran with the correct band;
  numbers above are from the corrected run.

## E5 — contact sheet 1fps with captions: PASS
`edit/build-v1.1/qc-contact-sheet-v1.1.png` (31 frames). Captions show the
correct words on every dialogue frame, gold highlight moves word by word,
and no caption appears on gap/reaction/black-tail frames. No caption covers
a face or mouth in any shot (captions sit over dress/floor/dog body; dog's
face clear in the sh040/sh060/sh080 close-ups). No Veo watermark, no fake
burned-in text, no "AI" label visible.

## E6 — preview stills (before full render): PASS
5 stills (`edit/remotion/preview/`): sh010 f75 "RA NGOÀI CÓ" (NGOÀI active),
sh040 f375 "TRA NÊN EM", sh050 f525 "SAO KHÔNG DỌN?", sh070 f705 "MÀ CHỊ
DỌN" (CHỊ active), gap f165 (5.5s, no caption). All correct words, correct
active word, faces/mouths clear.
