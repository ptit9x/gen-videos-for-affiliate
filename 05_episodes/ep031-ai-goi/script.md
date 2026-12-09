# ep031 — Ai Gọi?

Series: **Thảo My và chó Báo** · r02 · 05/12/2026. Bản phát triển theo yêu cầu Richard: hài hơn, cho phép dài hơn. **Nháp chờ duyệt**, giữ số tập đã xếp.

## Tình huống và nhịp hài

My nhận lời khen chăm chỉ, Báo nhận công; cả hai tranh nhau kể công dọn lông.

Mục tiêu dựng khoảng **44 giây** (cho phép co giãn theo diễn xuất). Mỗi lượt Flow nguồn khoảng 8 giây; các mốc dựng dưới đây là ước tính, chưa thử giọng. Giữ khoảng dừng trước câu chốt; không kéo đuôi mọi shot tới 8 giây.

## Storyboard

| Shot | Người nói / thoại nguyên văn | Một hành động chính | Góc máy | Nhịp dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My: “Mẹ vừa gọi, khen chị dạo này chăm hẳn.” | My đặt điện thoại lên bàn. | Cận vừa My, máy tĩnh | 0–4s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh020 | Báo: “Nhờ em cả.” | Báo ngẩng đầu. | Cận ngang tầm mắt Báo, máy tĩnh | 4–8s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh030 | My: “Ừ. Ngày hút lông ba lượt.” | My giơ đầu máy hút bụi đã tắt. | Cận vừa My, máy tĩnh | 8–12s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh040 | Báo: “Em tạo công ăn việc làm.” | Báo ngồi thẳng. | Cận ngang tầm mắt Báo, máy tĩnh | 12–16s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh050 | My: “Thế em phụ chị cái gì?” | My nhìn xuống. | Cận vừa My, máy tĩnh | 16–20s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh060 | Báo: “Em ngồi yên cho chị hút.” | Báo nằm xuống thảm. | Cận ngang tầm mắt Báo, máy tĩnh | 20–24s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh070 | My: “Hôm qua chị vừa hút xong, em lăn ra đúng chỗ đấy.” | My chỉ vào thảm. | Cận vừa My, máy tĩnh | 24–29s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh080 | Báo: “Em kiểm tra chất lượng.” | Báo nghiêng đầu. | Cận ngang tầm mắt Báo, máy tĩnh | 29–33s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh090 | My: “Tốt. Giờ chị kiểm tra chất lượng bộ lông nhé.” | My cầm bàn chải chó. | Cận vừa My, máy tĩnh | 33–38s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh100 | Báo: “Em xin nghỉ. Công ty không thể bắt nhân viên làm hết mọi việc.” | Báo quay mặt đi. | Cận ngang tầm mắt Báo, máy tĩnh | 38–43s | Ref Báo + bối cảnh/đạo cụ nhất quán |

Giữ phản ứng cuối khoảng 1 giây nếu take phù hợp, không mặc định gen thêm clip. Người nghe ở ngoài hình; hướng nhìn nối nhau. Các câu cãi được nói rất tỉnh, không gào hoặc nhấn mọi chữ.

## Continuity và khả năng thực hiện

Máy hút bụi luôn tắt; không cần SFX tiếng máy hoặc hiệu ứng lông bay. Bàn chải ở bàn cạnh My từ đầu để sh090 chuyển cảnh khi đã cầm. Không có mẹ hoặc giọng mẹ tham gia.

My: `02_characters/thao-my/approved/thao-my-face-front-v002.png` + `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`, Golden trưởng thành, lông vàng mật ong, không tay người hoặc đồ mặc. Trang phục và frame/bối cảnh cụ thể còn chờ duyệt; giữ một bộ trong tập. Tra frame có sẵn theo workflow trước khi đề xuất dựng ảnh mới.

## Giọng, hậu kỳ và trạng thái

My giữ native nữ miền Bắc nếu phù hợp; shot lệch giọng thì lồng clone ThaoMy. Theo bản repository vừa pull ngày 05/12, Báo đã có mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav` và transcript đi kèm từ ep019. Mẫu dùng cho clone zero-shot, chưa được khóa thành preset; đối chiếu README nhân vật và phương án lồng hiện hành khi sản xuất, không coi prompt native là khóa giọng.

Hard cut; không nhạc nền. Một SFX Freesound tại cú chốt cuối, chọn URL/license khi dựng; không chèn ở các miếng giữa. Remotion BasicCaptions boxed và SRT rời. Crop icon khi có trước lớp chữ. Chưa tạo prompt generation, frame, clip hoặc QC; cần Richard duyệt kịch bản và từng frame trước gen. Không chỉ định affiliate. Bản r01 giữ tại `prep/before-r02/script.md` để đối chiếu nội dung.
