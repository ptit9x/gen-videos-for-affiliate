# ep030 "Con Nhà Người Ta" — build report master v2

Ngày dựng: 12/12/2026. Richard xem v1 nhận xét 13:20 "nhạc hơi nhỏ".
V2 chỉ sửa mức nhạc, còn lại giữ nguyên v1 tuyệt đối. Chưa đăng/hẹn.

## Deliverable
- delivery/ep030-master-v2.mp4 — 1080x1920, 30fps, 37.300s, 28.69 MB,
  sha256 9c0d1212e13590b8e847bac448f9f4239cdecda3f23003f12da52c345378ecdd
- Bìa/SRT giữ nguyên v1 (delivery/ep030-cover.png, ep030-master-v1.srt).

## Cách dựng
- Script edit/build_ep030_master_v2_audio.py: dựng lại music stem đúng
  công thức v1, cộng (10^(6/20)-1) x stem vào edit/build-v1/mix.wav
  (thoại identical trước loudnorm), loudnorm I=-15.5 TP=-1.3 LRA=11
  (TP hạ từ -1.0 vì bản TP=-1.0 đo lại -0.97), remux video stream copy
  từ delivery/ep030-master-v1.mp4.
- Nhạc Gymnopédie No. 1: gain 0.1232 -> 0.2458 (+6.0dB), -22dB -> -16dB
  dưới thoại; vào 17.90s fade in 2s, dâng x1.8 từ 29.35s, fade out 2.5s
  cuối — tỉ lệ dâng và fade giữ nguyên v1.

## QC
- Video streamhash sha256 7b74bd4c96217e45654ab7d2b964cce86d85a86f7ce1f1613e29bc175e7b95ca
  — identical v1/v2 (hình/phụ đề/title/trim không đổi).
- RMS đoạn chỉ nhạc 35.0-36.5s: v1 -42.8dB -> v2 -36.8dB (đúng +6.0dB).
- Thoại không nhạc sh010 1.0-6.0s RMS -19.1dB cả hai bản; thoại+nhạc
  sh050 23.0-28.0s: v1 -20.4 -> v2 -20.3dB, nhạc không át thoại.
- Loudness v2 I=-15.66 LUFS, TP=-1.31 dBTP (v1 -15.59/-1.00).
- A/V đều 37.300s.
