# ep024 dub QC (2026-12-07)

## Clone takes — Colab T4 session `ep024-dub` (VieNeu v3 Turbo)

Script: `~/workspace/colab-t4-test/ep024_dub.py` (refs embedded base64 — same
as ep023: BaoClone sha 5bc6df8d = `02_characters/ghost/source/bao-voice-sh050-netflix.wav`;
ThaoMyVeo sha 3c3b8566 = locked My ref used ep020 v5 + ep021 + ep022 + ep023).
Takes: `~/workspace/colab-t4-test/ep024-dub/` (18 takes). Session created
~09:16, `exec` finished ~09:18, all 18 takes downloaded, session stopped +
slot freed after build. Ref Bao 2.8s (warning: <3s, same ref as before —
accepted).

Richard DUYỆT 6 take 09:13 07/12 + lệnh "lồng tiếng". sh010/sh030 REJECT
(mặt) — KHÔNG lồng.

### Take đã chọn (speech span + F0 autocorrelation + syllable groups + Whisper base 16k)

| Câu | Take | Dài file / dài tiếng | F0 median |
|---|---|---|---|
| Báo sh020 "Chị muốn nghe tên hay nghe lý do?" | bao-sh020-t1.0 | 2,00s / 1,55s | 188 Hz |
| Báo sh040 "Chị vứt hộp gà không kiểm tra nên em sợ còn sót." | bao-sh040-t0.8 | 3,76s / 3,31s | 200 Hz |
| My sh050 "Thế kiểm tra xong sao không dọn?" | thaomy-sh050-t0.8 | 3,04s / 2,65s | 253 Hz |
| Báo sh060 "Em tìm thấy chổi rồi nên đợi chị về thôi." | bao-sh060-t0.6 | 3,04s / 2,60s | 187 Hz |
| My sh070 "Khoan, em bày mà chị dọn thì em làm gì?" | thaomy-sh070-t0.6 | 4,00s / 3,46s | 227 Hz |
| Báo sh080 "Em trông chị vì sợ chị lại vứt phí." | bao-sh080-t1.0 | 2,72s / 2,33s | 202 Hz |

- Bao sh020 t1.0: F0 188 (gần ep022 Bao 201 nhất trong 3 take còn lại là
  t0.6 167 / t0.8 177 — t1.0 vừa khớp cửa 1,4s nhất vừa cao nhất).
  2 đoạn: A "Chị muốn nghe tên" + B "hay nghe lý do" (cắt ở env min 0,64s).
- Bao sh040 t0.8: F0 200 (== ep022 Bao 201). 3 đoạn: A "Chị vứt hộp gà" +
  B1 "không kiểm tra nên" + B2 "em sợ còn sót." (cắt ở env min 1,31s và
  2,31s). t0.6 đuôi đọc nhanh hơn (lệch tới 1,06s); t1.0 F0 174 thấp.
- My sh050 t0.8: F0 253 (== My ref 251). 2 đoạn theo cửa miệng clip câm
  (xem dưới). t0.6 F0 230, t1.0 F0 231.
- Bao sh060 t0.6: F0 187. 2 đoạn: A "Em tìm thấy chổi rồi nên" +
  B "đợi chị về thôi." (cắt ở env min 1,60s). Cấu trúc nhóm khớp native
  (nhóm 1 dài + khoảng ngắt 0,47s + nhóm 2).
- My sh070 t0.6: F0 227. 3 đoạn: A "Khoan," + B "em bày mà chị dọn" +
  C "thì em làm gì?" (cắt ở env min 0,71s và 2,43s). Nhóm A 1 âm tiết
  (env 20ms 1 bướu duy nhất) — xác nhận A chỉ có "Khoan,". t0.8 2 nhóm,
  đuôi lệch tới 0,44s; t1.0 dài 5,78s, loại.
- Bao sh080 t1.0: F0 202 (== ep022 Bao 201). 3 đoạn: A "Em trông chị" +
  B "vì" + C "sợ chị lại vứt phí." (cắt ở env min 0,90s và 1,16s).
  t0.6/t0.8 chỉ 1 nhóm (không có khoảng ngắt như native) — đuôi lệch
  tới 0,88s nếu đặt 1 đoạn.

### Vị trí đặt (clip-local, onset giọng nói — đo bằng energy envelope 48kHz,
### bucket 0,1s; KHÔNG dùng Whisper timestamps)

| Shot | Take | Đoạn / onset | Max lệch từ (vs native) |
|---|---|---|---|
| sh020 | bao-sh020-t1.0 | A 0,30 / B 0,92 | ~0,16s (nhóm A trôi đều) |
| sh040 | bao-sh040-t0.8 | A 1,30 / B1 2,30 / B2 3,80 | ~0,28s (đuôi sớm) |
| sh050 | thaomy-sh050-t0.8 | A 2,00 / B 4,80 | theo cửa miệng (không có native) |
| sh060 | bao-sh060-t0.6 | A 1,30 / B 3,00 | ~0,30s ("nên" sớm) |
| sh070 | thaomy-sh070-t0.6 | A 1,40 / B 2,36 / C 3,70 | ~0,18s |
| sh080 | bao-sh080-t1.0 | A 1,70 / B 2,34 / C 3,30 | ~0,10s |

