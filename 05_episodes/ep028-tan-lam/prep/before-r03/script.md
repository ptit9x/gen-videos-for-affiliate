# ep028 — Tan Làm

Series: **Thảo My và chó Báo** · r02 · 05/12/2026. Bản phát triển theo yêu cầu Richard: hài hơn, cho phép dài hơn. **Nháp chờ duyệt**, giữ số tập đã xếp.

## Tình huống và nhịp hài

Báo nhận hỗ trợ tinh thần, xin lương rồi bị trả đúng loại công mình đã làm.

Mục tiêu dựng khoảng **43 giây** (cho phép co giãn theo diễn xuất). Mỗi lượt Flow nguồn khoảng 8 giây; các mốc dựng dưới đây là ước tính, chưa thử giọng. Giữ khoảng dừng trước câu chốt; không kéo đuôi mọi shot tới 8 giây.

## Storyboard

| Shot | Người nói / thoại nguyên văn | Một hành động chính | Góc máy | Nhịp dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My: “Cuối cùng cũng xong việc.” | My khép laptop. | Cận vừa My, máy tĩnh | 0–4s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh020 | Báo: “Tốt. Phát lương đi chị.” | Báo ngẩng đầu bên chân bàn. | Cận ngang tầm mắt Báo, máy tĩnh | 4–8s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh030 | My: “Em ngủ cả buổi. Lương gì?” | My nhìn xuống. | Cận vừa My, máy tĩnh | 8–12s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh040 | Báo: “Em hỗ trợ tinh thần.” | Báo ngồi thẳng. | Cận ngang tầm mắt Báo, máy tĩnh | 12–16s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh050 | My: “Chị gọi năm lần em có dậy đâu.” | My giơ bàn tay xòe năm ngón. | Cận vừa My, máy tĩnh | 16–20s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh060 | Báo: “Chị thấy em ngủ ngon nên cũng yên tâm làm còn gì.” | Báo nghiêng đầu. | Cận ngang tầm mắt Báo, máy tĩnh | 20–25s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh070 | My: “Rồi. Nhân viên xuất sắc. Chị tự hào về em.” | My vỗ tay nhẹ. | Cận vừa My, máy tĩnh | 25–30s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh080 | Báo: “Thế lương?” | Báo nhìn chờ. | Cận ngang tầm mắt Báo, máy tĩnh | 30–34s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh090 | My: “Chị vừa chuyển khoản tinh thần rồi đấy.” | My chỉ nhẹ vào ngực mình. | Cận vừa My, máy tĩnh | 34–38s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh100 | Báo: “Mai tinh thần chị tự đi mà hỗ trợ.” | Báo quay mặt khỏi bàn. | Cận ngang tầm mắt Báo, máy tĩnh | 38–42s | Ref Báo + bối cảnh/đạo cụ nhất quán |

Giữ phản ứng cuối khoảng 1 giây nếu take phù hợp, không mặc định gen thêm clip. Người nghe ở ngoài hình; hướng nhìn nối nhau. Các câu cãi được nói rất tỉnh, không gào hoặc nhấn mọi chữ.

## Continuity và khả năng thực hiện

Góc bàn làm việc; laptop đóng sau sh010, Báo ở dưới sàn bên chân bàn, không ngồi ghế hoặc gõ máy. Câu “chuyển khoản tinh thần” chỉ là lời đáp, không thêm hiệu ứng ngân hàng.

My: `02_characters/thao-my/approved/thao-my-face-front-v002.png` + `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`, Golden trưởng thành, lông vàng mật ong, không tay người hoặc đồ mặc. Trang phục và frame/bối cảnh cụ thể còn chờ duyệt; giữ một bộ trong tập. Tra frame có sẵn theo workflow trước khi đề xuất dựng ảnh mới.

## Giọng, hậu kỳ và trạng thái

My giữ native nữ miền Bắc nếu phù hợp; shot lệch giọng thì lồng clone ThaoMy. Theo bản repository vừa pull ngày 05/12, Báo đã có mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav` và transcript đi kèm từ ep019. Mẫu dùng cho clone zero-shot, chưa được khóa thành preset; đối chiếu README nhân vật và phương án lồng hiện hành khi sản xuất, không coi prompt native là khóa giọng.

Hard cut; không nhạc nền. Một SFX Freesound tại cú chốt cuối, chọn URL/license khi dựng; không chèn ở các miếng giữa. Remotion BasicCaptions boxed và SRT rời. Crop icon khi có trước lớp chữ. Chưa tạo prompt generation, frame, clip hoặc QC; cần Richard duyệt kịch bản và từng frame trước gen. Không chỉ định affiliate. Bản r01 giữ tại `prep/before-r02/script.md` để đối chiếu nội dung.
