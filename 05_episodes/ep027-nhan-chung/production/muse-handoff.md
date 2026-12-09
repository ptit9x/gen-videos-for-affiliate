# ep027 "Nhân Chứng" — Giao việc Muse Spark

Ngày lập: 09/12/2026. Tài liệu giao việc cho Muse điều hành UI Google Flow. Kịch bản r04 **đã Richard duyệt 09/12** (`script.md`); trang phục đã chỉ định; **frame và gen chưa duyệt**. Quy trình gốc: `00_docs/production-workflow.md`. File bất đồng bộ: `episode.yaml` (schema 2), 12 prompt tại `input/prompts/`, references tại `input/references/` (hash khớp manifest ep026).

## 0. Thông số gen (không đổi)

- Frames trực tiếp, **TẮT Agent**; dọc 9:16, 8 giây, đúng 1 output, Veo 3.1 Lite = 10 credit/clip. 6 shot → 60 credit.
- Prompt video NGẮN đã soạn sẵn trong `input/prompts/sh*-motion.txt` — dùng nguyên văn, không thêm bớt.
- Thoại nguyên văn trong dấu “” theo từng shot trong `episode.yaml`. Câu sh010 có số "bốn lần": nghe lại clip, Veo đọc sai số thì tắt tiếng gốc lồng clone ThaoMy (quy tắc giọng 18/11); giọng nữ miền Bắc đúng thì giữ native.

## 1. Dựng frame — thứ tự và gốc sửa (Nano Banana, 0 credit/ảnh)

**Bước tra trước:** qua picker "Chọn dự án", dùng lại ảnh đã có trong Flow — ưu tiên **5 frame ep026 đã Richard duyệt 23:54 08/12** (project `https://flow.google.com/project/9a3c3fb6-508d-4570-acb7-55a2a8a7c078`, tài khoản đã làm ep026): cùng bối cảnh cửa căn hộ tối, đèn vàng, váy kem (đổi màu so với ep026), Báo trên thảm. Không upload bản copy mới.

| Shot | Gốc sửa đề xuất | Điểm phải có trong frame |
|---|---|---|
| sh010 | frame ep026 sh010 (đã duyệt) | My khựng ở ngưỡng cửa; **Báo NẰM giữa đống 4 món đồ** trên thảm (thay tư thế ngồi); đống đồ: dép mới màu đất, tất trắng, lược gỗ, dép rách mũi xám bạc màu dưới cùng |
| sh020 | frame ep027 sh010 vừa dựng | My quỳ một gối bên đống, tay nhấc cái lược; Báo nằm nhìn My |
| sh030 | frame ep027 sh020 | Báo **quay mặt sang bên, không nhìn My**; My quỳ nghiêng đầu |
| sh040 | ref Báo + bối cảnh (dựng riêng) | Cận ngang mắt Báo, **chỉ Báo + đống đồ trong hình**; hai chân trước ôm chặt đống đồ, cằm trên đống. KHÔNG dùng frame nằm im chung |
| sh050 | frame ep027 sh020 | Tay My khựng trên **dép rách mũi** (dưới cùng); dép rách nằm dưới cằm Báo, Báo gác cằm giữ, mắt nhìn lên My |
| sh060 | frame ep027 sh050 | My ngồi xuống sàn cạnh đống, nhìn thẳng máy, tay lên đầu Báo; Báo gác cằm trên dép rách, mắt lim dim |

- Tối đa ~3 lượt sửa ảnh lấy bản tốt. Kiểm tra cổng: **mặt và tóc My phải giữ nguyên nhân vật** — lệch mặt là dừng, không đốt credit video vào frame hỏng.
- Màu đạo cụ (đất/trắng/gỗ/xám bạc) là **đề xuất của bản r04** — Richard có thể đổi màu khi duyệt frame; đổi màu = sửa ảnh lại, không đổi kịch bản.
- Tải từng frame về `input/frames/` theo tên `shNNN-frame-v1.png`, tính SHA-256, điền `first_frame` + `flow_image_asset_id` + URL project vào `episode.yaml`, commit ngay sau mỗi frame duyệt. Không ghi đè frame đã dùng; clip là asset riêng.

## 2. Cổng duyệt (bắt buộc, luật 26/11)

1. **MỖI frame** (kể cả gốc ep026 tái sử dụng) phải trình Richard duyệt **trước khi gen clip** tương ứng. Chưa duyệt = chưa gen.
2. Frame trình duyệt kèm kiểm tra góc phải-trên sạch icon/badge AI (tiền lệ ep026: frame dính badge bị REJECT).
3. Richard duyệt frame → gen clip shot đó theo `sh*-motion.txt`. Mỗi lượt gen bấm 1 lần; không qua Agent; nếu UI kéo vào plan Agent thì hủy.
4. Clip về lưu `generated/shNNN-takeNNN.mp4`, ghi take/clip ID vào `episode.yaml`, QC theo `sitcom-flow-assembly` (clip_qa.py từng clip). Không tự đăng bài.

## 3. Trạng thái và những gì KHÔNG làm

- Chưa phân công tài khoản Muse (Richard giao); chưa tạo project Flow của tập — tạo khi bắt đầu, tên `CNTM · EP027 · Nhân Chứng`.
- Không chỉ định affiliate; không thêm nhạc nền/SFX giữa các miếng (SFX cuối twist sh050 chỉ khi dựng, tải Freesound ghi license vào manifest); không tự sửa thoại đã duyệt — thấy vấn đề thoại thì báo Richard tăng revision.
- Mục tiêu dựng: 6 clip nguồn ~8 giây → bản dựng ~34 giây, hard cut, không nhạc nền.
