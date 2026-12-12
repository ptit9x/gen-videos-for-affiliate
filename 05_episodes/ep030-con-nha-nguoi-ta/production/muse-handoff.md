# ep030 "Con Nhà Người Ta" — Giao việc gen Flow + dựng master (r08)

Ngày cập nhật: 12/12/2026. Richard 11:16 12/12 chốt: **trang phục giữ nguyên như tập trước (váy kem ep028/ep029), frame không cần gen, làm video luôn.** Thoại r08 trong `episode.yaml` + `script.md`; motion prompt `input/prompts/sh*-motion.txt` dùng nguyên văn (đã xóa câu cấm chữ — không thêm lại).

## Frame + project

- Frame chung 6 shot: frame v4 ep028 đã duyệt, local `input/frames/sh010-frame-v4-reused-from-ep028.png`, sha256 `119b2b4fd536caffb9ab8882f4cde0f4b54028ca5b7cc8fe7ec80834b15975f3`.
- Flow acc milo.lemur@gmail.com (PRO). Tạo project mới `CNTM · EP030 · Con Nhà Người Ta`, lấy frame qua picker "Chọn dự án" từ project gốc https://flow.google.com/project/44c7d05d-1a17-447c-bf52-81ee1e496cda, asset `6a103505-6e06-451b-b7bb-e6e0322e71be`. Verify asset ID trong URL — không tin vị trí strip khi có frame trùng tên.
- Ghi project URL vào `episode.yaml` (`flow_project`) + tracker ngay khi tạo xong.

## Gen 6 clip

- Frames-direct, Agent TẮT, Veo 3.1 Lite, 8s, 9:16, 1 output, 10cr/clip (~60cr tổng; verify credit trước/sau, số dư kỳ vọng ~670cr sau ep029).
- Gen sh010 trước làm trial, QC xong mới gen tiếp. Clip lỗi thoại/mặt/outro: gen lại tối đa 1 lần/shot với 1 thay đổi duy nhất. Bị chặn celebrity/policy: dừng báo, không vòng qua, credit thường được hoàn.
- Upscale 1080p + tải bản 2K về TRƯỚC khi dựng. Toast "đã tải" không phải bằng chứng: verify file trên disk bằng find + ffprobe; click thường không ra file thì dùng download-capture của trình duyệt trên đúng mục menu đó.

## QC từng clip (trên file disk, không tin preview)

aHash frame đầu vs frame v4; Whisper đủ từ; onset; mean volume; soi dấu AI cháy trong file tải về; khuếch đại đuôi clip tìm outro lạ "subscribe kênh Ghiền Mì Gõ" (cắt ở master); chữ giả. Giọng native giữ nếu nữ miền Bắc; lệch rõ thì flag cho Richard quyết lồng clone, không tự lồng (giọng nam/hỏng hẳn thì báo rõ).

## Master (treatment ep029 v4)

1080×1920/30fps; title "Con nhà người ta" chữ đen to đậm trên pill vàng #FFD400, lùi khỏi mép trên, không che mặt My, trích ảnh bìa có title; phụ đề Boxed chữ thường + số, lùi xuống hở mặt Báo; câu hỏi kết rút khỏi phụ đề, hiện hộp chữ trắng nền đen cuối ~3s (đóng băng frame cuối nếu cần); KHÔNG laugh track; SFX nhẹ sh050 chỉ khi có sẵn file phù hợp. Crop giữ My cân giữa + đủ khuỷu tay + bỏ dấu sao AI/watermark Veo, tránh crop quá chặt gây mờ (lỗi ep028 v7) — báo rõ crop đã dùng.

Caption (chỉ ghi hồ sơ, KHÔNG đăng/hẹn): "Gửi mẹ 3 triệu, mẹ kể con hàng xóm gửi 10 triệu. 🐶" Nhãn AI gắn cả 2 bên lúc đăng.

Xong: commit + push chỉ file ep030 (push bằng `GIT_SSH_COMMAND='ssh -F /home/hatch/.ssh/config'`), báo master + bìa + thời lượng + credit + QC từng shot + commit hash.
