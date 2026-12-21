# ep009 — QC lồng tiếng clone ThaoMyVeo (sh010 / sh020 / sh030)

Ngày: 2026-11-22. Phương pháp: wordalign (như ep008, Richard duyệt 21/11).
Clone: ThaoMyVeo, VieNeu v3 Turbo trên Colab T4, enroll từ ref-clip2.wav
(`/home/hatch/workspace/chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav`).
Script Colab: `~/workspace/colab-t4-test/ep009_dub_thaomy.py`,
wav gốc: `~/workspace/colab-t4-test/ep009-dub/thaomy-ep009-sh0{10,20,30}.wav`.
Build: `/tmp/ep009_build_wordalign.py` (native windows đo bằng energy envelope
48kHz stereo 0.1s + Whisper word timestamps; TTS spans đo bằng Whisper trên wav clone).

## Kết quả

| Shot | File lồng | Whisper base nghe bản lồng | Onset năng lượng | Kết luận |
|---|---|---|---|---|
| sh010 | `generated/sh010-take001-dubbed.mp4` | "12 giờ, tôi hứa chỉ nuôi một nón" — "nuôi"≈mua, "nón"≈món (nhầm đồng âm của Whisper; wav clone gốc nghe đúng "mua"/"món") | 1.1s và 3.4s, khớp cửa sổ miệng native 1.08–2.12 / 3.42–4.85 | ĐẠT |
| sh020 | `generated/sh020-take001-dubbed.mp4` | "Mà 10 phút sau / giỏ hàng có 7 món" — "Mà 10"≈"Ba mươi" (Whisper viết số; wav clone gốc nghe đúng "Ba mươi") | 0.1s và 2.5s, khớp cửa sổ native 0.08–0.98 / 2.48–3.65 | ĐẠT |
| sh030 | `generated/sh030-take001-dubbed.mp4` | "tụi xóa hết / dồi thêm lại / dồi xóa" — "tụi"≈tôi, "dồi"≈rồi (nhầm đồng âm quen thuộc của Whisper) | 0.5s, 2.6s, 4.6s, khớp cửa sổ native 0.48–1.15 / 2.58–3.42 / 4.58–5.25 | ĐẠT |

## Chi tiết kỹ thuật

- Mỗi từ clone được stretch/shrink đúng bằng cửa sổ từ native (hệ số 0.60x–1.70x,
  không từ nào vượt 1.8x). Video copy nguyên từ bản 2K (1080x1920, 7.85s),
  audio thay hoàn toàn bằng track clone mono 48kHz AAC 192k — tiếng gốc Veo
  tắt hẳn (bằng chứng: track lồng là mono 1 kênh trong khi native là stereo,
  và năng lượng ngoài cửa sổ từ = 0.0000 tuyệt đối, không bed nền, không rò).
- sh040 GIỮ NGUYÊN tiếng gốc Bắc, không đụng vào. Các take gốc không bị ghi đè.
- Lip-sync: đặt theo phương pháp wordalign đã duyệt ở ep008; tai Richard là
  người chốt cuối (đặc biệt kiểm tra "chỉ" ở sh010 — từ native chỉ 0.10s,
  stretch 1.60x — và "xóa" cuối sh030, stretch 1.70x, là 2 từ bị kéo nhiều nhất).
