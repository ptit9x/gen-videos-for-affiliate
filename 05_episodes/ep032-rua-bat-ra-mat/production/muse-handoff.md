# ep032 "Ra Mắt Rửa Bốn Mâm" — Giao việc gen Flow + dựng master (r05, Hybrid My + Khôi)

Ngày cập nhật: 14/12/2026. Richard duyệt kịch bản và yêu cầu đan xen 2 phân cảnh nhân vật **`Khôi`** (`02_characters/`) nói trực tiếp rồi cắt về Thảo My (váy SANJOLI đen `ep031`) nhếch mép cười dẫn chuyện để đổi bối cảnh sinh động.

## 1. Chuẩn bị Frame (7 shot = 5 shot My có sẵn + 2 shot `Khôi` dựng Nano Banana 0cr)

- **Tạo project Flow mới:** `CNTM · EP032 · Ra Mắt Rửa Bốn Mâm`.
- **5 shot Thảo My (`sh010, sh030, sh050, sh060, sh070`):** Tái dùng trực tiếp các version tư thế váy SANJOLI đen của asset `cee8050f` từ project `ep031` (`https://flow.google.com/project/a0d8ec71-af47-44ca-9d0e-0223947d2866`) qua picker "Chọn dự án" (local gốc: `input/frames/sh010-frame-v2-reused-from-ep031.png`, sha `8f25cd9473e3…`).
- **2 shot cắt cảnh `Khôi` (`sh020, sh040`):** Dùng ảnh chuẩn `input/references/khoi-front-casting-20261118-v001.png` (sha `621db2721f8c…`) dựng bằng **Nano Banana (0 credit)** 1 khung bối cảnh (ghế gỗ sofa phòng khách truyền thống nhà bố mẹ Khôi, trước mặt có đĩa táo gọt sẵn) theo `input/prompts/sh020-image.txt` và chỉnh biểu cảm nhẹ cho `sh040-image.txt`.
- **Cổng bắt buộc (luật 26/11):** Trình đủ frame của cả 7 shot cho Richard duyệt trước khi bấm gen clip.

## 2. Gen 7 clip & Dựng Master (~37–40s)

- Frames-direct, Agent TẮT, Veo 3.1 Lite, 8s, 9:16, 1 output, 10cr/clip (~70cr tổng). Paste nguyên văn `input/prompts/sh010-motion.txt`..`sh070-motion.txt`.
- Lưu ý diễn xuất `sh030`: đảm bảo đầu clip My có nhịp **nhếch mép cười khẩy** rõ nét ngay sau câu nói của `Khôi` ở `sh020`.
- Trim gọn khoảng nghỉ thừa cuối mỗi clip (~4,5–6s/clip) để bản dựng cuối rơi vào **~37–40 giây** nhịp dồn dập; crop sạch dấu sao AI/chữ Veo; title pill vàng `#FFD400` **"Ra mắt rửa 4 mâm"** 2s đầu + bìa; sh030/sh040 chèn thẻ hóa đơn dọn theo giờ 250.000đ bằng Remotion ở hậu kỳ (màn hình điện thoại tắt trơn khi quay).
- Hộp câu hỏi kết `sh070` trắng nền đen ~2,5s cuối; 1 SFX tại `sh060`.
- Caption hồ sơ (1 dòng, luật 12/12): `Về ra mắt bị đẩy 4 mâm bát, tôi thuê thợ đến rửa luôn. 🐶`
- Comment ghim gợi ý share: `Tag đứa sắp về ra mắt nhà người yêu vào xem trước.`
