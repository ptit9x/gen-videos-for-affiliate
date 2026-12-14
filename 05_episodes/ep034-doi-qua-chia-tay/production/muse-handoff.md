# ep034 "Chia Tay Đòi Quà Bảng Tính" — Giao việc gen Flow + dựng master (r05, Hybrid My + Bằng)

Ngày cập nhật: 14/12/2026. Richard duyệt kịch bản và yêu cầu đan xen 2 phân cảnh nhân vật **`Bằng`** (`02_characters/`) nói trực tiếp rồi cắt về Thảo My (váy SANJOLI đen `ep031`) nhếch mép cười dẫn chuyện để đổi bối cảnh sinh động.

## 1. Chuẩn bị Frame (7 shot = 5 shot My có sẵn + 2 shot `Bằng` dựng Nano Banana 0cr)

- **Tạo project Flow mới:** `CNTM · EP034 · Chia Tay Đòi Quà Bảng Tính`.
- **5 shot Thảo My (`sh010, sh030, sh040, sh060, sh070`):** Tái dùng trực tiếp các version tư thế váy SANJOLI đen của asset `cee8050f` từ project `ep031` (`https://flow.google.com/project/a0d8ec71-af47-44ca-9d0e-0223947d2866`) qua picker "Chọn dự án" (local gốc: `input/frames/sh010-frame-v2-reused-from-ep031.png`, sha `8f25cd9473e3…`).
- **2 shot cắt cảnh `Bằng` (`sh020, sh050`):** Dùng ảnh chuẩn `input/references/bang-front-v001.jpg` (sha `4c120352aced…`) dựng bằng **Nano Banana (0 credit)** 1 khung bối cảnh (bàn làm việc trong phòng có chiếc laptop mở sẵn phía trước (quay lưng màn hình laptop, không lộ chữ)) theo `input/prompts/sh020-image.txt` và chỉnh biểu cảm nhẹ cho `sh050-image.txt`.
- **Cổng bắt buộc (luật 26/11):** Trình đủ frame của cả 7 shot cho Richard duyệt trước khi bấm gen clip.

## 2. Gen 7 clip & Dựng Master (~37–40s)

- Frames-direct, Agent TẮT, Veo 3.1 Lite, 8s, 9:16, 1 output, 10cr/clip (~70cr tổng). Paste nguyên văn `input/prompts/sh010-motion.txt`..`sh070-motion.txt`.
- Lưu ý diễn xuất `sh030`: đảm bảo đầu clip My có nhịp **nhếch mép cười khẩy** rõ nét ngay sau câu nói của `Bằng` ở `sh020`.
- Trim gọn khoảng nghỉ thừa cuối mỗi clip (~4,5–6s/clip) để bản dựng cuối rơi vào **~37–40 giây** nhịp dồn dập; crop sạch dấu sao AI/chữ Veo; title pill vàng `#FFD400` **"Chia tay đòi 3 triệu 8"** 2s đầu + bìa; sh010/sh040 chèn thẻ bảng tính tình phí (5.000đ gửi xe / tổng 3.800.000đ) bằng Remotion ở hậu kỳ.
- Hộp câu hỏi kết `sh070` trắng nền đen ~2,5s cuối; 1 SFX tại `sh060`.
- Caption hồ sơ (1 dòng, luật 12/12): `Vừa chia tay hôm qua, nó gửi bảng đòi cả 5 nghìn gửi xe. 🐶`
- Comment ghim gợi ý share: `Gửi cho đứa bạn đang mù quáng vì trai ki bo.`
