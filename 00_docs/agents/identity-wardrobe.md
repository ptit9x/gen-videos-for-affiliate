# Nhận diện nhân vật, trang phục và bối cảnh

Đọc trước khi chuẩn bị frame, thử đồ hoặc tạo bối cảnh. Tách từ `AGENTS.md` ngày 2026-12-10; bản gốc (gồm các ghi chú thử nghiệm đã bị thay thế): [archive/AGENTS-full-2026-12-10.md](archive/AGENTS-full-2026-12-10.md). Xem thêm [../flow-wardrobe-identity.md](../flow-wardrobe-identity.md).

## Nhận diện chuẩn hiện hành (lựa chọn cuối 2026-11-16)

- Nhân vật duy nhất đang triển khai: **Thảo My**. “Vy”, “Minh”, “Quân” trong `00_docs/research/` không phải dàn nhân vật đã triển khai; ưu tiên solo. Không suy ra nhân vật khác từ tên thư mục.
- Mặt/tóc chuẩn: `02_characters/thao-my/approved/thao-my-face-front-v002.png` (giống ảnh người dùng đưa; đề xuất trẻ hóa đã bỏ). Tóc nâu tối, mái thưa theo ảnh; không đổi theo mô tả cũ.
- Body chính diện: `thao-my-body-front-v003-face-v002-review.png` (đã duyệt rõ trong chat, copy nguyên byte vào `approved/`). Body v003 gốc: `thao-my-body-front-v003.png`, `-profile-screen-left-v003.png`, `-back-v003.png`. Hai góc ghép nghiêng/sau với mặt v002 chưa duyệt. Không chọn hair-density-r02 hoặc face-correction.
- Body v003 mặc áo thun trắng/quần short be chỉ để xem tỷ lệ. Cao khoảng 169 cm là ý đồ thiết kế; không suy ra số đo. Không trộn với body cũ. 27 ảnh cũ đã xoá theo yêu cầu, không khôi phục.
- File mặt v002 đuôi PNG nhưng dữ liệu JPEG; tính lại hash khi dùng, không mặc định manifest cũ khớp.
- Yêu cầu mở 2026-11-16: body review bị đánh giá thiếu tự nhiên, cần thử lại; giữ mặt v002 và tỷ lệ đã duyệt. Lần thử ở `02_characters/thao-my/review/flow-realism-test/` chưa ra ảnh (lỗi điều khiển Chrome). Mức recommended không thay user-approved.
- Trước khi gen body/thay vóc dáng mới: mô tả theo ảnh tham chiếu để người dùng duyệt rồi mới gen.
- Giữ thay đổi nhận diện ít vì đã đăng video. Không tạo lại nhận diện bằng chữ thuần; dùng ảnh master, tách từng góc, không dùng sheet nhiều góc/nhiều mặt làm tham chiếu.

## Quy tắc tủ đồ — chốt 2026-11-15

- Mỗi tập một bộ riêng phù hợp bối cảnh cho từng nhân vật; đa dạng giữa các tập, nhất quán trong tập. Tập nối cùng buổi/cảnh có thể giữ bộ (vd My ep004 → ep005). Không đổi mặt/tóc/vóc dáng khi thay đồ.
- Trước khi chuẩn bị frame, đọc `05_episodes/<tập>/wardrobe.md`; chưa có thì lập đề xuất, không tự coi là đã duyệt. Ghi bộ, nguồn ảnh/link, trạng thái duyệt, ảnh thử đồ/frame.
- Nguồn: chat hoặc `02_characters/<nhân-vật>/wardrobe/inbox/` — tự lưu nguồn và ánh xạ, không bắt người dùng thao tác folder. `review/` = ảnh thử đồ chờ duyệt; `approved/` chỉ nhận bản duyệt rõ. Ảnh người mẫu chỉ tham chiếu bộ đồ, không lấy nhận diện/cơ thể/phụ kiện.
- Chỉ tạo ảnh thử đồ/frame khi có yêu cầu tạo ảnh; sửa đồ từ ảnh nhân vật đã duyệt. Duyệt bản thử đồ trước khi gen video.
- Khi sản xuất: đồng bộ bộ đã chọn vào prompt ảnh, `image_sources` trong `episode.yaml`, ghi chú manifest; không thêm trường ngoài schema. Đổi bộ sau gen → tăng revision, giữ take cũ.

## Váy SANJOLI và affiliate aff-0001

- Váy SANJOLI đen là lựa chọn đã dùng của My, giữ nguồn.
- Váy kem + link `aff-0001` (https://s.shopee.vn/5LDVnTeC4f) đã chuyển sang ep003-sap-toi (xem `affiliate.md`/`wardrobe.md` của ep003). Nguồn: `02_characters/thao-my/wardrobe/inbox/ep002-sanjoli-kem/`.
- Các tập sau tiếp tục `aff-0001` nhưng đổi màu: trắng, xanh dương, hồng tại `02_characters/thao-my/wardrobe/inbox/sanjoli-color-variants/`. Từ ep004 chưa gán màu cụ thể; không gán thứ tự ảnh thành thứ tự tập.

## Bối cảnh

- `03_locations/`: phòng khách căn hộ (50 m² là tổng diện tích căn hộ), sân nội khu, café hẹn hò; đang chờ duyệt, chưa có master.
- Ảnh location trống là tài nguyên dùng chung; frame có nhân vật thuộc từng shot/tập. Không dùng location trống thay frame có Thảo My.
- Chỉ đưa vào `approved/` và cập nhật master trong `location.json` khi người dùng duyệt rõ. Đồng ý tổ chức folder ≠ duyệt location.
- Ảnh/frame mới giữ phiên bản riêng, không ghi đè master. Ảnh tạo bằng imagegen không chứng nhận quy trình Flow.
