# ep029 sh020 take001 — dub QC v2 (clone ThaoMyVeo, phonetic fix)

## Kết quả: QC ĐẠT — chờ Richard duyệt bản lồng v2 bằng tai

- File lồng v2: `generated/sh020/sh020-take001-dubbed-v2.mp4`
  (sha `be4be2566d219f264596aaca929af279bac588170882d4a5e9516ba482fe7f0b`,
  720×1280, 8.00s, video copy từ take001, audio AAC mono 48kHz 192k)
- File mix: `edit/wordalign/sh020-aligned-v2.wav`
  (float32 IEEE tag 3 — xem mục WAV bên dưới)
- Build script: `edit/build_wordalign_sh020_v2.py`
  (báo cáo build: `edit/wordalign-sh020-v2-report.md`)
- Bản lồng v1 KHÔNG bị ghi đè: `generated/sh020/sh020-take001-dubbed.mp4`
  (sha `d2cb2295…`) giữ lại làm bằng chứng so sánh.

## 0. Vì sao có v2 (lỗi v1 do tai Richard bắt)

- v1 QC máy đạt (Whisper đủ 14/14 từ) nhưng Richard nghe bằng tai và loại:
  từ "iPhone" trong bản lồng v1 đọc không chính xác.
- Kiểm chứng: Whisper base KHÔNG prompt trên bản lồng v1 nghe
  "…quay phong mới" (iPhone → "phong"), trong khi cùng đoạn ở bản gốc
  Veo nghe "ai phụn" — giọng gốc nói đúng, clone đọc sai từ tiếng Anh.
- Cách sửa (tiền lệ: `ep014_dub_thaomy_sh020_phonetic.py`, "Pa-ra-sai"
  cho "Parasite"): CHỈ đổi đầu vào TTS ở đúng từ đó — viết phiên âm
  tiếng Việt "ai phôn" thay cho "iPhone" khi gen giọng. Phụ đề/caption
  lúc dựng master VẪN giữ chữ "iPhone" (việc của khâu dựng, không phải
  việc này). Script/kịch bản không đổi từ nào.

## 1. Speaker + onset (giữ nguyên từ v1 — cùng video, cùng cửa sổ miệng)

- Speaker = My: miệng My mở ở 2.50s, 4.90s, 6.20s; miệng Báo khép
  trong mọi frame kiểm tra (đã xác minh ở v1, không đổi).
- Onset thoại 2.08s (energy envelope; Whisper ghi "Tối" 1.82s là smear).
- Cửa sổ miệng native (không đổi):
  A "Tối qua nó đăng bài khoe iPhone mới," 2.08–4.31s;
  B "ghi:" 4.70–5.07s;
  C "tự thưởng cho bản thân." 5.62–6.77s.
  Khoảng lặng: 4.32–4.68s, 5.08–5.61s, đuôi 6.78–8.00s.
- Trim dùng lúc dựng master (từ QC clip gốc): ~1.7–7.0s.
  Cửa sổ lồng 2.08–6.93s nằm gọn trong trim này.

## 2. Clone v2 (VieNeu v3 Turbo, Colab T4, session ep029-dub-sh020-v2)

- Voice: ThaoMyVeo, enroll từ `ref-clip2.wav` (nguyên, không train).
- Chỉ gen lại cụm A với phiên âm mới; B và C TÁI DÙNG file v1 nguyên
  vẹn (`thaomy-ep029-sh020-b.wav`, `thaomy-ep029-sh020-c.wav`):
  `~/workspace/colab-t4-test/ep029-dub-sh020-v2/thaomy-ep029-sh020-v2-{a1,a2,a3,full}.wav`
  + bản full-line backup `thaomy-ep029-sh020-v2-full.wav`.
- Speech span thật (energy, ngưỡng 0.01, bucket 0.02s):
  A: a1 2.66s (0.06–2.72), a2 2.68s (0.08–2.76), a3 2.92s (0.08–3.00)
  — CHỌN a1 (nhanh nhất, theo skill: chọn take gần cửa miệng nhất).
  B 0.36s, C 1.46s (v1, không đổi). Full-line v2 5.06s.