- 0 atempo ở mọi câu. Mix numpy 2 kênh giống hệt nhau (không adelay).
  WAV tag 3 IEEE float, read-back diff 0,00000.
- Native tắt hẳn ở cả 6 shot (mux chỉ map mix, native không có đường vào
  file). sh050 nguồn vốn câm (không có track audio).

### Cửa miệng sh050 (clip câm — đo từ frame video)

- Contact sheet 2fps + frame-diff vùng miệng (crop x76–102, y80–93 @180×320):
  miệng mở rõ ~2,0–3,3s và ~4,8–5,8s, im 3,4–4,4s. Đặt A 2,00–3,58s,
  B 4,65–5,77s. (Diff 0,4–1,0s cao là do đầu/cổ xoay, không phải miệng nói —
  soi sheet thấy miệng đóng ở các frame đó.)

### Whisper base trên 6 file dubbed (16kHz, kiểm từ + 1 lần nói)

| Shot | Kết quả |
|---|---|
| sh020 | 8/8 từ, 1 lần nói ("ngay/2/nghè" = nhầm thanh của nghe/hay/nghe) |
| sh040 | 12/12 từ, 1 lần nói |
| sh050 | 7/7 từ, 1 lần nói ("Để/xào/khùng/dọng" = nhầm thanh) |
| sh060 | 10/10 từ, 1 lần nói |
| sh070 | 10/10 từ, 1 lần nói ("Hoàn" = nhầm thanh của "Khoan") |
| sh080 | 9/9 từ, 1 lần nói ("chồng" = nhầm thanh của "trông") |

Lưu ý: Whisper trên take clone 48kHz đưa thẳng vào model cho ra transcript
rác + timestamp vượt độ dài file — vì model tưởng input là 16kHz. Phải
resample về 16kHz trước (ffmpeg `-ar 16000`), lúc đó mới đúng.

## File dubbed

- `generated/sh020-take001-dubbed.mp4` (sha 1b9947c1…, 7,92s, video copy)
- `generated/sh040-take001-dubbed.mp4` (sha 9f8c7835…, 7,92s, video copy)
- `generated/sh050-take001-dubbed.mp4` (sha 87f6128b…, 8,00s, video copy)
- `generated/sh060-take001-dubbed.mp4` (sha da47fe3a…, 7,92s, video copy)
- `generated/sh070-take001-dubbed.mp4` (sha 379573b3…, 7,92s, video copy)
- `generated/sh080-take001-dubbed.mp4` (sha dae8f856…, 7,92s, video copy)
- Mix: `edit/dub-qc-ep024/mixes/sh0{20,40,50,60,70,80}-mix.wav` (tag 3, 48kHz stereo)
- Build script: `edit/build_ep024_dub.py`, log: `edit/dub-qc-ep024/build-log.json`
- QC từng shot: corr(final,mix) 0,9999–1,0000; per-channel L/R 1,0;
  silence 0,0; ch_diff < 0,001.

## Còn lại

- sh010/sh030: REJECT (mặt) — chưa lồng, chờ Richard chốt gen lại hay làm lại frame.
- Mức âm clone RMS ~0,10 (≈ −20 dB) ngang native (−18 đến −24 dB) — không
  cần gain; đoạn "Khoan," sh070 RMS 0,091 ngang B 0,101 / C 0,093 (đều,
  không phải riêng đoạn A nhỏ).

---

## Dub part 2 — sh010/sh030 take003 (2026-12-07, sau khi Richard DUYỆT take003 13:13 + lệnh "lồng giọng")

### Clone takes — Colab T4 session `ep024-dub2` (VieNeu v3 Turbo, script `~/workspace/colab-t4-test/ep024_dub_sh010_sh030.py`, 6 takes -> `~/workspace/colab-t4-test/ep024-dub/`; refs giống buổi sáng: ThaoMyVeo sha 3c3b8566). Session tạo mới (slot trống, `colab sessions` = none), exec xong, 6 take download, session stop + slot freed.

Lưu ý: `results.json` trong `ep024-dub/` đã bị ghi đè bởi run này (chỉ còn 6 take mới) — dữ liệu 18 take buổi sáng vẫn còn đủ trong bảng trên.

### Take đã chọn (speech span + F0 autocorrelation + syllable groups + Whisper base 16k)

| Câu | Take | Dài file / dài tiếng | F0 median |
|---|---|---|---|
| My sh010 "Báo, chị mới ra ngoài có năm phút mà ai bày ra đây?" | thaomy-sh010-t0.8 | 4,88s / 4,38s | 234 Hz |
| My sh030 "Rồi, lý do là gì?" | thaomy-sh030-t0.8 | 2,08s / 1,60s | 224 Hz |

- My sh010 t0.8: 3 nhóm: "Báo," 0.08–0.46s + "chị mới ra ngoài có 5 phút" 0.92–2.76s + "mà ai bày ra đây?" 3.14–4.46s. t0.6 chậm hơn (5,28s, F0 246), t1.0 vỡ 4 nhóm (chained placement lệch tới +0,57s) — đều loại.
- My sh030 t0.8: 2 nhóm: "Rồi," 0.10–0.48s + "lý do là gì?" 0.68–1.70s. t0.6/t1.0 khớp tương đương, chọn t0.8 (temp giữa, giống pick sh050 buổi sáng).

