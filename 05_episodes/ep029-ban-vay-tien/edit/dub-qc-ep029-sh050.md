# ep029 sh050 take001 — dub QC (clone ThaoMyVeo)

## Kết quả: QC ĐẠT — chờ Richard duyệt bản lồng bằng tai

- File lồng: `generated/sh050/sh050-take001-dubbed.mp4`
  (sha `40359d6d3d90ef613c4a3f87cad270743964921f75ff348de119aa3fe4dcaa46`,
  720×1280, 8.00s, video copy từ take001, audio AAC mono 48kHz 192k)
- File mix: `edit/wordalign/sh050-aligned.wav`
  (float32 IEEE tag 3 — xem mục WAV bên dưới)
- Build script: `edit/build_wordalign_sh050.py`
  (báo cáo build: `edit/wordalign-sh050-report.md`)
- TTS takes: `~/workspace/colab-t4-test/ep029-dub-sh050/thaomy-ep029-sh050-{a,b,c,d}.wav`
  + bản full-line backup `thaomy-ep029-sh050-full.wav`

## 1. Speaker + onset (xác minh trước khi lồng)

- Speaker = My (không phải Báo): miệng My mở ở 0.50s, 1.70s, 3.00s và
  4.30s; miệng Báo khép trong mọi frame kiểm tra.
- Onset thoại xác minh bằng energy envelope (decode 48kHz stereo,
  bucket 0.02s): 0.10s (bucket 0.02–0.10s rms 0.011–0.019 là sàn phòng,
  nhảy 0.032 ở 0.10s rồi 0.076 ở 0.12s). Whisper ghi "Sáng" 0.00s là
  smear như skill đã cảnh báo.
- Cửa sổ miệng native (energy + Whisper cross-check) — 4 cụm (câu có
  4 nhịp nghỉ, không phải 3 như ep027):
  A "Sáng nay nó trả đủ," 0.10–1.18s;
  B "ghi đúng câu:" 1.44–2.18s;
  C "Trả cho đứa tính toán," 2.54–3.60s;
  D "rồi chặn tôi." 3.94–4.78s.
  Khoảng lặng: 1.20–1.42s, 2.20–2.52s, 3.62–3.92s, đuôi 4.80–8.00s.
- Whisper trên native nghe đủ 16/16 từ đúng thứ tự
  ("tính"/"tôi" nghe nhầm thanh điệu thành "ống" — artifact quen thuộc).

## 2. Clone (VieNeu v3 Turbo, Colab T4, session ep029-dub-sh050)

- Voice: ThaoMyVeo, enroll từ `ref-clip2.wav` (nguyên, không train).
- Takes (tốc độ tự nhiên, không hack speed TTS):
  `~/workspace/colab-t4-test/ep029-dub-sh050/thaomy-ep029-sh050-{a,b,c,d}.wav`
  + bản full-line backup `thaomy-ep029-sh050-full.wav` (speech 5.78s).
- Speech span thật (energy, ngưỡng 0.01, bucket 0.02s):
  A 1.34s (0.08–1.42), B 0.80s (0.06–0.86), C 1.64s (0.06–1.70),
  D 1.04s (0.06–1.10).
- Whisper base KHÔNG prompt trên từng cụm đều nghe đủ từ đúng thứ tự
  (chỉ nhầm near-homophone, cùng loại ep027):
  A "sẵng này nó chả đủ." (5 từ; "Sáng"→"sẵng", "trả"→"chả");
  B "gì luôn câu" (3 từ; "ghi"→"gì", "đúng"→"luôn");
  C "chả cho đứa tính toán" (5 từ; "Trả"→"chả");
  D "rồi chẳng tôi" (3 từ; "chặn"→"chẳng").
  Whisper CÓ prompt khôi phục đúng nguyên văn cả 4 cụm, kể cả "đúng"
  ở cụm B — "luôn" là lỗi của Whisper, không phải của clone.

## 3. Word-alignment (mỗi từ ≤1.15x, thà khớp lỏng còn hơn giọng méo)

- Tỉ lệ clone/native: A 1.34/1.08 = 1.24x, B 0.80/0.74 = 1.08x,
  C 1.64/1.06 = 1.55x, D 1.04/0.84 = 1.24x. Tất cả đặt ở atempo 1.15x
  (đồng đều trong cụm nên mỗi từ đều ≤1.15x), KHÔNG cắt ngắn từ nào.
- Đặt (sample-accurate bằng numpy, không adelay):
  A 0.10–1.32s, B 1.44–2.19s, C 2.54–4.02s, D 4.02–4.97s.
