# Dub QC — ep025 "Hàng Mới" (07/12/2026, ~21:10–21:25)

Lồng 9/10 shot, sh010 GIỮ NATIVE. Tắt hẳn tiếng Veo, không ducking. 0 atempo
mọi shot (chỉ đặt theo đoạn, không kéo giãn từ nào). Colab T4 session `ep025-dub`
(VieNeu v3 Turbo, script `~/workspace/colab-t4-test/ep025_dub.py`, 27 take
9 câu × t0.6/t0.8/t1.0 → `~/workspace/colab-t4-test/ep025-dub/`).
Refs: BaoClone sha 5bc6df8d + ThaoMyVeo sha 3c3b8566 (y hệt ep020 v5–ep024).
Session đã stop + trả slot. Mix numpy 2 kênh giống hệt, WAV float32 header
tag 3 (viết tay bằng struct), read-back diff 0.00000 mọi shot.

Onset native đo bằng energy envelope 48kHz stereo, bucket 20ms (KHÔNG dùng
Whisper timestamp làm mốc đặt dub). File đo: `edit/dub-qc/native-fine-env.txt`
+ `native-energy.txt`. Các burst nhỏ trước/sau câu chính đã kiểm tra bằng
Whisper 16k: sh030 5.6–6.1s = không thoại; sh070 0.2–1.1s = không thoại;
sh080 0–2s + 6–7.5s = tiếng thở/sủa chó ("Ngo! Ngo!" theo ASR), không phải câu
thoại; sh100 0–1s = không thoại.

## Take đã chọn (theo cửa miệng native, không kéo quá 1.15x)

| shot | take | F0 | span thoại | cửa miệng native |
|---|---|---|---|---|
| sh020 | bao-sh020-t0.8 | 204Hz | 0.06–1.56s | A 0.08–0.60, B 0.86–1.26 |
| sh030 | thaomy-sh030-t1.0 | 250Hz | 0.06–1.58s | 0.94–2.26 |
| sh040 | bao-sh040-t0.6 | 172Hz | 0.04–0.74s | 1.32–1.98 |
| sh050 | thaomy-sh050-t1.0 | 251Hz | 0.06–2.86s | A 0.58–1.66, B 2.12–3.26 |
| sh060 | bao-sh060-t0.6 | 179Hz | 0.04–2.54s | A 1.02–1.98, B 2.36–3.72 |
| sh070 | thaomy-sh070-t1.0 | 226Hz | 0.12–2.58s | A 1.64–2.02, B 2.38–3.60 |
| sh080 | bao-sh080-t0.6 | 171Hz | 0.06–1.00s | native 4.50–5.40 — ĐẶT SỚM 1.00 |
| sh090 | thaomy-sh090-t0.8 | 246Hz | 0.08–1.78s | 0.22–1.40 |
| sh100 | bao-sh100-t0.6 | 178Hz | 0.06–2.48s | native 3.28–4.28 + 4.78–5.68 — ĐẶT SỚM 1.00 |

## Từng shot — onset đã dùng, atempo, corr verify, điểm cắt đề xuất

- **sh020** (bao-sh020-t0.8): A "Chị nằm đi" onset 0.08, B "êm lắm" onset 0.86.
  atempo 0. Dub 0.07–1.34s. corr(final,mix)=1.0000, L/R 1.0/1.0, silence 0.0,
  ch_diff_max 0.0012 (chỉ nhiễu lượng tử AAC — 0 ở vùng câm; corr(final,native)
  0.3107 = baseline mix-native 0.3106, không lọt tiếng gốc). Whisper đủ 5/5 từ,
  1 lần nói. **Lặp câu:** dub chỉ đọc 1 lần; khẩu hình lặp thừa của Veo ở
  1.54–1.90s CÂM trong bản lồng. **Master cắt: in 0.00, out 1.40** (cắt trước
  miệng lặp 1.54s).
- **sh030** (thaomy-sh030-t1.0): onset 0.94, 1 đoạn. atempo 0. Dub 0.94–2.50s
  (đuôi trễ ~0.24s so với miệng đóng 2.26s — loose, chấp nhận). corr 1.0000,
  L/R 1.0/1.0, silence 0.0, ch_diff 0. Whisper đủ 6/6 từ, 1 lần nói.
  **Master cắt: in 0.70, out 2.55.**
- **sh040** (bao-sh040-t0.6): onset 1.32, 1 đoạn. atempo 0. Dub 1.34–2.03s
  (đuôi trễ 0.05s). corr 1.0000, L/R 1.0/1.0, silence 0.0, ch_diff 0.
  Whisper đủ 4/4 từ, 1 lần nói. **Master cắt: in 1.00, out 2.10.**
- **sh050** (thaomy-sh050-t1.0): A "Cái hộp thì miễn phí," onset 0.58,
  B "cái đệm trăm nghìn đấy!" onset 2.12. atempo 0. Dub 0.58–3.31s (A trễ
  đuôi ~0.20s, B trễ 0.05s). corr 1.0000, L/R 1.0/1.0, silence 0.0,
  ch_diff 0.0003. Whisper đủ 10/10 từ, 1 lần nói (ASR nghe "hộp"→"thuộc",
  "đệm"→"định", "trăm nghìn"→"chăm nhìn" — lỗi nghe của Whisper, đủ từ).
  **Master cắt: in 0.30, out 3.40.**
