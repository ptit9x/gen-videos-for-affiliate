# ep028 "Nghe Chọn Lọc" — Giao việc Muse Spark

Ngày lập: 09/12/2026 (cập nhật cùng ngày sau khi Richard chỉ định trang phục). Kịch bản r04 **đã Richard duyệt 09/12** (`script.md`); **trang phục đã chỉ định: váy maxi lụa hai dây SANJOLI màu đen** (giữ nguyên mẫu váy tập trước, đổi màu; nguồn ref đen đã dùng ep006). Frame và gen chưa duyệt. Quy trình gốc: `00_docs/production-workflow.md`. File: `episode.yaml` (schema 2), 14 prompt tại `input/prompts/`, references tại `input/references/` (5 file, hash khớp kho).

## 0. Gốc dựng frame — ưu tiên đổi màu từ frame ep026 đã duyệt

5 frame ep026 (project `https://flow.google.com/project/9a3c3fb6-508d-4570-acb7-55a2a8a7c078`, duyệt 23:54 08/12) đang mặc **cùng mẫu váy màu trắng**: dùng làm gốc Nano Banana, **đổi màu váy trắng → đen, giữ nguyên mặt/tóc/tư thế** — kiểm tra cổng: váy đen phải giữ nguyên kiểu dáng (hai dây, maxi suông), mặt/tóc không đổi; lệch là dừng. Tra trước qua picker "Chọn dự án", không upload bản copy.

| Shot | Gốc đề xuất | Điểm phải có | Ghi chú frame |
|---|---|---|---|
| sh010 | frame ep026 sh010 (váy trắng → đen) | My đứng cầm bàn chải; **Báo nằm mắt nhắm kín** trên thảm (đổi tư thế ngồi → nằm) | Frame A — dùng chung cho sh020 (mũi hít là chuyển động trong clip) và sh050 nếu bố cục khớp |
| sh030 | frame A | My nhấc bánh định quay đi; **Báo ngồi dậy mắt mở** | Frame B riêng |
| sh040 | frame B | My giơ bàn chải; **Báo ngồi nhưng lùi ra sau** | Frame C riêng |
| sh050 | frame A (dùng lại nguyên) | close-up chỉ Báo nằm mắt nhắm | Nếu cần crop/góc khác thì lưu frame riêng, không ghi đè frame A |
| sh060 | ref Báo (dựng riêng) | **Báo bật dậy vẫy đuôi**, háo hức | Frame D riêng |
| sh070 | frame B hoặc A | My nhìn máy hạ bánh; Báo vẫy đuôi dưới khung | Dùng lại frame có sẵn nếu khớp |

## 1. Thông số gen (không đổi)

- Frames trực tiếp, **TẮT Agent**; dọc 9:16, 8 giây, đúng 1 output, Veo 3.1 Lite = 10 credit/clip. 7 shot → 70 credit.
- Prompt video soạn sẵn trong `input/prompts/sh*-motion.txt` — dùng nguyên văn. sh050/sh060 thoại My nằm ngoài khung (nói ngoài hình) — ghi đúng như prompt.
- sh010 có số "ba lần": nghe lại clip, Veo đọc sai số thì tắt tiếng gốc lồng clone ThaoMy (quy tắc 18/11); giọng nữ miền Bắc đúng thì giữ native.

## 2. Ràng buộc dựng ảnh (Nano Banana, 0 credit/ảnh)

- Tối đa ~3 lượt sửa ảnh lấy bản tốt. Mặt và tóc My giữ nguyên nhân vật; lệch mặt là dừng.
- Đạo cụ khóa: bàn chải gỗ màu be; gói bánh bao giấy màu đất **nhãn trơn không chữ** — frame có chữ đọc được là REJECT.
- Tải frame về `input/frames/shNNN-frame-v1.png`, tính SHA-256, điền `first_frame` + asset ID + URL project vào `episode.yaml`, commit sau mỗi frame duyệt. Không ghi đè frame đã dùng.

## 3. Cổng duyệt (bắt buộc, luật 26/11)

1. **MỖI frame** trình Richard duyệt trước khi gen clip tương ứng — kể cả frame đổi màu từ ep026.
2. Frame trình duyệt kèm kiểm tra góc phải-trên sạch badge AI.
3. Duyệt frame → gen clip theo `sh*-motion.txt`; mỗi lượt bấm 1 lần; không qua Agent; bị kéo vào plan Agent thì hủy.
4. Clip về `generated/shNNN-takeNNN.mp4`, ghi take/clip ID vào `episode.yaml`, QC theo `sitcom-flow-assembly`. Không tự đăng bài.

## 4. Trạng thái và những gì KHÔNG làm

- Chưa phân công tài khoản Muse (Richard giao); tạo project khi bắt đầu, tên `CNTM · EP028 · Nghe Chọn Lọc`.
- Không chỉ định affiliate; không nhạc nền/SFX giữa các miếng (SFX cuối twist sh060 chỉ khi dựng, Freesound ghi license vào manifest); không tự sửa thoại đã duyệt — thấy vấn đề thì báo Richard tăng revision.
- Mục tiêu dựng: 7 clip nguồn ~8 giây → bản dựng ~31 giây, hard cut, không nhạc nền.
