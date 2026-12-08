# Work log — ep026-ve-muon

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 41s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 08/12/2026 — Viết lại r03 theo chiến lược kịch bản mới

Sau scan 08/12 (trụ tiền + chuyện nhà thắng, hook số tiền, câu hỏi lựa chọn kết), Richard yêu cầu sửa ep026 theo chiến lược mới; ep025 đã sản xuất nên giữ nguyên bản r02, khôi phục từ git. R03 ep026: 5 shot, ~32–35s, My nói toàn bộ thoại, Báo không thoại (bỏ lồng clone Báo), hook "450 nghìn + cái nhìn phụ huynh", twist mua gân bò bằng tiền tăng ca, chốt câu hỏi lựa chọn. R02 giữ tại prep/before-r03. Nháp chờ duyệt; chưa tạo frame, prompt gen, media; chưa phân công Muse; chưa đăng.

## 08/12/2026 — Duyệt nội dung r03

Richard chốt "Duyệt nội dung" trong chat: thoại và premise r03 đạt, chưa duyệt trang phục/frame/gen. Đã cập nhật trạng thái trong script.md và production-tracker.csv (draft → script_approved). Bước tiếp theo: trình wardrobe.md để chốt trang phục, sau đó lập hồ sơ generation khi có yêu cầu.

## 08/12/2026 — Chốt trang phục B, lập hồ sơ generation

Richard chọn phương án B: váy maxi lụa hai dây SANJOLI màu trắng (nguồn sanjoli-color-variants, aff-0001); phương án A bị loại, giữ lịch sử trong wardrobe.md. Đã lập hồ sơ generation offline: 5 ref đã duyệt copy vào input/references (hash khớp sổ: face v002 8793c0ce…, body v003-face-v002 50195e87…, living-room ae3b5a34…, ghost f416ad78…, váy trắng b16dae2e…), 10 prompt ảnh/motion (input/prompts/), episode.yaml 5 shot (frame_status missing_local, approved_for_generation=false, takes rỗng, flow_project null), edit/manifest.yaml (giọng: giữ native nếu nữ miền Bắc, lệch thì lồng clone ThaoMy; Báo không thoại; SFX Freesound chọn khi dựng). Validator mặc định exit 0, notes thiếu frame đúng dự kiến. Chưa có project Flow, chưa phân công Muse, chưa gen media; frame dựng xong trình Richard duyệt từng frame trước gen.