- Tràn khỏi cửa miệng: A +0.14s, B +0.01s, C +0.42s, D +0.19s.
  Cụm D bắt đầu muộn 0.08s (4.02s thay vì 3.94s) do cụm C tràn sang
  (cursor logic như ep027).
  Dub kết thúc 4.97s; video 8.00s còn 3.03s lặng đuôi.
  Mức tràn lớn nhất (C +0.42s) nhỏ hơn ep027 sh060 (+0.52s) đã được
  Richard chấp nhận.

## 4. WAV float32 (header IEEE tag 3)

- `edit/wordalign/sh050-aligned.wav`: byte offset 20 = 3 (đã verify);
  ffprobe báo `pcm_f32le` (không phải `pcm_s32le`).
- Read-back: max abs diff = 0.00000000, corr = 1.000000.

## 5. QC bản lồng (trên file dubbed mp4)

- Whisper base KHÔNG prompt: đủ 16/16 từ đúng thứ tự —
  "sẵn này nó chả đủ, dì luôn câu, chả cho đứa tính toán, rồi chặt tôi."
  (sẵn=Sáng, chả=trả, dì=ghi, luôn=đúng, chặt=chặn — artifact Whisper
  trên giọng clone, cùng loại đã gặp ở ep027; prompted trên từng cụm
  khôi phục đúng nguyên văn).
- Năng lượng ngoài cửa sổ lồng [0.10–4.97s]: bucket 0.1s max RMS =
  0.000012; sample-accurate: 93 mẫu >0.005, tất cả ở 4.970–4.972s
  (đuôi AAC của từ cuối "tôi", max 0.0161) — sàn nhiễu AAC, không phải
  tiếng gốc. Trước 0.10s và sau 5.02s đều ≈ 0.
- Corr dubbed-vs-native theo kênh: L 0.0086, R 0.0088 (≈ 0) —
  không còn tiếng Veo gốc trong bản lồng.
- Corr dubbed-vs-aligned mix: 0.999994 (≈ 1.0).
  (Lưu ý kỹ thuật: lần đo đầu ra 0.01 vì decode file mono aligned bằng
  `-ac 2` làm lệch mẫu; đo lại `-ac 1` cho 0.999994.)
- Peak: aligned 0.559, dubbed mp4 0.395 (AAC 192k, không clip).
- Miệng ở biên từ: mở ở 0.60s ("nó"/"trả"), 1.80s ("câu", môi chữ o),
  3.30s ("tính"/"toán", mở rộng), 4.50s ("chặn"/"tôi", môi chữ o) —
  miệng My chuyển động suốt cửa sổ lồng; miệng Báo khép mọi frame.

## 6. Lệch còn tồn tại (khai báo rõ)

1. Tràn cụm C +0.42s: "toán" (đặt tới 4.02s) nói trên miệng đã khép
   từ ~3.60s (khoảng lặng native 3.62–3.92s). Khớp lỏng, chấp nhận theo
   luật ≤1.15x; mức tràn nhỏ hơn sh060 ep027 (+0.52s) đã duyệt.
2. Cụm D bắt đầu muộn 0.08s (4.02s thay vì 3.94s) do cụm C tràn sang;
   "rồi" đặt muộn hơn miệng native ~0.08s; dub kết thúc muộn 0.19s
   so với miệng native (4.97s thay vì 4.78s) — video còn 3.03s lặng
   đuôi nên không chạm shot sau.
3. Cụm C native chỉ 1.06s cho 5 từ trong khi clone cần 1.64s —
   "Trả cho đứa tính toán" trôi đều muộn dần trong cụm, không thể khớp
   khít mà không vượt 1.15x.
4. Whisper (không prompt) vẫn nghe nhầm 6 từ theo mẫu near-homophone
   (sẵn/chả/dì/luôn/chả/chặt) — tai Richard là quyết định cuối,
   như mọi lần.
5. 93 mẫu đuôi AAC >0.005 ở 4.970–4.972s (max 0.0161) — ringing của
   encoder ở cuối từ "tôi", không phải lọt tiếng gốc (corr ≈ 0,
   bucket ngoài cửa sổ max 0.000012).

## 7. Ghi chú khác

- Native tắt HẲN (mute), không ducking — theo skill + luật hiện hành.
- Colab free 1 VM: lần tạo session đầu bị "Allocation refused" vì
  session lồng sh020 (ep029-dub-sh020) đang chiếm slot; chờ ~6 phút,
  slot trống thì tạo session ep029-dub-sh050 được ngay, không đụng
  session của worker kia. Session đã stop sau khi download xong,
  không còn session active.
- `colab exec -f` đọc file script ở LOCAL, không phải trên VM —
  docstring ep027 ghi `/content/...` sẽ lỗi FileNotFoundError; phải
  truyền đường dẫn local.
- Không đụng 5 shot còn lại, không dựng master, không sửa
  episode.yaml / work-log.md (parent tự ghi lại).
