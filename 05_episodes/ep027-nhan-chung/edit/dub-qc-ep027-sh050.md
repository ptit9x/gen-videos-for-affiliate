# ep027 sh050 take001 — dub QC (clone ThaoMyVeo)

## Kết quả: QC ĐẠT — chờ Richard duyệt bản lồng bằng tai

- File lồng: `generated/sh050-take001-dubbed.mp4`
  (sha `b7905669ffff7039e16b50d6398200b278d3dcb9127c37e65cd80e81cbc9edfe`,
  720×1280, 7.93s, video copy từ take001, audio AAC mono 48kHz 192k)
- File mix: `edit/wordalign/sh050-aligned.wav`
  (float32 IEEE tag 3 — xem mục WAV bên dưới)
- Build script: `edit/build_wordalign_sh050.py`
  (báo cáo build: `edit/wordalign-sh050-report.md`)

## 1. Speaker + onset (xác minh trước khi lồng)

- Speaker = My (không phải Báo): miệng My mở ở 1.70s (lúc âm "Hơi"),
  2.90s, 4.20s và 5.10s; miệng Báo khép trong mọi frame kiểm tra.
- Âm thừa "Hơi": burst năng lượng 1.48–1.86s (rms 0.15–0.26, 50%
  năng lượng <300Hz / 50% 300–3kHz — âm tiết có thanh thật, Whisper
  ghi 1.34s là smear). Âm này KHÔNG được lồng — nó biến mất cùng
  track native bị tắt hẳn.
- Onset câu chính xác minh bằng energy envelope (decode 48kHz stereo,
  bucket 0.02s): 2.70s (rms nhảy 0.008 → 0.108 ở 2.72s). Whisper ghi
  "đây" 2.56s là smear như skill đã cảnh báo.
- Cửa sổ miệng native (energy + Whisper cross-check):
  A "Đây là dép rách." 2.70–3.42s;
  B "Chị định vứt" 4.06–4.48s;
  C "tuần trước mà." 4.60–5.50s.
  Khoảng lặng: 1.86–2.70s, 3.44–4.02s, 4.48–4.60s, đuôi 5.52–7.93s.
- ĐÍNH CHÍNH số từ: câu chính có 10 từ đọc
  (Đây/là/dép/rách/chị/định/vứt/tuần/trước/mà) — con số 11 trong brief
  là đếm gộp cả âm thừa "Hơi". Whisper trên native nghe đủ 10 từ câu
  chính đúng thứ tự + "Hơi" ở đầu.

## 2. Clone (VieNeu v3 Turbo, Colab T4, session ep027-dub-sh050)

- Voice: ThaoMyVeo, enroll từ `ref-clip2.wav` (nguyên, không train).
- Takes (tốc độ tự nhiên, không hack speed TTS):
  `~/workspace/colab-t4-test/ep027-dub-sh050/thaomy-ep027-sh050-{a,b,c}.wav`
  + bản full-line backup `thaomy-ep027-sh050-full.wav`.
- Speech span thật (energy, ngưỡng 0.01, bucket 0.02s):
  A 1.08s (0.06–1.14), B 0.72s (0.06–0.78), C 0.94s (0.06–1.00).
  Full-line 3.90s.
- Whisper base KHÔNG prompt trên từng cụm đều nghe đủ từ đúng thứ tự
  (chỉ nhầm near-homophone, cùng loại ep016/sh060):
  A "Đây là sếp sách." (4 từ; "dép rách"→"sếp sách");
  B "Chỉ linh vật" (3 từ; "chị"→"chỉ", "định"→"linh", "vứt"→"vật");
  C "Tổn chấp mà" (3 từ; "tuần"→"tổn", "trước"→"chấp").
  Whisper CÓ prompt khôi phục đúng nguyên văn cả 3 cụm.

## 3. Word-alignment (mỗi từ ≤1.15x, thà khớp lỏng còn hơn giọng méo)

- Tỉ lệ clone/native: A 1.08/0.72 = 1.50x, B 0.72/0.42 = 1.71x,
  C 0.94/0.90 = 1.04x. Tất cả đặt ở atempo 1.15x (đồng đều trong cụm
  nên mỗi từ đều ≤1.15x), KHÔNG cắt ngắn từ nào.
- Đặt (sample-accurate bằng numpy, không adelay):
  A 2.70–3.69s, B 4.06–4.73s, C 4.73–5.60s.