- **sh060** (bao-sh060-t0.6): A "Chị bị lừa rồi," onset 1.02, B "cái ngon nhất
  lại miễn phí." onset 2.36. atempo 0. Dub 1.03–3.59s (đuôi sớm ~0.13s so
  với miệng 3.72s). corr 1.0000, L/R 1.0/1.0, silence 0.0, ch_diff 0.0011
  (nhiễu AAC, 0 ở vùng câm). Whisper đủ 10/10 từ, 1 lần nói.
  **Master cắt: in 0.70, out 3.65.**
- **sh070** (thaomy-sh070-t1.0): A "Rồi," onset 1.64, B "chị trả đệm lấy lại
  tiền." onset 2.38. atempo 0. Dub 1.57–4.10s — đuôi B trễ ~0.48s so với
  miệng đóng 3.60s (clone đọc chậm hơn miệng; LOOSE LỚN NHẤT cùng sh090,
  chấp nhận thay vì kéo). corr 1.0000, L/R 1.0/1.0, silence 0.0, ch_diff 0.
  Whisper đủ 7/7 từ, 1 lần nói. **Master cắt: in 1.30, out 4.15.**
- **sh080** (bao-sh080-t0.6): onset 1.00 (ĐẶT SỚM theo plan đã chốt — native
  nói muộn 4.50–5.40s, chó nhìn chằm chằm nửa clip). atempo 0. Dub 1.00–1.94s.
  Miệng KHÔNG khớp (chó không mở miệng lúc 1.0s) — theo đúng plan đã chốt.
  corr 1.0000, L/R 1.0/1.0, silence 0.0, ch_diff 0. corr(final,native)
  -0.0063 = baseline -0.0064, không lọt tiếng gốc. Whisper đủ 5/5 từ, 1 lần nói.
  **Master cắt: in 0.70, out 2.00.**
- **sh090** (thaomy-sh090-t0.8): onset 0.22, 1 đoạn. atempo 0. Dub 0.21–1.94s
  — đuôi trễ ~0.52s so với miệng đóng 1.40s (clone đọc chậm hơn miệng nhiều;
  LOOSE LỚN NHẤT cùng sh070, chấp nhận thay vì kéo). corr 1.0000, L/R 1.0/1.0,
  silence 0.0, ch_diff 0. Whisper đủ 7/7 từ, 1 lần nói.
  **Master cắt: in 0.00, out 2.00.**
- **sh100** (bao-sh100-t0.6): onset 1.00 (ĐẶT SỚM theo plan đã chốt — native
  nói muộn 3.28–5.68s). atempo 0. Dub 1.00–3.41s. Miệng KHÔNG khớp lúc 1.0s
  (chó cúi đầu, chưa nói) — theo đúng plan đã chốt. corr 1.0000, L/R 1.0/1.0,
  silence 0.0, ch_diff 0.0020 (nhiễu AAC, 0 ở vùng câm; RMS 0.000014).
  Whisper đủ 10/10 từ, 1 lần nói. **Master cắt: in 0.70, out 3.50.**

## sh010 (native, không lồng)

Thoại native 2.50–5.26s (Whisper 10/10). **Master cắt đề xuất: in 2.00,
out 5.60** (giữ 0.5s đầu cười + chỉ đệm trước thoại; nếu muốn giữ beat
cười-chỉ làm hook thì in 0.00, out 5.60).

## File giao

- `edit/dubbed/sh0{20,30,40,50,60,70,80,90,100}-dubbed.mp4` — video copy
  720×1280, audio clone AAC 192k 48kHz stereo, 7.92s mỗi clip.
- Mix WAV float32 tag 3: `edit/dub-qc/mixes/sh0XX-mix.wav`.
- Build script: `edit/build_ep025_dub.py` (chạy từng shot: `python3
  edit/build_ep025_dub.py sh020`); log: `edit/dub-qc/build-log.json`.
- Đo take: `edit/dub-qc/takes-measure-{1,2,3}.txt`, `takes-env.txt`;
  onset native: `edit/dub-qc/native-fine-env.txt`, `native-energy.txt`.

## Lưu ý cho master

- Tổng độ dài các cửa cắt đề xuất ≈ 23s (chưa tính sh010 3.6s đã gồm) —
  master sẽ ngắn hơn mục tiêu 45s nếu cắt sát hết; giữ thêm head/tail mỗi
  shot 0.3–0.5s nếu cần nhịp.
- sh020: BẮT BUỘC out ≤1.40s nếu không muốn lộ miệng lặp "êm lắm" lần 2 câm.
- sh070 + sh090: giọng chạy quá miệng đóng 0.5s — tai Richard quyết khi duyệt
  bản lồng; nếu chê thì phương án là gen lại clone (take khác) chứ không kéo
  atempo quá 1.15x.
- sh080 + sh100: giọng nói sớm trong khi miệng chưa mở — đã chốt theo plan;
  nếu Richard thấy vô lý thì dời dub về gần onset native (4.50s / 3.28s).
- Chưa dựng master, chưa commit/push, chưa trình Richard — chờ duyệt bản lồng.
