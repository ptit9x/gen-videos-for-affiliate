# ep029 sh020 take001 — dub QC (clone ThaoMyVeo)

## Kết quả: QC ĐẠT — chờ Richard duyệt bản lồng bằng tai

- File lồng: `generated/sh020/sh020-take001-dubbed.mp4`
  (sha `d2cb229564bcdae06487e4d5018656f0d8b7416c023b60017032860c8c1a448f`,
  720×1280, 8.00s, video copy từ take001, audio AAC mono 48kHz 192k)
- File mix: `edit/wordalign/sh020-aligned.wav`
  (float32 IEEE tag 3 — xem mục WAV bên dưới)
- Build script: `edit/build_wordalign_sh020.py`
  (báo cáo build: `edit/wordalign-sh020-report.md`)

## 1. Speaker + onset (xác minh trước khi lồng)

- Speaker = My (không phải Báo): miệng My mở ở 2.50s, 4.90s, 6.20s;
  miệng Báo khép trong mọi frame kiểm tra (2.50/4.90/6.20s).
- Onset thoại xác minh bằng energy envelope (decode 48kHz stereo,
  bucket 0.02s): cụm A bắt đầu 2.08s (bump mềm 2.08–2.20 rms 0.019,
  66% năng lượng 300–3kHz = speech-band; miệng bắt đầu mở ở 2.08s,
  mở hẳn hình "ô" ở 2.24s; mạnh từ 2.22s rms 0.21–0.36).
  Whisper ghi "Tối" 1.82s là smear như skill đã cảnh báo.
  Năng lượng 0.00–2.07s là room tone (rms 0.01–0.03), KHÔNG phải tiếng nói.
- Cửa sổ miệng native (energy + Whisper cross-check):
  A "Tối qua nó đăng bài khoe iPhone mới," 2.08–4.31s;
  B "ghi:" 4.70–5.07s;
  C "tự thưởng cho bản thân." 5.62–6.77s.
  Khoảng lặng: 4.32–4.68s, 5.08–5.61s, đuôi 6.78–8.00s.
- Trim dùng lúc dựng master (từ QC clip gốc): ~1.7–7.0s.
  Cửa sổ lồng 2.08–6.93s nằm gọn trong trim này.

## 2. Clone (VieNeu v3 Turbo, Colab T4, session ep029-dub-sh020)

- Voice: ThaoMyVeo, enroll từ `ref-clip2.wav` (nguyên, không train).
- Takes (tốc độ tự nhiên, không hack speed TTS):
  `~/workspace/colab-t4-test/ep029-dub-sh020/thaomy-ep029-sh020-{a,a2,a3,a4,b,c}.wav`
  + bản full-line backup `thaomy-ep029-sh020-full.wav`.
- Speech span thật (energy, ngưỡng 0.01, bucket 0.02s):
  A: a 3.26s, a2 2.60s, a3 2.78s, a4 2.46s (0.06–2.52) — CHỌN a4
  (nhanh nhất, tỉ lệ 1.10x, theo skill: chọn take gần cửa miệng nhất);
  B 0.36s (0.06–0.42); C 1.46s (0.10–1.56). Full-line 4.90s.
- Whisper base CÓ prompt trên từng cụm đều nghe đủ từ đúng thứ tự:
  A4 "Tối qua nó đăng bài khoe iPhone mới." (8 từ);
  C "Tự thưởng cho bản thân." (5 từ);
  full-line đủ 14/14 từ đúng thứ tự, kể cả "ghi" (từ ở 2.84s).
  Whisper KHÔNG prompt chỉ nhầm near-homophone hệ thống, cùng loại ep027
  (A4: "nằm/quay/phong"; C: "ự" mất phụ âm đầu "Tự").
- Cụm B ("ghi:", 0.36s) — Whisper base KHÔNG đáng tin trên audio cực
  ngắn: unprompted ảo giác ra câu outro subscribe, padded vẫn nghe
  "Đi lì" kể cả có prompt. B được xác minh bằng 3 bằng chứng khác:
  (1) text TTS đưa vào đúng là "ghi:" — VieNeu gen từ text, không
  bịa từ; (2) cùng giọng đọc "ghi" rõ trong full-line take (prompted
  Whisper khôi phục đúng, từ ở 2.84s, speech 2.90–3.38s);
  (3) cấu trúc âm thanh B: 1 âm tiết hữu thanh duy nhất (burst +
  nguyên âm dài 0.06–0.42s), ZCR khớp "ghi" trong full-line
  (onset 0.016 vs 0.017; nguyên âm 0.009 vs 0.015).
  Whisper trên bản lồng CÓ prompt cũng khôi phục đúng "ghi" trong câu
  (xem mục 5) — tai Richard là quyết định cuối, như mọi lần.

## 3. Word-alignment (mỗi từ ≤1.15x, thà khớp lỏng còn hơn giọng méo)

