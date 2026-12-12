# ep030 sh050 take001 — dub QC (clone ThaoMyVeo)

Ngày: 12/12/2026. Lệnh Richard 11:57: sh050 lồng clone ThaoMy, các shot còn lại (sh010, sh020, sh030, sh040, sh060) giữ giọng native. sh030 lúc dựng master cắt ~1s đầu (điện thoại xuất hiện sau) — ghi vào episode.yaml, file gốc không sửa.

- Thoại: "Tên tôi. Đủ từng tháng ba triệu, chưa rút đồng nào. 'Để dành cho mày lấy chồng.'" (17 từ)
- Voice: ThaoMyVeo, enroll từ `ref-clip2.wav` (nguyên, không train), VieNeu v3 Turbo, Colab T4 session `ep030-dub-sh050` (đã stop, không orphan). Script: `~/workspace/colab-t4-test/ep030_dub_thaomy_sh050.py`, wav tại `~/workspace/colab-t4-test/ep030-dub-sh050/`.
- File lồng: `generated/sh050/sh050-take001-dubbed.mp4` (sha256 `9ccdb7f9…`, 8.00s, 1080×1920, AAC mono 48kHz). Video copy nguyên từ take001, tiếng gốc tắt hẳn (mute, không ducking, không bed, không adelay — đặt mẫu bằng numpy).
- Cụm native (envelope năng lượng 48kHz stereo, bucket 0,02s): A "Tên tôi." 0,04–0,80; B "Đủ từng tháng ba triệu," 1,78–3,18; C "chưa rút đồng nào." 3,52–4,50; D "Để dành cho mày lấy chồng." 5,42–6,70.
- Take clone chọn theo span: a 0,68s, b2 1,58s, c2 1,10s, d2 1,82s. Cụm c bị loại vì Whisper base nghe "sử dụng đồng nào", c2 nghe đúng "chưa rút đồng nào" — rõ chữ hơn khớp cửa sổ.
- Atempo: A 1,00 / B 1,08 / C 1,10 / D 1,15 (cap). Đặt tại onset native, tràn đuôi B +0,12s, C +0,07s, D +0,35s vào lặng đuôi (tiền lệ ep029 sh050 tràn +0,42s đã duyệt). Dub kết thúc 7,05s, còn 0,95s lặng đuôi.
- QC: Whisper base đủ 17/17 từ đúng thứ tự (artifact quen thuộc: Tên→Trên, triệu→chiều, rút→dụng trong bản mix dù c2 nghe riêng đúng, chồng→trồng — tai Richard quyết cuối). Corr dubbed-vs-native L/R = −0,0030/−0,0029 (không lọt giọng gốc). Corr dubbed-vs-aligned = 0,999994. Năng lượng ngoài cửa sổ đặt cụm ≈ 0 (bucket 0,1s ngoài cụm đều 0,0000). WAV trung gian float32 IEEE tag 3, ffprobe pcm_f32le, read-back diff 0, corr 1,000000. Peak track 0,821, mean ≈ −20,4dB.
- Build: `edit/build_wordalign_sh050.py`, báo cáo `edit/wordalign-sh050-report.md`.
- Chờ Richard duyệt bản lồng bằng tai trước khi dựng master. Chưa dựng master, chưa đăng/hẹn.