- Whisper base CÓ prompt trên từng take A đều khôi phục đúng nguyên văn:
  "Tối qua nó đăng bài khoe ai phôn mới." — a1 (ai 1.68, phôn 1.98),
  a2 (ai 1.64, phôn 2.00), a3 (ai 2.06, phôn 2.30).
- Whisper base KHÔNG prompt trên bản full-line v2 nghe đúng nguyên văn
  cả câu, kể cả "ai phôn":
  "Tối qua nó đang bài khuê ai phôn mới / ghi tự thưởng cho bản thân"
  (đủ 14/14 từ đúng thứ tự; "đang/khuê" là artifact near-homophone
  quen thuộc). Đây là bằng chứng quyết định rằng TTS đọc "ai phôn"
  đúng: cùng giọng, cùng cách viết, cùng session — chỉ khác là câu đầy
  đủ cho Whisper đủ ngữ cảnh.
- Whisper KHÔNG prompt trên từng take A riêng lẻ nghe "ai phùn" (a1),
  "i phụn" (a2), "ai phân" (a3) — cùng loại artifact Whisper trên audio
  clone ngắn đã gặp ở v1 ("nằm/quay/phong/đi/ự"): Whisper lẫn nguyên
  âm khi thiếu ngữ cảnh câu. Không phải bằng chứng TTS đọc sai, vì
  (1) text TTS đưa vào đúng là "ai phôn" — VieNeu gen từ text, không
  bịa nguyên âm khác; (2) bản full-line cùng session được Whisper
  không prompt nghe đúng "ai phôn"; (3) Whisper có prompt khôi phục
  đúng "ai phôn" ở cả 3 take A. Tai Richard là quyết định cuối, như
  mọi lần — kiểm tra bắt buộc trên bản lồng hoàn chỉnh ở mục 5 dưới
  đây (ngữ cảnh đầy đủ câu) mới là thước đo chính thức.
- Cụm B ("ghi:", 0.36s) giữ nguyên xác minh gián tiếp của v1 (text TTS
  đúng "ghi:", cùng giọng đọc "ghi" rõ trong full-line take, cấu trúc
  âm thanh 1 âm tiết hữu thanh; Whisper prompted trên bản lồng khôi
  phục đúng "ghi" trong câu — xem mục 5).

## 3. Word-alignment (mỗi từ ≤1.15x, thà khớp lỏng còn hơn giọng méo)

- Tỉ lệ clone/native: A 2.66/2.23 = 1.19x, B 0.36/0.37 = 0.97x,
  C 1.46/1.15 = 1.27x. Atempo: A 1.15x (capped), B 1.00x (không kéo),
  C 1.15x (capped). Không cắt ngắn từ nào.
- Đặt (sample-accurate bằng numpy, không adelay):
  A 2.08–4.45s, B 4.70–5.11s, C 5.62–6.93s.
  (Span đặt gồm đuôi pad 0.05s gần như lặng của file TTS;
  phần thoại NGHE ĐƯỢC kết thúc: A 4.39s, B 5.06s, C 6.89s — giống v1.)
- Tràn khỏi cửa miệng (phần nghe được): A +0.08s, B 0.00s, C +0.12s.
  Dub kết thúc nghe được 6.89s; video 8.00s còn 1.11s lặng đuôi.
  A tràn nhiều hơn v1 (+0.01s) vì take A phiên âm đọc chậm hơn
  (2.66s so với 2.46s của take a4 v1) — vẫn nhỏ hơn nhiều so với
  ep027 sh060 (+0.48/+0.13/+0.52) đã được Richard chấp nhận.
- "ghi" đặt đúng 4.70s = onset miệng native của nó (như v1).

## 4. WAV float32 (header IEEE tag 3)

- `edit/wordalign/sh020-aligned-v2.wav`: byte offset 20 = 3 (đã verify);
  ffprobe báo `pcm_f32le` (không phải `pcm_s32le`).
- Read-back: max abs diff = 0.00000000, corr = 1.000000.

## 5. QC bản lồng v2 (trên file dubbed-v2 mp4) — ĐIỂM KIỂM TRA BẮT BUỘC

