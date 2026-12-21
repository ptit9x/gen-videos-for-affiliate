# ep040 — Gym

Bản sửa `r05` ngày 17/12/2026 (sửa thoại `sh040` cho khớp bối cảnh quán ăn: kịch bản chưa hề thiết lập "buổi tập" phải trả tiền nên câu "chuyển tiền buổi tập" bị hụt logic — đổi thành đòi gọi thêm bát phở và tính tiền cả bàn rồi bỏ đi, vẫn giữ beat twist tỉnh bơ + SFX). Bản trước: `r04` 14/12/2026 (làm lại mở đầu 2 giây đẩy thẳng xung đột hẹn hò bắt ăn ức gà/chê dáng + thêm `sh050` câu hỏi kết 2 vế kiểu bài ảnh + đồng bộ trang phục đã chốt ở `wardrobe.md` và bỏ từ viết tắt tiếng Anh "PT"). Trạng thái: `draft` (đã đủ `episode.yaml` rev 5 + 4 ref local + 10 prompt; chờ Richard duyệt `r05` và frame trước khi gen).

**Title trên video (pill vàng #FFD400, 2s đầu + bìa):** "Đi hẹn hò bắt ăn ức gà"
**Caption đăng bài (1 dòng ngắn, luật 12/12):** "Đi hẹn hò tự gọi ức gà luộc, đòi ăn phở thì bắt chạy bù 2 tiếng. 🐶"

## Ý tưởng, mở đầu 2 giây và câu hỏi kết

- **Hook 2 giây đầu (`sh010`):** Thay câu đọc thực đơn chung chung của `r03` bằng xung đột hẹn hò kiểm soát ăn uống/chê dáng ngay cụm từ đầu: *"Đi hẹn hò anh gọi sẵn ức gà luộc rồi, bụng em ăn phở sao siết được dáng."*
- **Twist (`sh040`):** *"Thôi anh ăn ức gà một mình đi, em gọi thêm bát phở rồi tính tiền cả bàn!"* (r05 17/12: thay câu "chuyển tiền buổi tập" bị hụt logic — bối cảnh chưa thiết lập buổi tập trả tiền; giữ sạch lời thoại không chữ viết tắt tiếng Anh cho Veo/TTS).
- **Câu hỏi kết 2 vế (`sh050` + hộp chữ 3s cuối):** *"Đi hẹn hò bị cấm ăn món mình thích — bạn chiều theo hay về đi ăn phở?"*
- **Gợi ý kích share (comment ghim):** *"Tag đứa bạn nghiện phòng tập vào xem nó đi tán gái có thế này không."*

## Nhân vật, trang phục và bối cảnh

- **Thảo My (`sh020`, `sh040`, `sh050`):** `input/references/thao-my-face-front-v002.png` + `input/references/thao-my-body-front-v003-face-v002-review.png`; bộ thể thao đã chốt trong `wardrobe.md` ngày 02/12 (`input/references/couple-08-side.jpg`: áo bra thể thao trắng + áo khoác gió xám + short đen, tóc đuôi ngựa cao); son đỏ, móng tự nhiên, nốt ruồi cằm trái.
- **Tuấn (`sh010`, `sh030`):** `input/references/tuan-front-casting-20261118-v001.png`; áo thun đen ôm sát.
- **Bối cảnh:** Bàn ăn hai người tại quán ăn / nhà hàng buổi tối (`03_locations/date-cafe/` làm ứng viên khi dựng frame). Quay góc đơn cắt qua lại.

## Storyboard (`r04` — 5 shot, mục tiêu dựng ~30–34s)

| Shot | Người nói | Thoại nguyên văn (1 câu ≤18 từ) | Từ | Một hành động chính | Góc máy | Ghi chú |
|---|---|---|---|---|---|---|
| sh010 | Tuấn | "Đi hẹn hò anh gọi sẵn ức gà luộc rồi, bụng em ăn phở sao siết được dáng." | 18 | Gấp menu quyết đoán, chê dáng tỉnh bơ | Cận vừa Tuấn | **Hook 2s** ("Đi hẹn hò anh gọi sẵn ức gà") |
| sh020 | Thảo My | "Mình đi ăn tối mà anh, cho em gọi một bát phở bò tái lăn nhé!" | 16 | Cầm menu hỏi nhẹ nhàng | Cận vừa My | Giữ nhịp lịch sự trước khi lật |
| sh030 | Tuấn | "Tái lăn nhiều mỡ xấu lắm, ăn xong tối nay em chạy bộ bù hai tiếng nhé." | 17 | Bấm điện thoại tính lịch chạy bù nghiêm túc | Cận vừa Tuấn | Đẩy độ vô duyên lên đỉnh |
| sh040 | Thảo My | "Thôi anh ăn ức gà một mình đi, em gọi thêm bát phở rồi tính tiền cả bàn!" | 17 | Đặt menu xuống, giơ tay gọi phục vụ, nhìn thẳng Tuấn tỉnh bơ | Cận vừa My | **Twist + SFX duy nhất** |
| sh050 | Thảo My | "Đi hẹn hò bị cấm ăn món mình thích — bạn chiều theo hay về đi ăn phở?" | 16 | Quay nhìn thẳng máy quay, khoanh tay hỏi khán giả | Cận vừa My nhìn máy | Câu hỏi 2 vế + hộp chữ ~3s cuối |

## Hậu kỳ

- Tuấn giữ native nam miền Bắc; My giữ native nữ miền Bắc, lệch thì lồng clone `ThaoMy`.
- Title pill vàng `#FFD400` 2s đầu + bìa; BasicCaptions boxed + `.srt` rời; hộp câu hỏi ~3s cuối; 1 SFX tại `sh040`. Không affiliate. Trình frame cho Richard duyệt trước gen (luật 26/11).