- Tràn khỏi cửa miệng: A +0.27s, B +0.25s, C +0.10s.
  Cụm C bắt đầu muộn 0.13s (4.73s thay vì 4.60s) do cụm B tràn sang
  (cursor logic như sh060).
  Dub kết thúc 5.60s; video 7.93s còn 2.33s lặng đuôi.
  Mức tràn nhỏ hơn ep020 đã được Richard chấp nhận (+0.45/+0.55s).

## 4. WAV float32 (header IEEE tag 3)

- `edit/wordalign/sh050-aligned.wav`: byte offset 20 = 3 (đã verify);
  ffprobe báo `pcm_f32le` (không phải `pcm_s32le`).
- Read-back: max abs diff = 0.00000000, corr = 1.000000.

## 5. QC bản lồng (trên file dubbed mp4)

- Whisper base KHÔNG prompt: đủ 10/10 từ đúng thứ tự —
  "Đây là xếp xách, chỉ đỉnh phức tôn trước mà."
  (xếp=dép, xách=rách, chỉ=chị, đỉnh=định, phức=vứt, tôn=tuần —
  artifact Whisper trên giọng clone, cùng loại đã gặp ở ep016/sh060;
  prompted trên từng cụm khôi phục đúng nguyên văn).
  Lưu ý: Whisper CÓ prompt trên bản dubbed khôi phục đúng tới "vứt"
  rồi lặp "tuần" vào khoảng lặng đuôi — artifact lặp của Whisper trên
  silence, không phải lỗi clone (năng lượng đuôi ≈ 0, xem dưới).
- Năng lượng ngoài cửa sổ lồng [2.70–5.60s]: bucket 0.1s max RMS =
  0.000167 (trước 2.65s và sau 5.65s); sample-accurate: trước 2.70s
  rms 0.000032, sau 5.60s rms 0.000056, max abs 0.005 — sàn nhiễu AAC
  192k, không phải tiếng gốc. Âm "Hơi" gốc (rms 0.15–0.26 ở 1.48–
  1.86s) đã biến mất hoàn toàn: bucket 1.5–1.9s trên bản lồng <0.001.
- Corr dubbed-vs-native theo kênh: L -0.0323, R -0.0323 (≈ 0) —
  không còn tiếng Veo gốc trong bản lồng (kể cả vùng thoại, corr
  -0.0348).
- Corr dubbed-vs-aligned mix: 0.999994 (≈ 1.0).
- Peak: aligned 0.584, dubbed mp4 0.583 (AAC 192k, không clip).
- Miệng ở biên từ: mở ở 2.90s ("là"), 3.40s ("rách"), 4.30s
  ("định"), 4.90s ("trước", môi mím nhẹ đang nói), 5.30s ("mà",
  cười) — miệng My chuyển động suốt cửa sổ lồng; miệng Báo khép
  mọi frame.

## 6. Lệch còn tồn tại (khai báo rõ)

1. Tràn cụm A +0.27s / B +0.25s: "rách" và "vứt" nói trên miệng đã
   khép từ ~3.42s / ~4.48s (miệng native khép trong khoảng lặng giữa
   các cụm). Khớp lỏng, chấp nhận theo luật ≤1.15x; mức tràn nhỏ hơn
   sh060 (+0.48/+0.52s) đã duyệt.
2. Cụm C bắt đầu muộn 0.13s (4.73s thay vì 4.60s) do cụm B tràn sang;
   "tuần" đặt muộn hơn miệng native ~0.13s.
3. Cụm B native chỉ 0.42s cho 3 từ (nói rất nhanh) trong khi clone cần
   0.72s — "Chị định vứt" trôi đều muộn dần trong cụm, không thể khớp
   khít mà không vượt 1.15x.
4. Whisper (không prompt) vẫn nghe nhầm 6 từ theo mẫu near-homophone
   (xếp/xách/chỉ/đỉnh/phức/tôn) — tai Richard là quyết định cuối,
   như mọi lần.
5. Sàn nhiễu AAC ngoài cửa sổ lồng: bucket max RMS 0.000167 (không
   phải 0.000000 tuyệt đối như sh060) — là nhiễu mã hóa, không phải
   lọt tiếng gốc (corr ≈ 0, âm "Hơi" đã biến mất).

## 7. Ghi chú khác

- Native tắt HẲN (mute), không ducking — theo skill + luật hiện hành.
  Âm thừa "Hơi" chỉ biến mất được nhờ mute hẳn; ducking -20dB vẫn để
  nó nghe được dưới clone.
- Session Colab ep027-dub-sh050 (T4) đã stop sau khi download xong,
  không còn session active.
- Không đụng 5 shot còn lại, không dựng master, không gen lại clip Veo.
