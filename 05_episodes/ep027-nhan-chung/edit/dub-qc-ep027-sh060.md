# ep027 sh060 take001 — dub QC (clone ThaoMyVeo)

## Kết quả: QC ĐẠT — chờ Richard duyệt bản lồng bằng tai

- File lồng: `generated/sh060-take001-dubbed.mp4`
  (sha `0a21c6798ce2674e8b73cfd218cd02d0a2188908ed01c2839da9e9de948c785b`,
  720×1280, 7.93s, video copy từ take001, audio AAC mono 48kHz 192k)
- File mix: `edit/wordalign/sh060-aligned.wav`
  (float32 IEEE tag 3 — xem mục WAV bên dưới)
- Build script: `edit/build_wordalign_sh060.py`
  (báo cáo build: `edit/wordalign-sh060-report.md`)

## 1. Speaker + onset (xác minh trước khi lồng)

- Speaker = My (không phải Báo): miệng My mở ở 2.50s và 5.20s, miệng Báo
  khép trong mọi frame kiểm tra (0.80/2.50/5.20s).
- Onset thoại xác minh bằng energy envelope (decode 48kHz stereo,
  bucket 0.1s): cụm A bắt đầu 0.68s (mềm 0.68–1.0, mạnh 1.10–1.95).
  Năng lượng 0.00–0.36s là tiếng thump <300Hz (91% năng lượng <300Hz),
  KHÔNG phải tiếng nói — từ "Ờ" không nằm ở 0.0s. Whisper ghi từ đầu
  0.00s là smear như skill đã cảnh báo.
- Cửa sổ miệng native (energy + Whisper cross-check):
  A "Ờ. Kho này phê duyệt." 0.68–1.95s;
  B "Đồ của chị bị chó giữ." 2.32–3.95s;
  C "bạn lấy lại, hay cho hẳn nó?" 4.12–5.74s.
  Khoảng lặng: 2.0–2.3s, 4.0s, đuôi 5.8–7.93s.

## 2. Clone (VieNeu v3 Turbo, Colab T4, session ep027-dub)

- Voice: ThaoMyVeo, enroll từ `ref-clip2.wav` (nguyên, không train).
- Takes (tốc độ tự nhiên, không hack speed TTS):
  `~/workspace/colab-t4-test/ep027-dub-sh060/thaomy-ep027-sh060-{a,b,c}.wav`
  + bản full-line backup `thaomy-ep027-sh060-full.wav`.
- Speech span thật (energy, ngưỡng 0.01): A 1.95s (0.05–2.00),
  B 1.85s (0.05–1.90), C 2.40s (0.05–2.45). Full-line 6.90s.
- Whisper base KHÔNG prompt trên từng cụm đều nghe đủ từ đúng thứ tự
  (chỉ nhầm near-homophone hệ thống, cùng loại ep016):
  A "Oh! Khóa 9 phê duyệp!" (5 từ; "này"→"9");
  B "Rô khổ chí mị cháu sử" (6 từ);
  C "bạn lấy lại hay cho hắn nó" (7 từ; "hẳn"→"hắn").
  Whisper CÓ prompt khôi phục đúng nguyên văn cả 3 cụm, kể cả "này"
  ở 0.98s trong cụm A — "9" là lỗi của Whisper, không phải của clone.

## 3. Word-alignment (mỗi từ ≤1.15x, thà khớp lỏng còn hơn giọng méo)

- Tỉ lệ clone/native: A 1.95/1.27 = 1.54x, B 1.85/1.63 = 1.14x,
  C 2.40/1.62 = 1.48x. Tất cả đặt ở atempo 1.15x (đồng đều trong cụm
  nên mỗi từ đều ≤1.15x), KHÔNG cắt ngắn từ nào.
- Đặt (sample-accurate bằng numpy, không adelay):
  A 0.68–2.43s, B 2.43–4.08s, C 4.12–6.26s.
- Tràn khỏi cửa miệng: A +0.48s, B +0.13s, C +0.52s (đuôi).
  Dub kết thúc 6.26s; video 7.93s còn 1.67s lặng đuôi.
  Mức tràn cùng loại với ep020 đã được Richard chấp nhận (+0.45/+0.55s).
- "bạn" (từ nối quan trọng ở chỗ nhòe native) đặt đúng 4.12s = onset
  miệng native của nó.

## 4. WAV float32 (header IEEE tag 3)

- `edit/wordalign/sh060-aligned.wav`: byte offset 20 = 3 (đã verify);
  ffprobe báo `pcm_f32le` (không phải `pcm_s32le`).
- Read-back: max abs diff = 0.00000000, corr = 1.000000.

## 5. QC bản lồng (trên file dubbed mp4)

- Whisper base KHÔNG prompt: đủ 19/19 từ đúng thứ tự —
  "Ờ, khó này phê duyệt đô của chị bị cháu xử, bạn lấy lại, hay cho hả nó?"
  (khó=Kho, đô=Đồ, cháu=chó, xử=giữ, hả=hẳn — artifact Whisper trên
  giọng clone, cùng loại đã gặp ở ep016; prompted khôi phục đúng).
- Năng lượng ngoài cửa sổ lồng [0.68–6.26s]: max RMS = 0.000000
  (trước 0.65s và sau 6.30s đều = 0) — không lọt tiếng gốc, không bed.
- Corr dubbed-vs-native theo kênh: L -0.0104, R -0.0106 (≈ 0) —
  không còn tiếng Veo gốc trong bản lồng.
- Corr dubbed-vs-aligned mix: 0.999994 (≈ 1.0).
- Peak: aligned 0.622, dubbed mp4 0.440 (AAC 192k, không clip).
- Miệng ở biên từ: mở ở 1.70s ("phê") và 4.30s ("lấy"); ở 5.90s
  ("nó") miệng gần khép, nụ cười nhẹ — đúng như tràn +0.52s đã ghi.

## 6. Lệch còn tồn tại (khai báo rõ)

1. Tràn đuôi +0.52s: từ "nó" (5.83–6.26s đặt) nói trên miệng đã
   khép từ ~5.74s. Khớp lỏng, chấp nhận theo luật ≤1.15x.
2. Cụm A trôi muộn dần: "này"/"phê"/"duyệt" đặt muộn hơn miệng native
   ~0.3–0.4s (native nói "Ờ Kho" rất nhanh trong 0.40s, clone cần
   1.06s cho 2 từ đó — không thể khớp khít mà không vượt 1.15x).
3. Cụm B bắt đầu muộn 0.11s (2.43s thay vì 2.32s) do cụm A tràn sang.
4. Whisper (không prompt) vẫn nghe nhầm 5 từ theo mẫu near-homophone
   (khó/đô/cháu/xử/hả) — tai Richard là quyết định cuối, như mọi lần.

## 7. Ghi chú khác

- Native tắt HẲN (mute), không ducking — theo skill + luật hiện hành.
- Session Colab ep027-dub (T4) đã stop sau khi download xong, không
  còn session active.
- Không đụng 5 shot còn lại, không dựng master, không gen lại clip Veo.