### Native take003 (cửa miệng đo bằng energy envelope 48kHz 0.1s + Whisper base 16k)

- sh010: nhóm A "Báo," ~0.84–1.34s, nhóm B 1.84–4.66s (khoảng lặng 1.34–1.84s). Whisper: Báo, 0.68 chỉ 1.68 mới 1.96 ra 2.20 ngoài 2.42 có 2.72 5 2.82 phút 3.02 mà 3.34 ai 3.48 bày 3.76 ra 4.00 đây 4.16. (Frame-diff miệng ở clip này nhiễu do đầu/tay chuyển động liên tục — không dùng làm căn cứ, chỉ soi contact sheet 2fps: miệng mở ~1.0–4.5s.)
- sh030: nhóm A "Rồi," 1.14–1.66s, nhóm B "lý do là gì?" 2.0–2.94s. Whisper: Rồi, 1.12 lý 2.08 do 2.20 là 2.36 gì 2.52.

### Vị trí đặt (clip-local, onset giọng nói — đo bằng energy envelope, KHÔNG dùng Whisper timestamps cho từ đầu vì smear)

| Shot | Take | Đoạn / onset | atempo | Max lệch từ (vs native Whisper, đo trên file dubbed) |
|---|---|---|---|---|
| sh010 | thaomy-sh010-t0.8 | A 0,84 / B 1,84 / C 3,40 | A x1.0, B+C x1.15 | ~0,12s |
| sh030 | thaomy-sh030-t0.8 | A 1,12 / B 2,00 | x1.0 | ~0,08s |

- **Vì sao sh010 dùng atempo 1.15 ở B+C (ghi rõ để lần sau khỏi tranh cãi):** native nói NHANH — 13 từ trong 3,78s (3,44 từ/s), clone đọc 2,97 từ/s. Đặt tự nhiên (0 atempo) thì đuôi lệch tới +0,42s ("ra/đây" muộn 0,42s, đuôi chạy quá miệng đóng 0,48s) — vượt mức loose buổi sáng chấp nhận (0,30s). atempo 1.15 (trần cho phép, chỉ đổi tempo, giữ nguyên pitch) trên B+C đưa max lệch về ~0,12s. KHÔNG kéo quá 1.15x; A giữ nguyên tốc độ. Đây là speed-up (giọng đọc nhanh hơn), không phải slow-down kéo dài âm tiết như lỗi 04/12.
- 0 atempo ở sh030. Mix numpy 2 kênh giống hệt nhau (không adelay). WAV tag 3 IEEE float, read-back diff 0,00000.
- Native tắt hẳn ở cả 2 shot (mux chỉ map mix, native không có đường vào file). corr(final,native) == corr(mix,native) baseline (0,1344 / 0,2015) — tức final chỉ chứa đúng mix, không lọt native.

### Whisper base trên 2 file dubbed (16kHz, kiểm từ + 1 lần nói)

| Shot | Kết quả |
|---|---|
| sh010 | 13/13 từ, 1 lần nói ("bảy" = nhầm thanh của "bày") |
| sh030 | 5/5 từ, 1 lần nói ("sáng" = nhầm của "do" — từ synth từ text cố định nên vẫn đủ; "Rồi," Whisper ghi 0,88 là smear từ đầu, onset năng lượng đặt ở 1,12) |

### File dubbed

- `generated/sh010-take003-dubbed.mp4` (sha 98a982a6…, 7,92s, video copy)
- `generated/sh030-take003-dubbed.mp4` (sha 3fc490db…, 7,92s, video copy)
- Mix: `edit/dub-qc-ep024/mixes/sh010-mix.wav`, `edit/dub-qc-ep024/mixes/sh030-mix.wav` (tag 3, 48kHz stereo)
- Build script: `edit/build_ep024_dub_sh010_sh030.py`, log: `edit/dub-qc-ep024/build-log-sh010-sh030.json`
- QC từng shot: corr(final,mix) 1,0000; per-channel L/R 1,0; silence 0,0; ch_diff < 0,001.

### QC chi tiết (đo trên file dubbed)

| Shot | corr(final,mix) | corr L | corr R | silence ngoài dub | ch_diff max | Whisper | Max lệch từ |
|---|---|---|---|---|---|---|---|
| sh010 | 1,0000 | 1,0 | 1,0 | 0,0 | 0,000269 | 13/13, 1 lần | ~0,12s |
| sh030 | 1,0000 | 1,0 | 1,0 | 0,0 | 0,000077 | 5/5, 1 lần | ~0,08s |

- sh010: speech đặt 0,81–4,53s; mix peak 0,610 (đoạn C to nhất, < 0,95 nên không gain).
- sh030: speech đặt 1,08–3,00s; mix peak 0,582.
- Master stage (chưa làm): nhớ cắt 2s cuối sh010 take003 theo lệnh Richard 13:02.
