# Work Log — ep038 — Kỷ Lục Thức Khuya

- **2026-12-21 (`r01`):** Tạo kịch bản đầu tiên từ ý A Richard chốt (sóng chủ đề sức khỏe người trẻ, không nhắc tin tức/sự kiện cụ thể).
- **2026-12-21 (`r02` — ĐÃ DUYỆT ghi đè):** Review và nâng cấp kịch bản theo yêu cầu Richard:
  - Sửa `sh040` bỏ chữ "ung thư" thành `"đi chữa bệnh"` để đúng rule an toàn nền tảng.
  - Đồng bộ `sh060` + comment ghim theo văn hóa thức khuya công sở (*"Thức khuya làm việc là chăm chỉ thật hay đang tự hủy lấy thành tích?"*), bỏ vế "lướt điện thoại" lạc mạch.
  - Rút `sh050` còn 14 từ chừa nhịp cho SFX thông báo nhóm; tối ưu mỗi shot đúng 1 hành động chính an toàn cho Veo 3.1 Lite; viết lại caption 1 dòng không spoil twist.
- **2026-12-21 (Chuẩn bị hồ sơ Muse):**
  - Tạo đầy đủ cấu trúc `input/references/`, `input/frames/`, `input/prompts/`, `generated/`, `edit/`, `delivery/`.
  - Copy `thao-my-face-front-v002.png` và `thao-my-body-front-v003-face-v002-review.png` vào `input/references/`.
  - Viết đủ 12 prompt ảnh/chuyển động (`sh010`–`sh060`), `wardrobe.md`, `episode.yaml`, `edit/manifest.yaml`, cập nhật `00_docs/production-tracker.csv`.
  - **Chờ Muse:** kiểm tra picker "Chọn dự án" trên Flow & `00_docs/flow-frame-locations.csv` để tái sử dụng frame cũ (hoặc dựng Nano Banana 0 credit nếu thiếu), sau đó **trình từng frame cho Richard duyệt trước khi gen video** (luật 26/11).

- **2026-12-21 16:04 — Chốt trang phục dùng lại của `ep037`:** Richard chốt trang phục `ep038` dùng áo dài Vân Linh xanh nhạt (`aodai-van-linh-xoa-v3.jpg`, tóc dài xõa, son đỏ) của `ep037`. Đã copy ref, cập nhật `wardrobe.md`, `script.md`, 6 image prompt và `episode.yaml`.