- **Whisper base KHÔNG prompt — ĐẠT:** đủ 14/14 từ đúng thứ tự —
  "Tối qua nó đang bài khỏe ai phôn mới, đi tự thưởng cho bản thân."
  (đang=đăng, khỏe=khoe, đi=ghi — artifact Whisper trên giọng clone,
  cùng loại đã gặp ở v1/ep027).
  **"ai phôn" nghe đúng ở đúng vị trí** (ai 3.54s, phôn 3.74s).
  **"phong" đã biến mất.** Đây chính là lỗi v1 bị loại — đã sửa.
  Whisper CÓ prompt khôi phục đúng nguyên văn gần như toàn bộ:
  "Tối qua nó đăng bài khoe ai phôn mới, ghi đi, tự thưởng cho bản thân."
  ("ghi đi" là Whisper tách đôi cụm B 0.36s; đoạn [6.78–7.98s] là ảo
  giác trên khoảng lặng sau khi dub dứt — năng lượng ở đó ~0, xem dưới.)
- Năng lượng ngoài cửa sổ lồng (sample-accurate trên bản lồng v2):
  trước 2.08s rms 0.000009; khoảng lặng A–B (4.45–4.70s)
  rms 0.000375; khoảng lặng B–C (5.11–5.62s) rms 0.000000;
  sau 6.93s rms 0.000073 — toàn bộ ở sàn nhiễu AAC 192k, không
  phải tiếng gốc. (Bucket 2.0–2.1s đọc 0.032 là artifact đo theo
  bucket như v1 đã giải thích: 0.02s đầu của cụm A nằm trong bucket
  đó; v1 đọc 0.065 ở cùng bucket. Khoảng lặng A–B 0.000375 là
  ringing AAC + đuôi pad của chính file TTS clone — file a1 có
  rms đuôi 0.0032 sau khi thoại dứt, cùng mức với file a4 của v1
  (0.0045); không phải tiếng native lọt.)
- Corr dubbed-v2-vs-native theo kênh: L -0.0016, R -0.0004 (≈ 0) —
  không còn tiếng Veo gốc trong bản lồng (tốt hơn v1: 0.0047/0.0034).
- Corr dubbed-v2-vs-aligned-v2 mix: 0.999996 (≈ 1.0).
- Peak: aligned-v2 0.555, dubbed-v2 mp4 0.555 (AAC 192k, không clip).
- Miệng ở biên từ: giữ nguyên xác minh v1 (mở ở 2.50s, 4.90s, 6.20s;
  ở 6.85s miệng gần khép, cười nhẹ — đúng như tràn C +0.12s đã ghi);
  onset đặt lồng không đổi (A 2.08s, B 4.70s, C 5.62s), chỉ audio
  cụm A thay bằng take phiên âm.

## 6. So sánh v2 với v1

- **Tốt hơn — lỗi chính đã sửa:** "iPhone" → "ai phôn" nghe đúng
  (unprompted Whisper trên bản lồng hoàn chỉnh: "ai phôn", không còn
  "phong"). Đây là lý do duy nhất làm v2.
- **Tệ hơn một chút — tràn cụm A:** +0.08s (v1 +0.01s) vì take A
  phiên âm đọc chậm hơn (2.66s vs 2.46s). Vẫn trong luật ≤1.15x và
  nhỏ hơn nhiều so với mức ep027 đã duyệt (+0.52s).
- **Không đổi:** cụm B, C (cùng file v1, cùng atempo, cùng tràn
  0.00s/+0.12s); onset, trim (~1.7–7.0s), WAV tag 3, native tắt hẳn.
- **Tốt hơn nhẹ:** corr vs native gần 0 hơn (L -0.0016/R -0.0004
  so với v1 0.0047/0.0034).

## 7. Ghi chú khác

- Native tắt HẲN (mute), không ducking — theo skill + luật hiện hành.
- Session Colab ep029-dub-sh020-v2 (T4) đã stop sau khi download xong,
  không còn session active, không orphan.
- Không đụng 5 shot còn lại (sh050 lồng v1 giữ nguyên), không dựng
  master, không gen lại clip Veo.
- Không sửa `episode.yaml` / `work-log.md` theo lệnh — parent tự ghi
  lại sau.
