# ep030 — Ảnh Tự Nhiên

Series: **Thảo My và chó Báo** · r02 · 05/12/2026. Bản phát triển theo yêu cầu Richard: hài hơn, cho phép dài hơn. **Nháp chờ duyệt**, giữ số tập đã xếp.

## Tình huống và nhịp hài

Ảnh không công thì mặt lạnh; có bánh lập tức chuyên nghiệp, đến lượt My lại đòi xóa ảnh.

Mục tiêu dựng khoảng **42 giây** (cho phép co giãn theo diễn xuất). Mỗi lượt Flow nguồn khoảng 8 giây; các mốc dựng dưới đây là ước tính, chưa thử giọng. Giữ khoảng dừng trước câu chốt; không kéo đuôi mọi shot tới 8 giây.

## Storyboard

| Shot | Người nói / thoại nguyên văn | Một hành động chính | Góc máy | Nhịp dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My: “Báo, nhìn máy ảnh. Cười cái nào.” | My giơ điện thoại. | Cận vừa My, máy tĩnh | 0–4s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh020 | Báo: “Em không có tâm trạng.” | Báo nhìn sang bên. | Cận ngang tầm mắt Báo, máy tĩnh | 4–8s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh030 | My: “Một ảnh đẹp, một miếng bánh.” | My giơ bánh thưởng cạnh điện thoại. | Cận vừa My, máy tĩnh | 8–12s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh040 | Báo: “Chụp bên trái. Bên này em ăn ảnh.” | Báo nghiêng đầu sang trái. | Cận ngang tầm mắt Báo, máy tĩnh | 12–16s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh050 | My: “Ủa, tâm trạng về nhanh thế?” | My hạ điện thoại một chút. | Cận vừa My, máy tĩnh | 16–20s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh060 | Báo: “Có kinh phí thì có cảm hứng.” | Báo nhìn thẳng ống kính. | Cận ngang tầm mắt Báo, máy tĩnh | 20–24s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh070 | My: “Đẹp rồi! Chị đăng cái này.” | My xem ảnh trên điện thoại. | Cận vừa My, máy tĩnh | 24–28s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh080 | Báo: “Chị có trong ảnh không?” | Báo ngước nhìn. | Cận ngang tầm mắt Báo, máy tĩnh | 28–32s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh090 | My: “Có. Mỗi tội chị nhắm mắt.” | My nheo mắt nhìn màn hình. | Cận vừa My, máy tĩnh | 32–36s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh100 | Báo: “Cắt chị ra. Đừng làm hỏng công sức của em.” | Báo nghiêng đầu giữ dáng. | Cận ngang tầm mắt Báo, máy tĩnh | 36–41s | Ref Báo + bối cảnh/đạo cụ nhất quán |

Giữ phản ứng cuối khoảng 1 giây nếu take phù hợp, không mặc định gen thêm clip. Người nghe ở ngoài hình; hướng nhìn nối nhau. Các câu cãi được nói rất tỉnh, không gào hoặc nhấn mọi chữ.

## Continuity và khả năng thực hiện

Điện thoại và bánh thưởng có sẵn trong tay ở frame cần dùng. Màn hình quay khỏi máy quay, không cần tạo ảnh selfie hoặc chữ giả. Giữ góc trái của Báo nhất quán sau sh040; vẻ chuyên nghiệp tự phong là miếng diễn.

My: `02_characters/thao-my/approved/thao-my-face-front-v002.png` + `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`, Golden trưởng thành, lông vàng mật ong, không tay người hoặc đồ mặc. Trang phục và frame/bối cảnh cụ thể còn chờ duyệt; giữ một bộ trong tập. Tra frame có sẵn theo workflow trước khi đề xuất dựng ảnh mới.

## Giọng, hậu kỳ và trạng thái

My giữ native nữ miền Bắc nếu phù hợp; shot lệch giọng thì lồng clone ThaoMy. Theo bản repository vừa pull ngày 05/12, Báo đã có mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav` và transcript đi kèm từ ep019. Mẫu dùng cho clone zero-shot, chưa được khóa thành preset; đối chiếu README nhân vật và phương án lồng hiện hành khi sản xuất, không coi prompt native là khóa giọng.

Hard cut; không nhạc nền. Một SFX Freesound tại cú chốt cuối, chọn URL/license khi dựng; không chèn ở các miếng giữa. Remotion BasicCaptions boxed và SRT rời. Crop icon khi có trước lớp chữ. Chưa tạo prompt generation, frame, clip hoặc QC; cần Richard duyệt kịch bản và từng frame trước gen. Không chỉ định affiliate. Bản r01 giữ tại `prep/before-r02/script.md` để đối chiếu nội dung.
