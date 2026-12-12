# ep030 "Con Nhà Người Ta" — build report master v1

Ngày dựng: 12/12/2026. Richard duyệt bản lồng sh050 12:19 ("ok đấy"),
nhạc Gymnopédie chốt trước đó. Chưa đăng/hẹn, chờ duyệt master.

## Deliverables
- delivery/ep030-master-v1.mp4 — 1080x1920, 30fps, 1119 frames, 37.300s,
  28.69 MB, sha256 82779451fe41748a4cad11c9f4e914dd85ebf7328d0d8e3ec5b294a7aceff5db
- delivery/ep030-cover.png — t=0.7s, title pill vàng + mặt My,
  sha256 5f15ae196573a2eead811fd497deb707ab418c1a431805e8252c0242a0a1700b
- delivery/ep030-master-v1.srt — 5 cue (sh060 rút),
  sha256 e3aeddc7e97a5c35030c16f9d0e4a0bfa30b4bfdbc991953ea2bf7681bd2bb93
- edit/master-v1-nocap.mp4, edit/build_ep030_master_v1.py, edit/remotion/

## Cách dựng (treatment ep029 v4)
- Crop 897:1596:84:0 cả 6 shot (= ep029 598:1064:56:0 quy đổi nguồn 1080).
  Dấu sao AI đo trên disk cả 6 clip: tâm ~y1680, đỉnh ~1620; chữ Veo y~1860.
  Crop đáy 1596 loại cả hai, My cân giữa, đủ khuỷu tay.
- Trim (onset năng lượng + Whisper base): sh010 0.40-7.10, sh020 0.30-5.30,
  sh030 1.00-7.20 (Richard cắt ~1s đầu), sh040 0.40-4.80,
  sh050 dubbed 0.00-7.50, sh060 0.80-5.80 + đóng băng frame cuối 2.50s.
  Offset: 0 / 6.7 / 11.7 / 17.9 / 22.3 / 29.8, tổng 37.30s.
- Thoại chuẩn hoá RMS từng shot về -18dB trước loudnorm I=-15.5 TP=-1.
- Nhạc edit/music/gymnopedie-no1-kevin-macleod.mp3 (CC BY, credit comment):
  vào 17.90s (đầu sh040) fade in 2s, RMS -22dB dưới thoại, dâng x1.8
  từ 29.35s (sau "Để dành cho mày lấy chồng"), fade out 2.5s cuối.
  Nửa đầu không nhạc, không laugh track.
- Phụ đề Boxed chữ thường + digit, bottomInset 144 hở mặt Báo, 80 từ cues 1-5.
  Hộp câu hỏi 34.30-37.30s (3 dòng) trên frame đóng băng.
- Title "Con nhà người ta" đen 132px Noto Sans Display ExtraCondensed Black
  (bản thường 132px rộng 1182px tràn khung) trên pill #FFD400 x41-1039
  y172-370, hiện t<2s, không che mặt/tóc.

## QC
- ffprobe: video 37.300s/1119 frames, audio 37.300s, lệch 0.
- Loudness I=-15.59 LUFS, TP=-1.00 dBTP, max_volume -1.0dB.
- Độ sáng YAVG 143.4-156.1/giây, không khung đen.
- Whisper base transcript đủ 6 câu đúng thứ tự, không outro lạ ở đuôi.
- Nhạc: hộp câu hỏi (chỉ nhạc) RMS -40.7dB vs thoại RMS ~-15.5dB.
- Contact sheet 1fps: title 2s đầu, phụ đề dưới cằm Báo, hộp câu hỏi cuối.
- Điểm để ý: hộp câu hỏi che một phần mặt Báo (vị trí/kiểu như ep029);
  sh050 clone đã duyệt riêng; caption đáy cách đáy khung 141px như ep029.
