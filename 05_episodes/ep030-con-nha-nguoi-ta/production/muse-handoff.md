# ep030 "Con Nhà Người Ta" — Giao việc Muse Spark

Ngày lập: 10/12/2026. Tài liệu giao việc cho Muse điều hành UI Google Flow. Kịch bản r07 **đã Richard duyệt 10/12/2026** (`script.md`); format talking-head một góc máy cố định tại bàn ăn, 6 shot. **Trang phục đề xuất:** đầm maxi lụa hai dây SANJOLI màu đen (`wardrobe.md`, lưu ý cảnh ăn cơm có thể cần đồ ở nhà — chờ Richard chốt cùng frame đầu). **Frame và gen chưa duyệt.** Quy trình gốc: `00_docs/production-workflow.md`.

## 0. Thông số gen (không đổi)

- Frames trực tiếp, **TẮT Agent**; dọc 9:16, 8 giây, đúng 1 output, Veo 3.1 Lite = 10 credit/clip. 6 shot → 60 credit.
- Prompt video NGẮN đã soạn sẵn trong `input/prompts/sh*-motion.txt` — dùng nguyên văn, không thêm bớt.
- Thoại nguyên văn theo từng shot trong `episode.yaml`. Lưu ý sh010/sh050 có số ("ba triệu", "mười triệu"): kiểm tra phát âm khi QC, Veo đọc sai hoặc lệch giọng thì tắt tiếng gốc lồng clone ThaoMy; giọng nữ miền Bắc đúng thì giữ native.

## 1. Dựng frame — Nano Banana (0 credit/ảnh), giữ 1 frame nền chung

**Bước tra trước:** qua picker "Chọn dự án", kiểm tra xem tài khoản Flow đang dùng đã có sẵn ref mặt/body/phòng khách/Báo/váy đen (ep006) chưa; không upload trùng nếu đã có.

- **Điểm cốt lõi format talking-head:** cả 6 shot dùng **cùng một góc máy cận vừa tại bàn ăn, ánh sáng đèn vàng buổi tối, Báo nằm im trên thảm sàn phía sau**. Dựng chuẩn frame sh010 trước, trình Richard duyệt mặt/trang phục/bối cảnh; sau khi sh010 được duyệt, dùng chính frame sh010 làm gốc sửa Nano Banana cho các shot `sh020`–`sh060`.

| Shot | Gốc sửa đề xuất | Điểm phải có trong frame |
|---|---|---|
| sh010 | 5 ref trong `input/references/` | My ngồi bàn ăn nhìn thẳng máy, tay giơ 3 ngón; trên bàn có bát cơm + đũa + điện thoại úp; Báo nằm im phía sau |
| sh020 | frame sh010 (đã duyệt) | My cầm bát cơm và đũa khựng giữa chừng, nhìn thẳng máy |
| sh030 | frame sh010 | Bát đũa đã đặt xuống bàn; My cầm điện thoại 2 tay gõ mạnh (màn hình tắt trơn, không chữ), mặt cáu nhẹ |
| sh040 | frame sh010 | My nhìn xuống điện thoại (không lộ chữ màn hình), mặt chùng xuống trầm lắng |
| sh050 | frame sh010 | My hạ điện thoại, mắt hơi rưng nhẹ (`eyes glistening, small trembling smile`), cười méo |
| sh060 | frame sh010 | My đưa tay lau nhẹ khóe mắt, nhìn thẳng máy mỉm cười ấm áp |

- Kiểm tra cổng: **mặt và tóc My giữ nguyên `thao-my-face-front-v002.png`**, lệch mặt là dừng. Tải từng frame về `input/frames/shNNN-frame-v1.png`, tính SHA-256, điền `episode.yaml`.

## 2. Cổng duyệt (bắt buộc, luật 26/11)

1. **MỖI frame** phải trình Richard duyệt **trước khi gen clip** tương ứng. Chưa duyệt = chưa gen.
2. Frame trình duyệt kèm kiểm tra góc phải-trên sạch icon/badge AI.
3. Richard duyệt frame → gen clip theo `sh*-motion.txt`. Bấm 1 lần; không qua Agent.
4. Clip về `generated/shNNN-takeNNN.mp4`, ghi take/clip ID vào `episode.yaml`, QC theo `sitcom-flow-assembly`. Không tự đăng bài.

## 3. Hậu kỳ & những gì KHÔNG làm

- Chưa phân công tài khoản Muse (Richard giao); tạo project Flow khi bắt đầu, tên `CNTM · EP030 · Con Nhà Người Ta`.
- Hậu kỳ Remotion: chèn ảnh cuốn sổ tiết kiệm ở `sh040`/`sh050`, giữ 1 SFX nhẹ ở twist `sh050`, BasicCaptions boxed + SRT + banner vàng, câu hỏi kết burn-in `sh060` giữ 1,5s cuối. Crop icon Veo trước lớp chữ.
- Không chỉ định affiliate; không tự sửa thoại đã duyệt. Mục tiêu dựng: 38–44 giây.
