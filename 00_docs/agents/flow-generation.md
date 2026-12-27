# Gen ảnh/video bằng Google Flow

Đọc trước khi dựng frame hoặc gen clip. Tách từ `AGENTS.md` ngày 2026-12-10; bản gốc nguyên văn: [archive/AGENTS-full-2026-12-10.md](archive/AGENTS-full-2026-12-10.md). Hướng dẫn giao việc Muse chi tiết: [../production-workflow.md](../production-workflow.md).

Quy trình UI dưới đây chạy thành công ngày 2026-11-14 theo báo cáo sản xuất; chưa có runner tự động. Giá, quota, watermark, khả năng xuất là quan sát trên tài khoản ngày đó — kiểm tra lại UI trước mỗi lần gen.

## Phân công

- **Quy tắc sinh video — chốt 2026-12-27:** Sinh video bằng **chính Muse** trước; nếu Muse lỗi mới fallback sang gen bằng **Google Flow** (ưu tiên tài khoản `tinphim2016@gmail.com` trước). Vẫn tuân thủ **luật 2026-11-26**: trình frame cho Richard duyệt trước khi gen video mọi clip.
- **Muse lái giao diện Flow web chính chủ trong Chrome của người dùng** (không dùng gflow CLI hay công cụ reverse-engineered) để dựng ảnh cảnh và gen clip khi fallback sang Flow theo từng gói shot được duyệt. Người dùng duyệt hướng/kịch bản và QC bản cuối; đăng bài chỉ khi người dùng yêu cầu rõ.
- Đơn vị sản xuất một shot = **1 ảnh tĩnh cảnh (frame đầu) + 1 prompt chuyển động ngắn**. Scene/prop/camera lock thuộc khâu dựng ẢNH TĨNH, không viết thành prompt video dài.
- Chỉ gen shot đã được yêu cầu; không lưu cookie, mật khẩu, session.

## Tổ chức project Flow — chốt 2026-11-16

- Mỗi tập = một project riêng, tên `CNTM · EP001 · Dọn bàn`… Tạo khi bắt đầu chuẩn bị frame; không tạo sẵn cho mọi ý tưởng. Project `CNTM · LAB · Thảo My` dành cho thử nghiệm, không thay thư viện nguồn local hoặc trạng thái duyệt.
- Nếu UI có Collections: `00 · Tham chiếu`, `01 · Frame`, `02 · Takes`, `03 · Chọn dựng`. Gen lại/revision vẫn trong project tập; giữ lịch sử take.
- Ghi URL vào `flow_project` trong `episode.yaml`, tải frame/clip về đúng thư mục tập, giữ ánh xạ/hash. Không thêm trường ngoài schema.
- **Ưu tiên dùng lại ảnh đã có trong Flow:** kiểm tra picker **"Chọn dự án"** trước khi upload; chỉ upload khi chưa có. Sau khi upload/tạo asset mới, ghi ngay URL project + asset ID vào `02_characters/thao-my/wardrobe/REGISTRY.md` (hoặc `references.json`) rồi commit — **ref trong Flow luôn phải có trong git**.
- Giữ nguyên project/tài sản cũ; tập dở có thể hoàn tất ở project cũ. Không tự di chuyển/xóa tài sản để tổ chức lại. Quy ước này không phải xác nhận đã tạo project hay ủy quyền gen/đăng.

## Công thức gen (bắt buộc theo thứ tự)

