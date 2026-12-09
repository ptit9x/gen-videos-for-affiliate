# ep032 — Chơi Trốn Tìm

Series: **Thảo My và chó Báo** · r02 · 05/12/2026. Bản phát triển theo yêu cầu Richard: hài hơn, cho phép dài hơn. **Nháp chờ duyệt**, giữ số tập đã xếp.

## Tình huống và nhịp hài

Báo trốn hở đuôi nhưng cãi; My thắng bằng cách thông báo đồ ăn, không cần đi tìm.

Mục tiêu dựng khoảng **46 giây** (cho phép co giãn theo diễn xuất). Mỗi lượt Flow nguồn khoảng 8 giây; các mốc dựng dưới đây là ước tính, chưa thử giọng. Giữ khoảng dừng trước câu chốt; không kéo đuôi mọi shot tới 8 giây.

## Storyboard

| Shot | Người nói / thoại nguyên văn | Một hành động chính | Góc máy | Nhịp dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My: “Chơi trốn tìm nhé. Chị đếm, em trốn.” | My che mắt. | Cận vừa My, máy tĩnh | 0–4s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh020 | Báo: “Không được nhìn trộm.” | Báo nằm cạnh rèm. | Cận ngang tầm mắt Báo, máy tĩnh | 4–8s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh030 | My: “Xong chưa?” | My hạ tay khỏi mắt. | Cận vừa My, máy tĩnh | 8–12s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh040 | Báo: “Rồi. Đố chị tìm được.” | Báo giấu đầu sau rèm, đuôi còn lộ. | Cận ngang tầm mắt Báo, máy tĩnh | 12–16s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh050 | My: “Cái đuôi em dài gần nửa phòng kìa.” | My chỉ xuống ngoài hình. | Cận vừa My, máy tĩnh | 16–20s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh060 | Báo: “Chị tìm Báo hay tìm đuôi?” | Báo ló mũi bên rèm. | Cận ngang tầm mắt Báo, máy tĩnh | 20–24s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh070 | My: “Ừ nhỉ. Không thấy Báo đâu thật.” | My khoanh tay. | Cận vừa My, máy tĩnh | 24–28s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh080 | My: “Thôi, bánh của Báo chị cất vậy.” | My giơ gói bánh thưởng. | Cận vừa My, máy tĩnh | 28–32s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh090 | Báo: “Đây!” | Báo bước ra bên rèm. | Cận ngang tầm mắt Báo, máy tĩnh | 32–36s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh100 | My: “Tìm thấy rồi nhé. Chị thắng.” | My mỉm cười. | Cận vừa My, máy tĩnh | 36–40s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh110 | Báo: “Chị có tìm em đâu. Chị mở bán vé tự thú.” | Báo nhìn gói bánh. | Cận ngang tầm mắt Báo, máy tĩnh | 40–45s | Ref Báo + bối cảnh/đạo cụ nhất quán |

Giữ phản ứng cuối khoảng 1 giây nếu take phù hợp, không mặc định gen thêm clip. Người nghe ở ngoài hình; hướng nhìn nối nhau. Các câu cãi được nói rất tỉnh, không gào hoặc nhấn mọi chữ.

## Continuity và khả năng thực hiện

Rèm không quấn hoặc phủ kín chó; dựng frame có đầu khuất sau mép rèm và đuôi lộ rõ. sh040 giữ góc đủ rộng cho khán giả thấy đuôi. sh090 chỉ một bước ra từ mép rèm, có thể cắt thẳng sang Báo đã lộ nếu chuyển động không ổn.

My: `02_characters/thao-my/approved/thao-my-face-front-v002.png` + `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`, Golden trưởng thành, lông vàng mật ong, không tay người hoặc đồ mặc. Trang phục và frame/bối cảnh cụ thể còn chờ duyệt; giữ một bộ trong tập. Tra frame có sẵn theo workflow trước khi đề xuất dựng ảnh mới.

## Giọng, hậu kỳ và trạng thái

My giữ native nữ miền Bắc nếu phù hợp; shot lệch giọng thì lồng clone ThaoMy. Theo bản repository vừa pull ngày 05/12, Báo đã có mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav` và transcript đi kèm từ ep019. Mẫu dùng cho clone zero-shot, chưa được khóa thành preset; đối chiếu README nhân vật và phương án lồng hiện hành khi sản xuất, không coi prompt native là khóa giọng.

Hard cut; không nhạc nền. Một SFX Freesound tại cú chốt cuối, chọn URL/license khi dựng; không chèn ở các miếng giữa. Remotion BasicCaptions boxed và SRT rời. Crop icon khi có trước lớp chữ. Chưa tạo prompt generation, frame, clip hoặc QC; cần Richard duyệt kịch bản và từng frame trước gen. Không chỉ định affiliate. Bản r01 giữ tại `prep/before-r02/script.md` để đối chiếu nội dung.
