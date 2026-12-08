# ep016 — QC lồng tiếng clone ThaoMyVeo (sh030 take001)

Ngày: 2026-11-29. Phương pháp: wordalign (như ep008/ep009/ep010/ep011/ep012/ep013/ep014/sh020).
Clone: ThaoMyVeo, VieNeu v3 Turbo trên Colab T4, enroll từ ref-clip2.wav
(`/home/hatch/workspace/chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav`).
Script Colab: `~/workspace/colab-t4-test/ep016_dub_thaomy_sh030.py` (session ep016-dub-sh030, đã stop sau khi xong),
wav: `~/workspace/colab-t4-test/ep016-dub-sh030/thaomy-ep016-sh030.wav` (3.52s, 48kHz mono).
Build: `edit/build_wordalign_sh030.py` (native windows đo bằng energy envelope
48kHz stereo 0.1s + Whisper word timestamps; TTS spans đo bằng Whisper trên wav clone).
Lý do lồng: Richard 11:43 29/11 lệnh lồng giọng clone ThaoMy ("lồng đi") — take001 chưa duyệt bằng lời
nhưng lệnh lồng là go-ahead; ghi take là accepted_editorial với note nói rõ (cùng pattern sh020).

## TTS và cách xử lý

- v1 duy nhất được dùng (text gốc): Whisper base unprompted trên wav clone nghe
  đủ 9 từ đúng thứ tự ("Sao 70 phần chăm, rồi nó hết size") — 2 từ lệch
  (Sale→Sao, trăm→chăm) là nhầm lẫn đồng âm gần hệ thống của Whisper (cùng loại
  native take cũng mắc: Sale→Xe, rồi→rùa, size→xài); prompted Whisper khôi phục
  8/9 đúng (Sale vẫn nghe "Sao", p=0.56 — nguyên âm của clone trên loanword
  này mở). "size" nghe đúng ngay cả unprompted.
- v2 phonetic ("Xeo bảy mươi phần trăm, rồi nó hết size") đã thử và LOẠI:
  unprompted nghe TỆ HƠN ("xe 70% rồi nó hết xây" — mất chi tiết "bảy mươi
  phần trăm", "size"→"xây"); prompted khôi phục đủ 9 từ nhưng ép cả 2 loanword
  ở p=0.00 (ảo giác từ prompt, không phải bằng chứng âm thanh). Giữ v1.
- Không có pause không tự nhiên trong v1 (khác sh020: pause 0.3s trong "Năm ngoái"):
  energy chỉ có gap tự nhiên giữa 2 cụm 1.5–1.8s, và P1/P2 cắt riêng nên không
  cần trim gap.

## Kết quả

| Shot | File lồng | Whisper base nghe bản lồng | Onset năng lượng | Kết luận |
|---|---|---|---|---|
| sh030 take001 | `generated/sh030-take001-dubbed.mp4` (sha c5dcb0fc…) | Unprompted: "Sau 70 phần chăm, rồi nó hết sai" — đủ 9 từ đúng thứ tự (4 từ lệch là artifact Whisper trên giọng clone: Sale→Sau, bảy mươi→70, trăm→chăm, size→sai; prompted khôi phục 8/9, chỉ "Sale"→"Sao") | P1 0.90–2.20, gap 2.3–2.6, P2 2.70–3.70, khớp cửa sổ native; năng lượng ngoài cửa sổ = 0.00000 tuyệt đối | ĐẠT (chờ Richard nghe chốt) |

## Chi tiết kỹ thuật

- 2 cụm: P1 atempo 1.154x (ratio 0.87x, trong khoảng ep011 0.60x–1.70x),
  P2 atempo 1.200x (ratio 0.83x).
- Video copy nguyên từ bản 1080p take001 (1080×1920, 24fps, 7.85s), audio thay
  hoàn toàn bằng track clone mono 48kHz AAC 192k — tiếng gốc Veo tắt hẳn.
  Kiểm chứng rò rỉ theo từng kênh: corr(dubbed, native L) = +0.017 (P1) /
  −0.037 (P2), corr(dubbed, native R) = +0.017 (P1) / −0.037 (P2) — xấp xỉ 0;
  corr(dubbed, aligned wav) = +1.000 cả 2 cụm — track lồng đúng là track clone
  đã căn. (Build chỉ map track clone làm audio — không có audio native nào
  trong file mux; corr dư nhỏ là tương quan envelope chung của 2 track thoại
  cùng cửa sổ, không phải rò rỉ.)
  Năng lượng ngoài cửa sổ cụm = 0.00000 tuyệt đối; không bed nền, không rò.
  Không dùng envelope ducking (-20dB/-8dB): cách đó để lọt giọng native
  (giọng bị loại) dưới bản lồng; skill dubbing + toàn bộ bản lồng đã duyệt
  ep008–ep014/sh020 đều tắt hẳn.
- Không dùng adelay: track căn đặt chính xác theo mẫu bằng numpy, không có
  delay ffmpeg nên không có đường rò lệch kênh. Peak track căn 0.645, không clip.
- Take gốc sh030-take001-1080p.mp4 không bị ghi đè.
- sha256 bản lồng: c5dcb0fcd624a4f3847477dd77075db6f94d6905c972381f019f3f785f675678
