# Work Log — ep039 — Trà Sữa 350k, Nước Lọc 2k

- **2026-12-21 (`r01`):** Tạo kịch bản đầu tiên từ ý B Richard chốt (sóng chủ đề sức khỏe người trẻ, không tuyên bố y khoa).
- **2026-12-21 (`r02` — ĐÃ DUYỆT ghi đè):** Review và nâng cấp kịch bản theo yêu cầu Richard:
  - Sửa `sh010` thành `"Tuần ba trăm rưỡi tiền trà sữa, chai nước lọc hai nghìn tôi còn chê đắt."` (16 từ), bỏ hành động hút ống hút dễ làm méo miệng Veo.
  - Sửa `sh020` (`toppings` → `topping`, bỏ động tác chọc ống hút), `sh030` (không dí trang chữ sổ tay vào camera), `sh040` (rõ ý gói khám công ty, bỏ `"cười xà lơn"`), `sh050` (bỏ lặp chữ `"xong"`).
  - Sửa caption 1 dòng không spoil twist; ưu tiên dùng lại frame cũ thay vì chờ location mới.
- **2026-12-21 (Chuẩn bị hồ sơ Muse):**
  - Tạo đầy đủ cấu trúc `input/references/`, `input/frames/`, `input/prompts/`, `generated/`, `edit/`, `delivery/`.
  - Copy `thao-my-face-front-v002.png` và `thao-my-body-front-v003-face-v002-review.png` vào `input/references/`.
  - Viết đủ 12 prompt ảnh/chuyển động (`sh010`–`sh060`), `wardrobe.md`, `episode.yaml`, `edit/manifest.yaml`, cập nhật `00_docs/production-tracker.csv`.
  - **Chờ Muse:** kiểm tra picker "Chọn dự án" trên Flow & `00_docs/flow-frame-locations.csv` để tái sử dụng frame cũ (hoặc dựng Nano Banana 0 credit nếu thiếu), sau đó **trình từng frame cho Richard duyệt trước khi gen video** (luật 26/11).

- **2026-12-21 16:04 — Chốt trang phục dùng lại của `ep037`:** Richard chốt trang phục `ep039` dùng áo dài Vân Linh xanh nhạt (`aodai-van-linh-xoa-v3.jpg`, tóc dài xõa, son đỏ) của `ep037`. Đã copy ref, cập nhật `wardrobe.md`, `script.md`, 6 image prompt và `episode.yaml`.