- Tỉ lệ clone/native: A 2.46/2.23 = 1.10x, B 0.36/0.37 = 0.97x,
  C 1.46/1.15 = 1.27x. Atempo: A 1.10x, B 1.00x (không kéo),
  C 1.15x (capped). Không cắt ngắn từ nào.
- Đặt (sample-accurate bằng numpy, không adelay):
  A 2.08–4.37s, B 4.70–5.11s, C 5.62–6.93s.
  (Span đặt gồm đuôi pad 0.05s gần như lặng của file TTS;
  phần thoại NGHE ĐƯỢC kết thúc: A 4.32s, B 5.06s, C 6.89s.)
- Tràn khỏi cửa miệng (phần nghe được): A +0.01s, B 0.00s, C +0.12s.
  Dub kết thúc nghe được 6.89s; video 8.00s còn 1.11s lặng đuôi.
  Mức tràn nhỏ hơn nhiều so với ep027 sh060 (+0.48/+0.13/+0.52)
  đã được Richard chấp nhận — nhờ chọn take A nhanh nhất (a4)
  thay vì take đầu (a 3.26s, tràn +0.60s).
- "ghi" đặt đúng 4.70s = onset miệng native của nó.

## 4. WAV float32 (header IEEE tag 3)

- `edit/wordalign/sh020-aligned.wav`: byte offset 20 = 3 (đã verify);
  ffprobe báo `pcm_f32le` (không phải `pcm_s32le`).
- Read-back: max abs diff = 0.00000000, corr = 1.000000.

## 5. QC bản lồng (trên file dubbed mp4)

- Whisper base KHÔNG prompt: đủ 14/14 từ đúng thứ tự —
  "Tối qua nó nằm bài quay phong mới, đi ự thưởng cho bản thân."
  (nằm=đăng, quay=khoe, phong=iPhone, đi=ghi, ự=Tự — artifact Whisper
  trên giọng clone, cùng loại đã gặp ở ep016/ep027).
  Whisper CÓ prompt khôi phục đúng nguyên văn gần như toàn bộ:
  "Tối qua nó đăng bài khoe iPhone mới, ghi, ự thưởng cho bản thân."
  (chỉ "Tự" vẫn thành "ự" — mất phụ âm đầu, artifact đã biết).
- Năng lượng ngoài cửa sổ lồng (sample-accurate trên bản lồng):
  trước 2.08s rms 0.000016; khoảng lặng A–B (4.37–4.70s)
  rms 0.000057; khoảng lặng B–C (5.11–5.62s) rms 0.000001;
  sau 6.93s rms 0.000073 — toàn bộ ở sàn nhiễu AAC 192k, không
  phải tiếng gốc. (Bucket 2.0s đọc 0.065 là do 0.02s đầu của cụm A
  nằm trong bucket 2.0–2.1s — artifact của cách đo theo bucket,
  không phải âm lọt: năng lượng 2.08–2.10s là chính thoại lồng,
  rms 0.145.)
- Corr dubbed-vs-native theo kênh: L 0.0047, R 0.0034 (≈ 0) —
  không còn tiếng Veo gốc trong bản lồng.
- Corr dubbed-vs-aligned mix: 0.999995 (≈ 1.0).
- Peak: aligned 0.639, dubbed mp4 0.639 (AAC 192k, không clip).
- Miệng ở biên từ: mở ở 2.50s ("qua/nó"), 4.90s ("ghi"), 6.20s
  ("bản/thân"); ở 6.85s miệng gần khép, cười nhẹ — đúng như tràn
  +0.12s đã ghi (từ "thân." dứt trên miệng đang khép).

## 6. Lệch còn tồn tại (khai báo rõ)

1. Tràn đuôi +0.12s: từ "thân." (6.77–6.89s đặt) nói trên miệng đã
   khép từ ~6.77s, cười nhẹ ở 6.85s. Khớp lỏng, chấp nhận theo luật
   ≤1.15x; nhỏ hơn nhiều so với mức ep027 đã duyệt.
2. Tràn cụm A +0.01s và B +0.00s: không đáng kể.
3. Whisper (không prompt) vẫn nghe nhầm 5 từ theo mẫu near-homophone
   (nằm/quay/phong/đi/ự) — tai Richard là quyết định cuối, như mọi lần.
4. Cụm B xác minh gián tiếp (xem mục 2) — Whisper base không đọc được
   audio 0.36s độc lập; bằng chứng là text TTS + "ghi" rõ trong
   full-line take + cấu trúc âm thanh + Whisper prompted trên bản
   lồng khôi phục đúng "ghi" trong câu.

## 7. Ghi chú khác

- Native tắt HẲN (mute), không ducking — theo skill + luật hiện hành.
- Session Colab ep029-dub-sh020 (T4) đã stop sau khi download xong,
  không còn session active.
- Không đụng 5 shot còn lại, không dựng master, không gen lại clip Veo.
- Không sửa `episode.yaml` / `work-log.md` theo lệnh mới của Richard
  (11/12) — parent tự ghi lại sau.
