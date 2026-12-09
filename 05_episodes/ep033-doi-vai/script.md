# ep033 — Đổi Vai

Series: **Thảo My và chó Báo** · r02 · 05/12/2026. Bản phát triển theo yêu cầu Richard: hài hơn, cho phép dài hơn. **Nháp chờ duyệt**, giữ số tập đã xếp.

## Tình huống và nhịp hài

My thử sống như Báo, giao việc kiếm tiền cho Báo; nó tìm cách đổi vai lại, chị giữ vai.

Mục tiêu dựng khoảng **49 giây** (cho phép co giãn theo diễn xuất). Mỗi lượt Flow nguồn khoảng 8 giây; các mốc dựng dưới đây là ước tính, chưa thử giọng. Giữ khoảng dừng trước câu chốt; không kéo đuôi mọi shot tới 8 giây.

## Storyboard

| Shot | Người nói / thoại nguyên văn | Một hành động chính | Góc máy | Nhịp dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My: “Hôm nay đổi vai. Em làm chị, chị làm em.” | My ngồi xuống thảm. | Cận vừa My, máy tĩnh | 0–5s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh020 | Báo: “Được. Nằm xuống, ngoan nào.” | Báo ngồi thẳng trước sofa. | Cận ngang tầm mắt Báo, máy tĩnh | 5–9s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh030 | My: “Chị muốn ăn xong ngủ, dậy lại ăn.” | My tựa lưng vào sofa. | Cận vừa My, máy tĩnh | 9–13s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh040 | Báo: “Nhập vai nhanh đấy.” | Báo nghiêng đầu. | Cận ngang tầm mắt Báo, máy tĩnh | 13–17s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh050 | My: “Còn em đi làm, đóng tiền nhà với mua hạt.” | My chỉ chiếc laptop đã đóng. | Cận vừa My, máy tĩnh | 17–22s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh060 | Báo: “Khoan. Vai chị có nhiều việc thế à?” | Báo nhìn về bàn. | Cận ngang tầm mắt Báo, máy tĩnh | 22–26s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh070 | My: “Ừ. Tháng sau còn lịch tắm, chải lông cho chị.” | My duỗi hai tay thoải mái. | Cận vừa My, máy tĩnh | 26–31s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh080 | Báo: “Thôi đổi lại. Em thấy chị làm chị hợp hơn.” | Báo cúi đầu. | Cận ngang tầm mắt Báo, máy tĩnh | 31–36s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh090 | My: “Không. Chị đang nhập vai. Đừng làm phiền.” | My nhắm mắt. | Cận vừa My, máy tĩnh | 36–40s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh100 | Báo: “Chị dậy đi. Em đói.” | Báo ngước nhìn. | Cận ngang tầm mắt Báo, máy tĩnh | 40–44s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh110 | My: “Gâu.” | My vẫn nhắm mắt, cười nhẹ. | Cận vừa My, máy tĩnh | 44–48s | Mặt/body My + bối cảnh/đạo cụ nhất quán |

Giữ phản ứng cuối khoảng 1 giây nếu take phù hợp, không mặc định gen thêm clip. Người nghe ở ngoài hình; hướng nhìn nối nhau. Các câu cãi được nói rất tỉnh, không gào hoặc nhấn mọi chữ.

## Continuity và khả năng thực hiện

My ngồi tựa sofa trên thảm, không bò hoặc hóa trang làm chó; Báo giữ hình thể chó thật dưới sàn. Không đổi nhận diện hoặc thêm đồ mặc cho Báo. Câu “Gâu” cuối do My nói khẽ như cố tình không hiểu tiếng người, không biến thành tiếng sủa thật.

My: `02_characters/thao-my/approved/thao-my-face-front-v002.png` + `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`, Golden trưởng thành, lông vàng mật ong, không tay người hoặc đồ mặc. Trang phục và frame/bối cảnh cụ thể còn chờ duyệt; giữ một bộ trong tập. Tra frame có sẵn theo workflow trước khi đề xuất dựng ảnh mới.

## Giọng, hậu kỳ và trạng thái

My giữ native nữ miền Bắc nếu phù hợp; shot lệch giọng thì lồng clone ThaoMy. Theo bản repository vừa pull ngày 05/12, Báo đã có mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav` và transcript đi kèm từ ep019. Mẫu dùng cho clone zero-shot, chưa được khóa thành preset; đối chiếu README nhân vật và phương án lồng hiện hành khi sản xuất, không coi prompt native là khóa giọng.

Hard cut; không nhạc nền. Một SFX Freesound tại cú chốt cuối, chọn URL/license khi dựng; không chèn ở các miếng giữa. Remotion BasicCaptions boxed và SRT rời. Crop icon khi có trước lớp chữ. Chưa tạo prompt generation, frame, clip hoặc QC; cần Richard duyệt kịch bản và từng frame trước gen. Không chỉ định affiliate. Bản r01 giữ tại `prep/before-r02/script.md` để đối chiếu nội dung.
