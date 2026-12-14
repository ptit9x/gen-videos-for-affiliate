# ep037 — Người Một Tay

Bản sửa `r03` ngày 14/12/2026 (làm lại mở đầu 2 giây vào thẳng câu bắt thóp ghen tuông + thêm câu hỏi kết 2 vế kiểu bài ảnh + vá đường dẫn ảnh Thảo + giảm rủi ro lỗi tay/chó chạy trên Veo). Trạng thái: `draft` (đã đủ `episode.yaml` + 4 ref local + 12 prompt; chờ Richard duyệt kịch bản `r03` và frame trước khi gen).

**Title trên video (pill vàng #FFD400, 2s đầu + bìa):** "Tháo vòng cổ trong 2 giây"
**Caption đăng bài (1 dòng ngắn, luật 12/12):** "Bạn trai tháo vòng cổ mất đúng 2 giây, tra hỏi thì lòi ra kẻ cắn đứt. 🐶"

## Ý tưởng, mở đầu 2 giây và câu hỏi kết

Bỏ shot mở màn nhờ tháo vòng rề rà của `r02`: vào thẳng giây 0–2 khi sợi vòng cổ đã nằm trên tay, My quay phắt lại bắt thóp tốc độ "hai giây" của Thảo. Thảo UNO Reverse hỏi vặn lại ai tháo chậm, My buột miệng "ở nhà toàn bị cắn đứt mất móc" đẩy Thảo lên đỉnh ghen tuông trước khi lật ra thủ phạm là chó Báo ngồi cạnh sofa (đổi từ cảnh chó chạy vào khung 2 người sang ngồi sẵn cạnh sofa để Veo không lỗi giải phẫu).
- **Hook 2 giây đầu (`sh010`):** *"Mới chạm hai giây đã tháo xong vòng cổ, anh tháo cho mấy chục cô rồi hả?"*
- **Câu hỏi kết 2 vế (`sh060` + hộp chữ 3s cuối):** *"Người yêu tháo vòng cổ quá điêu luyện — bạn khen khéo tay hay tra hỏi tới cùng?"*
- **Gợi ý kích share (comment ghim):** *"Tag người yêu vào kiểm tra xem tháo dây chuyền mất mấy giây."*

## Khóa nhân vật và bối cảnh

- **Thảo My (`sh010`, `sh030`, `sh050`, `sh060`):** `input/references/thao-my-face-front-v002.png` + `input/references/thao-my-body-front-v003-face-v002-review.png`; áo hai dây màu kem, tóc xõa, son đỏ, móng tự nhiên, nốt ruồi cằm trái.
- **Thảo (`sh020`, `sh040`):** `input/references/thao-front-temp-v001.jpg` (đã copy chuẩn từ `05_episodes/ep018-no-800-trieu/input/references/thao-front-temp-v001.jpg`, sửa đường dẫn `ep021` cũ bị gãy); sơ mi linen trắng mở cổ.
- **Chó Báo (`sh050`, `sh060`):** `input/references/ghost-golden-front-v001.webp` (debut từ `ep019-don-hang-bi-an`, đặt tên Báo ở `ep020-em-co-ten-roi`).
- **Bối cảnh:** Phòng khách căn hộ hiện đại buổi tối, đèn vàng ấm, sofa be dài.

## Storyboard (`r03` — 6 shot, mục tiêu dựng ~34–38s)

| Shot | Người nói | Thoại nguyên văn (1 câu ≤17 từ) | Từ | Một hành động chính | Góc máy | Ghi chú |
|---|---|---|---|---|---|---|
| sh010 | Thảo My | "Mới chạm hai giây đã tháo xong vòng cổ, anh tháo cho mấy chục cô rồi hả?" | 17 | Cầm sợi vòng vừa tháo xong, quay ngoắt lại nhướng mày tra hỏi | Cận vừa sofa | **Hook 2s** ("Mới chạm hai giây") + né lỗi Veo quay cảnh mở móc nhỏ |
| sh020 | Thảo | "Thế bình thường ai tháo chậm cho em, một tay tháo vòng một tay vuốt tóc?" | 16 | Nheo mắt nghiêng người hỏi dồn ngược lại | Cận vừa Thảo | UNO Reverse |
| sh030 | Thảo My | "Làm gì có ai, ở nhà toàn bị cắn đứt mất móc thôi." | 13 | Xua tay chối phắt, buột miệng giải thích | Cận vừa My | Gài mồi hiểu nhầm |
| sh040 | Thảo | "Cái gì cơ, thằng nào dám cắn vòng cổ của em?" | 11 | Mở to mắt sốc nặng, ghen căng đét | Cận vừa Thảo | Đỉnh cao trào ghen |
| sh050 | Thảo My | "Là Báo đó, thủ phạm ngồi ngay kia kìa!" | 9 | Chỉ tay sang chó Báo ngồi vẫy đuôi cạnh sofa | Cận vừa My + Báo | **Twist + SFX duy nhất** |
| sh060 | Thảo My | "Người yêu tháo vòng cổ quá điêu luyện — bạn khen khéo tay hay tra hỏi tới cùng?" | 16 | Nhìn thẳng máy quay, khoanh tay hỏi khán giả; Báo nằm cạnh | Cận vừa My nhìn máy | Câu hỏi 2 vế + hộp chữ ~3s cuối |

## Hậu kỳ

- Giữ native Veo cho Thảo (nam miền Bắc) và My (nữ miền Bắc); shot My lệch giọng thì lồng clone `ThaoMy`.
- Title pill vàng `#FFD400` 2s đầu + bìa; BasicCaptions boxed + `.srt` rời; hộp câu hỏi ~3s cuối; 1 SFX tại `sh050`. Không affiliate. Trình từng frame cho Richard duyệt trước gen (luật 26/11).
