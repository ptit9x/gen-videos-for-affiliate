# ep036 "Thưởng Tết Hai Trăm Nghìn" — Giao việc gen Flow + dựng master (r03, Hybrid My + Phúc)

Ngày cập nhật: 14/12/2026. Richard duyệt kịch bản và yêu cầu đan xen 2 phân cảnh nhân vật **`Phúc`** (`02_characters/`) nói trực tiếp rồi cắt về Thảo My (váy SANJOLI đen `ep031`) nhếch mép cười dẫn chuyện để đổi bối cảnh sinh động.

## 1. Chuẩn bị Frame (7 shot = 5 shot My có sẵn + 2 shot `Phúc` dựng Nano Banana 0cr)

- **Tạo project Flow mới:** `CNTM · EP036 · Thưởng Tết Hai Trăm Nghìn`.
- **5 shot Thảo My (`sh010, sh030, sh040, sh060, sh070`):** Tái dùng trực tiếp các version tư thế váy SANJOLI đen của asset `cee8050f` từ project `ep031` (`https://flow.google.com/project/a0d8ec71-af47-44ca-9d0e-0223947d2866`) qua picker "Chọn dự án" (local gốc: `input/frames/sh010-frame-v2-reused-from-ep031.png`, sha `8f25cd9473e3…`).
- **2 shot cắt cảnh `Phúc` (`sh020, sh050`):** Dùng ảnh chuẩn `input/references/phuc-front-casting-20261118-v001.png` (sha `e983f28a0162…`) dựng bằng **Nano Banana (0 credit)** 1 khung bối cảnh (bàn họp văn phòng hiện đại ánh sáng trung tính, ghế da giám đốc) theo `input/prompts/sh020-image.txt` và chỉnh biểu cảm nhẹ cho `sh050-image.txt`.
- **Cổng bắt buộc (luật 26/11):** Trình đủ frame của cả 7 shot cho Richard duyệt trước khi bấm gen clip.

## 2. Gen 7 clip & Dựng Master (~37–40s)

- Frames-direct, Agent TẮT, Veo 3.1 Lite, 8s, 9:16, 1 output, 10cr/clip (~70cr tổng). Paste nguyên văn `input/prompts/sh010-motion.txt`..`sh070-motion.txt`.
- Lưu ý diễn xuất `sh030`: đảm bảo đầu clip My có nhịp **nhếch mép cười khẩy** rõ nét ngay sau câu nói của `Phúc` ở `sh020`.
- Trim gọn khoảng nghỉ thừa cuối mỗi clip (~4,5–6s/clip) để bản dựng cuối rơi vào **~37–40 giây** nhịp dồn dập; crop sạch dấu sao AI/chữ Veo; title pill vàng `#FFD400` **"Thưởng Tết 200 nghìn"** 2s đầu + bìa; sh040 chèn thẻ bình luận dưới bài đăng xe mới bằng Remotion ở hậu kỳ (màn hình điện thoại không lộ ra máy).
- Hộp câu hỏi kết `sh070` trắng nền đen ~2,5s cuối; 1 SFX tại `sh060`.
- Caption hồ sơ (1 dòng, luật 12/12): `Tăng ca cả năm thưởng Tết 200 nghìn, chiều vợ sếp khoe xe 2 tỷ. 🐶`
- Comment ghim gợi ý share: `Gửi cho đồng nghiệp đang hóng thưởng Tết cùng công ty.`
