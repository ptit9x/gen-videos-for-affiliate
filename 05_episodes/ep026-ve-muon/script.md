# ep026 — Về Muộn

Series: **Thảo My và chó Báo** · r02 · 05/12/2026. Bản phát triển theo yêu cầu Richard: hài hơn, cho phép dài hơn. **Nháp chờ duyệt**, giữ số tập đã xếp.

## Tình huống và nhịp hài

Báo chờ My thật, nhưng càng hỏi càng giống chị vừa về nhà gặp phụ huynh.

Mục tiêu dựng khoảng **41 giây** (cho phép co giãn theo diễn xuất). Mỗi lượt Flow nguồn khoảng 8 giây; các mốc dựng dưới đây là ước tính, chưa thử giọng. Giữ khoảng dừng trước câu chốt; không kéo đuôi mọi shot tới 8 giây.

## Storyboard

| Shot | Người nói / thoại nguyên văn | Một hành động chính | Góc máy | Nhịp dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My: “Chưa ngủ à? Chị bảo đừng đợi mà.” | My đặt túi xuống cạnh cửa. | Cận vừa My, máy tĩnh | 0–4s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh020 | Báo: “Mấy giờ rồi?” | Báo ngồi nhìn lên từ thảm cửa. | Cận ngang tầm mắt Báo, máy tĩnh | 4–8s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh030 | My: “Chị đi làm chứ có đi chơi đâu.” | My khoanh tay. | Cận vừa My, máy tĩnh | 8–12s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh040 | Báo: “Đi làm sao có mùi thịt nướng?” | Báo khẽ ngẩng mũi. | Cận ngang tầm mắt Báo, máy tĩnh | 12–16s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh050 | My: “Liên hoan công ty. Có ăn một tí.” | My tránh ánh mắt Báo. | Cận vừa My, máy tĩnh | 16–20s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh060 | Báo: “Một tí mà không mang về được tí nào?” | Báo nghiêng đầu. | Cận ngang tầm mắt Báo, máy tĩnh | 20–24s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh070 | My: “Em đợi chị hay đợi thịt?” | My cúi nhẹ về phía Báo ngoài hình. | Cận vừa My, máy tĩnh | 24–28s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh080 | Báo: “Đợi chị.” | Báo vẫy đuôi nhẹ. | Cận ngang tầm mắt Báo, máy tĩnh | 28–32s | Ref Báo + bối cảnh/đạo cụ nhất quán |
| sh090 | My: “Thế còn được. Thương em nhất.” | My mỉm cười. | Cận vừa My, máy tĩnh | 32–36s | Mặt/body My + bối cảnh/đạo cụ nhất quán |
| sh100 | Báo: “Thịt có tự mở cửa được đâu.” | Báo nhìn chiếc túi ngoài hình. | Cận ngang tầm mắt Báo, máy tĩnh | 36–40s | Ref Báo + bối cảnh/đạo cụ nhất quán |

Giữ phản ứng cuối khoảng 1 giây nếu take phù hợp, không mặc định gen thêm clip. Người nghe ở ngoài hình; hướng nhìn nối nhau. Các câu cãi được nói rất tỉnh, không gào hoặc nhấn mọi chữ.

## Continuity và khả năng thực hiện

Cửa căn hộ buổi tối; My đã ở phía trong cửa từ đầu, túi đặt cạnh chân sau sh010. Không có thịt hoặc cảnh ăn: mùi chỉ nằm trong lời thoại. Báo chờ chị có thật, nói “Đợi chị” mềm hơn các câu hỏi trước để cú chốt có độ lệch.

My: `02_characters/thao-my/approved/thao-my-face-front-v002.png` + `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`, Golden trưởng thành, lông vàng mật ong, không tay người hoặc đồ mặc. Trang phục và frame/bối cảnh cụ thể còn chờ duyệt; giữ một bộ trong tập. Tra frame có sẵn theo workflow trước khi đề xuất dựng ảnh mới.

## Giọng, hậu kỳ và trạng thái

My giữ native nữ miền Bắc nếu phù hợp; shot lệch giọng thì lồng clone ThaoMy. Theo bản repository vừa pull ngày 05/12, Báo đã có mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav` và transcript đi kèm từ ep019. Mẫu dùng cho clone zero-shot, chưa được khóa thành preset; đối chiếu README nhân vật và phương án lồng hiện hành khi sản xuất, không coi prompt native là khóa giọng.

Hard cut; không nhạc nền. Một SFX Freesound tại cú chốt cuối, chọn URL/license khi dựng; không chèn ở các miếng giữa. Remotion BasicCaptions boxed và SRT rời. Crop icon khi có trước lớp chữ. Chưa tạo prompt generation, frame, clip hoặc QC; cần Richard duyệt kịch bản và từng frame trước gen. Không chỉ định affiliate. Bản r01 giữ tại `prep/before-r02/script.md` để đối chiếu nội dung.
