# ep016 — QC lồng tiếng clone ThaoMyVeo (sh020 take001)

Ngày: 2026-11-29. Phương pháp: wordalign (như ep008/ep009/ep010/ep011/ep012/ep013/ep014).
Clone: ThaoMyVeo, VieNeu v3 Turbo trên Colab T4, enroll từ ref-clip2.wav
(`/home/hatch/workspace/chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav`).
Script Colab: `~/workspace/colab-t4-test/ep016_dub_thaomy_sh020.py` (session ep016-dub),
wav: `~/workspace/colab-t4-test/ep016-dub/thaomy-ep016-sh020.wav` (4.48s, 48kHz mono).
Build: `edit/build_wordalign_sh020.py` (native windows đo bằng energy envelope
48kHz stereo 0.1s + Whisper word timestamps; TTS spans đo bằng Whisper trên wav clone).
Lý do lồng: Richard 10:21 29/11 duyệt take001 ("khá ổn") + lệnh lồng giọng clone ThaoMy.

## TTS và cách xử lý

- v1 duy nhất (text toàn tiếng Việt, không loanword): Whisper base unprompted nghe
  8/12 từ đúng thứ tự ("Năm, ngoái tôi đã chào cháy tìm mình cho một đôi dài") —
  4 từ lệch (trao→chào, trái→cháy, tim→tìm, giày→dài) là nhầm lẫn đồng âm gần
  hệ thống của Whisper (tr/ch, gi/d, thanh điệu), cùng loại native take cũng mắc
  (ngoái, giày); prompted Whisper khôi phục đúng câu 12 từ. Không cần biến thể
  phonetic (không có từ ngoại lai để viết lại).
- P1 TTS có pause 0.3s không tự nhiên trong "Năm ngoái" (energy gap 0.5–0.7s):
  đã cắt pause trước khi căn (nối "Năm" 0.00–0.48 + "ngoái" 0.76–1.20,
  crossfade 5ms) để không có khoảng lặng rơi giữa câu khi miệng đang cử động.
  P1 sau cắt 0.92s.

## Kết quả

| Shot | File lồng | Whisper base nghe bản lồng | Onset năng lượng | Kết luận |
|---|---|---|---|---|
| sh020 take001 | `generated/sh020-take001-dubbed.mp4` (sha 8f05cc4c…) | Unprompted: "Năm ngoái tôi đã chào cháy tìm mình cho một đôi dạy" — đủ 12 từ đúng thứ tự (4 từ lệch là artifact Whisper trên giọng clone, như ep014 xem→xin; prompted khôi phục đúng câu, tim p=0.58, giày p=0.26) | P1 1.40–2.10, gap 2.2–2.3, P2 2.40–5.20, khớp cửa sổ native; năng lượng ngoài cửa sổ = 0.000 | ĐẠT (chờ Richard nghe chốt) |

## Chi tiết kỹ thuật

- 2 cụm: P1 atempo 1.314x (ratio 0.76x, trong khoảng ep011 0.60x–1.70x),
  P2 atempo 1.107x (ratio 0.90x).
- Video copy nguyên từ bản 1080p take001 (1080×1920, 24fps, 7.85s), audio thay
  hoàn toàn bằng track clone mono 48kHz AAC 192k — tiếng gốc Veo tắt hẳn.
  Kiểm chứng rò rỉ theo từng kênh: corr(dubbed, native L) = +0.004/+0.006,
  corr(dubbed, native R) = +0.001/+0.007 (hai cửa sổ cụm) — bằng 0;
  corr(dubbed, aligned wav) = +1.000 — track lồng đúng là track clone đã căn.
  Năng lượng ngoài cửa sổ cụm = 0.000 tuyệt đối; không bed nền, không rò.
  Không dùng envelope ducking (-20dB/-8dB): cách đó để lọt giọng native
  (giọng bị loại) dưới bản lồng; skill dubbing + toàn bộ bản lồng đã duyệt
  ep008–ep014 đều tắt hẳn.
- Không dùng adelay: track căn đặt chính xác theo mẫu bằng numpy, không có
  delay ffmpeg nên không có đường rò lệch kênh.
- Take gốc sh020-take001-1080p.mp4 không bị ghi đè.
- Lưu ý xung đột luật mix (ghi để parent xử): brief task lần này chỉ thị
  ducking (giữ track gốc, envelope -20dB qua sidechaincompress), nhưng
  skill ai_sitcom_dubbing ("turn the original voice fully off"), luật âm thanh
  trong repo AGENTS.md ("tắt tiếng gốc") và quy trình ep014 mà brief cũng yêu
  cầu replicate y hệt đều là mute hoàn toàn. Build này theo skill + ep014
  (tiền lệ: worker ep014 gặp đúng xung đột này và cũng chọn mute; Richard đã
  duyệt bản lồng đó). Đề nghị parent cập nhật lại lesson ducking 17/11 trong
  ~/AGENTS.md nếu mute là luật hiện hành cho lồng thoại.
- sha256 bản lồng: 8f05cc4cde5537d45bfa2e9df7419f7b1c61d061b08192a2486fa36c93ae8996
