# Work log

## 05/12/2026 — viết kịch bản

- Richard yêu cầu đọc hội thoại chia sẻ và làm tiếp từ ep22 cho series Thảo My và chó Báo.
- Đã đọc link bằng Chrome, đối chiếu tracker và script ep020–021, ep025, hồ sơ Báo và nguồn nhận diện My.
- Tạo script ep022 “Lau Quanh” r01 từ tập mẫu trong nguồn; đề xuất trang phục, chưa duyệt.
- Viết thêm bốn nháp tiếp nối tại `next-scripts.md`; chưa gán số vì ep023–025 và ep029–030 đã có nội dung, ep023 đã có phân công/trạng thái script_approved. Không thay người phụ trách hoặc ghi đè tập.
- Chưa gen ảnh/video, dựng, xuất bản hoặc tạo/cập nhật tác vụ tự động. Chưa commit/push; không xác nhận đồng bộ remote.

## 05/12/2026 — review kịch bản + lập hồ sơ generation

- Review r01 lúc 14:20, verdict **CẦN SỬA**: (1) giọng Báo ghi ưu tiên native theo quyết 02/12 + "chưa có preset" — sai luật hiện hành (clone Báo + tắt hẳn tiếng Veo, preset BaoClone đã dùng ep020/ep021); (2) hook 3s không có mặt My; (3) sh040 là ảnh tĩnh 6–8s, chưa định rõ cách làm. Richard **CHỐT** 14:27: sửa lỗi giọng Báo + 4 quyết định (thời lượng 18–20s; wardrobe áo thun xanh nhạt + quần kem; text "Dọn nhà: 99%" fallback hậu kỳ; location phòng khách ep021 ban ngày); hook giữ như bản nháp; sh040 dựng Nano Banana từ frame sh010 đã duyệt.
- Hồ sơ generation đã lập: episode.yaml (script_approved, 4 shot, approved_for_generation=false — frame chưa có, chưa duyệt), input/prompts/ (7 file: image+motion sh010/sh020/sh030, image sh040), input/references/ (ghost, mặt v002, body v003-face-v002-review, living-room-empty-v001 — copy, SHA khớp nguồn), edit/manifest.yaml (audio_plan: clone ThaoMy + BaoClone, mute native, voice_status locked_2026_12_05). flow_project: null — tạo khi chuẩn bị frame.
- Validator mặc định: **pass, exit 0** ("Episode structure valid"), 4 NOTE first frame missing (đúng — frame chưa dựng). Generation gate (--stage generation): **exit 1 như dự kiến** — thiếu approved_for_generation + frame duyệt (4 shot), sh040 không có motion prompt (là ảnh tĩnh, theo thiết kế), chưa có Flow project. Gate sẽ chạy lại sau khi frame duyệt + tạo project.
- Tracker: ep022 draft → script_approved. Sổ frame Flow: chạy lại builder, thêm 4 dòng noframe ep022.
- Chưa gen frame/clip, chưa commit/push.

## 05/12/2026 — đổi trang phục sang thử 2 bộ cherry + gen frame Flow

- 14:35 Richard: thử bộ Cherry trắng thay áo thun xanh nhạt + quần kem. 14:36 Richard: thử thêm váy lụa cherry, xem bộ nào hợp. 14:36 Richard: gen ảnh trên Google Flow tài khoản tinphim2016 ngay.
- 2 bộ thử: A pijama trắng họa tiết cherry đỏ (ảnh chúc ngủ ngon 11/12, cherry-white-01-lamp-flowers.jpg — thấy rõ cả áo + quần); B váy lụa 2 dây trắng cổ đổ họa tiết cherry xanh (ảnh 01/12, cherry-satin-01-sitting.jpg). Cả 2 ảnh đã copy vào input/references/ (wardrobe-cherry-white-pajama-ref.jpg sha 39246150…, wardrobe-cherry-silk-dress-ref.jpg sha 15268451…). Không có link affiliate cherry trong affiliate-links.csv.
- Prompt sh030 viết lại 2 bản: sh030-image.txt = A (sha 691aefe8…, bản chính trong episode.yaml), sh030-image-b.txt = B (sha 09d2cd43…). Các shot khác không đổi (sh010/sh020/sh040 không có My).
- Frame task: browser task Flow tinphim2016, project mới 'CNTM · EP022 · Lau Quanh', dựng 4 frame + 1 biến thể sh030-B bằng Nano Banana (0 credit), chỉ làm ảnh — KHÔNG gen clip (luật frame-first: trình frame cho Richard duyệt trước).
