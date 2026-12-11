# Kiểm tra và bàn giao

Tách từ `AGENTS.md` ngày 2026-12-10; bản gốc: [archive/AGENTS-full-2026-12-10.md](archive/AGENTS-full-2026-12-10.md).

Chạy từ thư mục gốc, thay đường dẫn ví dụ bằng file thực tế:

```sh
python3 /Users/richard/.codex/skills/sitcom-flow-assembly/scripts/clip_qa.py path/to/clip.mp4
python3 /Users/richard/.codex/skills/sitcom-flow-assembly/scripts/clip_qa.py path/to/MASTER.mp4
python3 /Users/richard/.codex/skills/sitcom-flow-assembly/scripts/qc_delivery.py path/to/MASTER.mp4 --srt path/to/subs.srt
```

- Cần Python 3, `ffmpeg`, `ffprobe`; kiểm tra công cụ trước. Không giả định dịch vụ TTS hoặc đường dẫn VM nhắc trong skill có sẵn.
- Hạn chế đã biết của `clip_qa.py`: chế độ QC phụ thuộc tên file `ab01.mp4`, có thể báo `fluid` khi không đo được sync, không trả mã lỗi khi có drift. Đọc số đo và xem/nghe trực tiếp; không coi nhãn/exit code là chứng nhận đạt.
- Chạy `clip_qa.py` tuần tự trong cùng thư mục (file tạm tên cố định). `sync_r < 0.3` là không kết luận được, không báo đạt.
- `qc_delivery.py` chỉ kiểm tra probe, giải mã, cấu trúc/thời gian SRT; không xác nhận thông số đích, thời lượng khóa, loudness. Đối chiếu metadata với manifest, đo loudness/true peak riêng theo skill.
- Xem contact sheet: ít nhất một frame giữa mỗi clip và quanh chuyển cảnh; tìm lệch mặt, tay/mặt lỗi, chữ giả, watermark, icon Veo, khung đen, hình đứng. QC tự động không thay việc xem/nghe.
- Khi giao: nêu đường dẫn master, SRT, manifest, lệnh dựng; thời lượng thực tế so với mục tiêu, canvas/fps, xử lý âm thanh, kết quả QC và phần chưa kiểm chứng. Không báo đã chạy kiểm tra nếu chưa chạy.
- Thay đổi chỉ ở tài liệu: kiểm tra nội dung, đường dẫn, định dạng; không cần render.
