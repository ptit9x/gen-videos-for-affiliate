# ep028 "Nghe Chọn Lọc" — Giao việc Muse Spark

Ngày lập: 09/12/2026. Tài liệu giao việc cho Muse điều hành UI Google Flow. Kịch bản r04 **đã Richard duyệt 09/12** (`script.md`); **trang phục đang ở trạng thái ĐỀ XUẤT — cần Richard duyệt (hoặc đổi set) TRƯỚC khi dựng frame đầu tiên**; frame và gen chưa duyệt. Quy trình gốc: `00_docs/production-workflow.md`. File: `episode.yaml` (schema 2), 14 prompt tại `input/prompts/`, references tại `input/references/` (4 file, hash khớp manifest ep026).

## 0. Cổng trước khi làm

1. **Trang phục chưa duyệt**: đề xuất là áo thun rộng cổ tròn nâu sữa + quần âu ống suông đen (xem `wardrobe.md`). Trình ảnh thử/frame đầu cùng trang phục để Richard chốt — đổi set thì sửa khối "Trang phục" trong image prompt rồi dựng lại, không đổi kịch bản.
2. Tra frame có sẵn qua picker "Chọn dự án" trước khi dựng ảnh mới. Lưu ý: 5 frame ep026 duyệt 08/12 có **váy trắng** — trang phục ep028 khác nên không dùng lại nguyên frame, chỉ tham khảo bố cục thảm/đèn nếu Richard đồng ý sửa từ đó.

## 1. Thông số gen (không đổi)

- Frames trực tiếp, **TẮT Agent**; dọc 9:16, 8 giây, đúng 1 output, Veo 3.1 Lite = 10 credit/clip. 7 shot → 70 credit.
- Prompt video soạn sẵn trong `input/prompts/sh*-motion.txt` — dùng nguyên văn. sh050/sh060 thoại My nằm ngoài khung (nói ngoài hình) — ghi đúng như prompt.
- sh010 có số "ba lần": nghe lại clip, Veo đọc sai số thì tắt tiếng gốc lồng clone ThaoMy (quy tắc 18/11); giọng nữ miền Bắc đúng thì giữ native.

## 2. Dựng frame — tư thế Báo và frame dùng chung (Nano Banana, 0 credit/ảnh)

| Shot | Gốc đề xuất | Điểm phải có | Ghi chú frame |
|---|---|---|---|
| sh010 | refs mặt+body+location+Báo (dựng mới) | My đứng cầm bàn chải; **Báo nằm mắt nhắm kín** trên thảm | Frame A — dùng chung cho sh020 (mũi hít là chuyển động trong clip) và sh050 nếu bố cục khớp |
| sh030 | frame A | My nhấc bánh định quay đi; **Báo ngồi dậy mắt mở** | Frame B riêng |
| sh040 | frame B | My giơ bàn chải; **Báo ngồi nhưng lùi ra sau** | Frame C riêng |
| sh050 | frame A (dùng lại nguyên) | close-up chỉ Báo nằm mắt nhắm | Nếu cần crop/góc khác thì lưu thành frame riêng, không ghi đè frame A |
| sh060 | refs Báo (dựng riêng) | **Báo bật dậy vẫy đuôi**, háo hức | Frame D riêng |
| sh070 | frame B hoặc A | My nhìn máy hạ bánh; Báo vẫy đuôi dưới khung | Dùng lại frame có sẵn nếu khớp |

- Tối đa ~3 lượt sửa ảnh lấy bản tốt. Kiểm tra cổng: **mặt và tóc My giữ nguyên nhân vật**; lệch mặt là dừng.
- Đạo cụ khóa: bàn chải gỗ màu be; gói bánh bao giấy màu đất **nhãn trơn không chữ** (chữ giả trên bao bì là lỗi gen thường gặp — frame có chữ đọc được là REJECT).
- Tải frame về `input/frames/shNNN-frame-v1.png`, tính SHA-256, điền `first_frame` + asset ID + URL project vào `episode.yaml`, commit sau mỗi frame duyệt.

## 3. Cổng duyệt (bắt buộc, luật 26/11)

1. **MỖI frame** trình Richard duyệt trước khi gen clip tương ứng — kể cả frame dùng lại.
2. Frame trình duyệt kèm kiểm tra góc phải-trên sạch badge AI.
3. Duyệt frame → gen clip theo `sh*-motion.txt`; mỗi lượt bấm 1 lần; không qua Agent.
4. Clip về `generated/shNNN-takeNNN.mp4`, ghi take/clip ID vào `episode.yaml`, QC theo `sitcom-flow-assembly`. Không tự đăng bài.

## 4. Trạng thái và những gì KHÔNG làm

- Chưa phân công tài khoản Muse (Richard giao); tạo project khi bắt đầu, tên `CNTM · EP028 · Nghe Chọn Lọc`.
- Không chỉ định affiliate; không nhạc nền/SFX giữa các miếng (SFX cuối twist sh060 chỉ khi dựng, Freesound ghi license vào manifest); không tự sửa thoại đã duyệt — thấy vấn đề thì báo Richard tăng revision.
- Mục tiêu dựng: 7 clip nguồn ~8 giây → bản dựng ~31 giây, hard cut, không nhạc nền.
