# Hậu kỳ, âm thanh và Remotion

Đọc trước khi dựng, xử lý âm thanh hoặc giao video. Tách từ `AGENTS.md` ngày 2026-12-10; bản gốc: [archive/AGENTS-full-2026-12-10.md](archive/AGENTS-full-2026-12-10.md). Quy trình chi tiết: skill `$sitcom-flow-assembly` (`/Users/richard/.codex/skills/sitcom-flow-assembly/SKILL.md`).

## Mạch xử lý

Chọn take → chuẩn hóa/crop nếu có icon Veo → ghép clip → lồng giọng clone ThaoMy cho shot không phải giọng miền Bắc → composition Remotion burn-in phụ đề (BasicCaptions boxed) → SFX cuối twist hài → preview → render khi có yêu cầu → QC ([qc-delivery.md](qc-delivery.md)) → `delivery/`.

## Tổ chức đầu ra

- Giữ nguyên ảnh/clip nguồn. Không di chuyển, đổi tên, ghi đè hàng loạt tài nguyên nếu không cần.
- `05_episodes/<episode>/edit/manifest.yaml`: thứ tự cảnh, file nguồn ↔ thoại ↔ prompt, ảnh/giọng tham chiếu, xử lý âm thanh, thời lượng khóa, thông số xuất, lệnh dựng. Lấy clip từ `generated/`, render tạm vào `edit/`, giao bản đạt QC vào `delivery/`.
- Mặc định xuất 1080×1920, 30 fps, H.264, `yuv420p`, AAC 48 kHz. `ffprobe` và chuẩn hóa trước khi ghép; xử lý tỷ lệ có chủ đích, tránh méo.
- Ưu tiên hard cut. Tính lại tổng thời lượng khi có chuyển cảnh chồng lấn (xem concat/xfade trong skill).
- Render ra file tạm, kiểm tra xong mới thay file giao. Không ghi đè master tốt duy nhất trước khi bản thay thế đạt QC.

## Crop icon Veo — chốt 2026-11-16

- Kiểm tra icon Veo góc phải trên ở mọi shot. Có thì crop vừa đủ; không có thì không crop. Chọn vùng theo vị trí thực tế, không dùng tọa độ cố định.
- Giữ 9:16, scale đều về 1080×1920, không kéo méo/viền đen; ưu tiên giữ mặt, tay, đạo cụ, điểm gây cười. Crop làm mất nội dung quan trọng → báo và trình phương án.
- Crop trên timeline/render tạm, **trước** lớp phụ đề/đồ họa (có thể crop trong composition Remotion). Ghi vùng crop, kích thước trước/sau, lệnh thật vào manifest. QC lại từng shot sau crop. Giữ công bố nội dung AI khi đăng.

## Âm thanh — cập nhật 2026-11-18

- Giọng native Veo không nhất quán giữa các lượt gen (ep001: 2 shot ra 2 giọng Bắc/Nam); prompt không khóa được.
- Giọng chính thức = **clone ThaoMy** (Colab), `02_characters/thao-my/character.yaml` trạng thái `locked_by_user_2026_11_18`.
- Từng shot: giọng Veo là nữ miền Bắc → **giữ tiếng gốc**; không phải → **tắt tiếng gốc, lồng clone ThaoMy**. Ghi shot nào giữ gốc/lồng clone vào manifest. Kiểm tra khớp môi, nhịp, khoảng nghỉ trên bản lồng.
- **SFX cuối:** đúng 1 sound effect từ https://freesound.org/ tại twist hài cuối; ghi URL, license, tên file vào manifest. Không thêm nhạc nền hay SFX chỗ khác.

## Phụ đề và Remotion — cập nhật 2026-11-18

- Áp dụng skill [remotion-best-practices](/Users/richard/.codex/skills/remotion-best-practices/SKILL.md) (repo https://github.com/remotion-dev/skills); đọc REFERENCE.md liên quan trước khi làm. Vẫn dùng sitcom-flow-assembly cho âm thanh và QC.
- Burn-in bằng element **BasicCaptions** boxed (https://www.remotion.dev/elements/captions/basic-captions; [remotion-captions](/Users/richard/.codex/skills/remotion-best-practices/remotion-captions/REFERENCE.md), source `basic-captions.element.tsx`). Thoại lấy từ kịch bản, đối chiếu lời thực tế, canh theo bản dựng cuối.
- Giao thêm `.srt` UTF-8 riêng: tối đa hai dòng/cue, không chồng thời gian, không vượt độ dài video.
- Không thêm title, CTA, nhạc chỉ vì dùng Remotion. Lưu code/cấu hình theo tập dưới `edit/remotion/`; ghi phiên bản công cụ, thông số composition, lệnh thực tế vào manifest.
- Cài skill ≠ đã cài runtime Remotion hay đã render. Kiểm tra môi trường khi bắt đầu; không báo preview/render/QC đạt nếu chưa làm.