1. Làm trong project riêng của tập; tra frame có sẵn qua picker "Chọn dự án". Khác project không có nghĩa phải upload/gen lại. Đổi tài khoản → chuyển nguyên frame tốt (mục cuối).
2. Chỉ dựng ảnh mới khi đã xác nhận không có frame dùng lại được. Dựng bằng **sửa ảnh Nano Banana (0 credit)** từ ảnh tham chiếu đã duyệt (mặt `thao-my-face-front-v002.png`, tỷ lệ `thao-my-body-front-v003.png`, thêm location khi cần), sửa trang phục/bối cảnh/tư thế/biểu cảm. Cổng: mặt và tóc giữ nguyên nhân vật; lệch mặt là dừng. Tối đa ~3 lượt sửa. Flow sửa tại chỗ: tải từng frame đã duyệt vào `input/frames/`, ghi SHA-256 và ánh xạ shot trong `episode.yaml` trước khi sửa tiếp. Không ghi đè frame đã dùng.
3. Gen video bằng **Frames (Khung hình) trực tiếp, TẮT Agent**: ảnh cảnh là frame đầu duy nhất, không frame cuối, không đính kèm thêm. Video, dọc 9:16, 8 giây, 1 output, **Veo 3.1 Lite = 10 credit/clip**.
4. Prompt video NGẮN: 1 hành động chính + câu thoại nguyên văn trong “” + hướng giọng (nữ miền Bắc) + cấm cơ bản (không nhạc, không phụ đề, không chữ, máy tĩnh).
5. **TUYỆT ĐỐI TRÁNH** chế độ Ingredients/nhân vật và đường qua Agent cho ảnh người thật — bị từ chối chính sách “người nổi tiếng” 5/5 lượt tối 2026-11-14. Agent còn tự đổi model/giá (Lite 10 ↔ Omni 24): nếu bị đưa vào bước duyệt plan, hủy và quay lại Frames. Mỗi lượt gen chỉ bấm 1 lần theo ủy quyền.
6. **Luật 2026-11-26 (Richard): gửi ảnh frame cho người dùng duyệt TRƯỚC mới được gen video — mọi clip, kể cả frame đã duyệt trước đó.** Mắt agent soi mặt không đáng tin (sh010 ep013 take002 agent bảo khớp, Richard REJECT) — mặt do người dùng quyết.
7. Credit: tài khoản miễn phí 50 credit/ngày, làm mới hằng ngày. Clip tải về 720p (720×1280, 24 fps); upscale 1080p/4K bị khóa. Flow khu vực này ép watermark AI — kiểm tra khi xuất bản.

## Tự bổ sung bối cảnh — chốt 2026-11-15

- Thiếu ảnh bối cảnh/frame khi đang chuẩn bị shot được yêu cầu: chủ động tạo/sửa bằng Flow web chính chủ trong project của tập, không dừng để hỏi. Đây là ủy quyền tạo ảnh, không phải gen video/đăng bài.
- Dùng Nano Banana; không tự thay mặt/body, không dùng Agent/Ingredients. Nếu tạo ảnh phát sinh phí ngoài 0 credit, không tự chấp nhận.
- Thiếu location trống: tạo ứng viên vào `review/` của location, ghi nguồn/project, chờ duyệt. Thiếu frame có nhân vật: dựng trong project, tải vào `input/frames/`, giữ phiên bản, ghi SHA-256/ánh xạ shot.
- Không tự ghi approved hay bật `approved_for_generation` chỉ vì đã tạo ảnh. Không dùng location trống thay frame có nhân vật.
- Không truy cập được Flow: báo rõ; không tự chuyển công cụ tạo ảnh khác khi chưa được ủy quyền.

## Dùng lại frame khi đổi tài khoản Flow — chốt 2026-12-05

- Ưu tiên frame có sẵn trong Flow đã được Richard chọn vì đúng mặt. Có thì dùng trực tiếp; không upload bản trùng hoặc dựng lại từ mặt/body/ref trang phục. Có ref trang phục ≠ đã có frame đúng mặt.
- Trước thao tác: đọc mục "Dùng lại frame khi đổi tài khoản" trong `../production-workflow.md`, tra `02_characters/thao-my/wardrobe/REGISTRY.md` và `00_docs/flow-frame-locations.csv`. Không có trong sổ ≠ không tồn tại trong Flow.
- Đổi tài khoản: tải đúng frame tốt từ tài khoản cũ hoặc dùng bản local nguyên gốc, upload nguyên file nếu chưa có. Không sửa Nano Banana/tái tạo nhân vật chỉ vì vừa upload. Ghi vị trí mới bằng mã tài khoản Flow (khác mã Muse); không lưu đăng nhập.
- Cần đổi cảnh/trang phục: tìm ảnh có sẵn gần nhất và trình phương án sửa. Không tìm thấy/không truy cập được thì ghi rõ trở ngại; không tự kết luận phải gen mới.
- Chỉ ghi đã chọn/đã duyệt khi có bằng chứng. Thay đổi này không tự cho phép gen video.

## Tái tạo nhân vật khi chuyển tài khoản (hết Pro)

Không làm mặc định; chỉ khi thực sự cần nhân vật mới và có yêu cầu. Nhân vật/asset ID/project không chuyển được bằng file. Tạo lại ThaoMy002 chỉ từ mặt AI `02_characters/thao-my/approved/thao-my-face-front-v002.png`, không upload ảnh người thật trong `source/`; gen thử 1 clip Lite trước khi làm loạt. Chi tiết: `02_characters/thao-my/RECREATE-FLOW-CHARACTER.md`.
