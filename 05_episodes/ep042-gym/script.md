# ep042 — Gym

Bản sửa r03 ngày 2026-12-01: nâng cấp thoại cho mặn mòi hơn, bỏ chữ "client" nửa Tây nửa ta ở sh040 sang câu chốt chuyển khoản tiền buổi PT cực đời, đồng thời sửa cờ vàng ở r02 (gộp mỗi shot đúng **1 câu trọn ý**, 14–16 từ/shot). Draft chờ review, chưa duyệt gen. Bốn shot khoảng 8 giây, 32 giây nguồn trước trim; dọc 9:16.

## Ý tưởng và twist

Hẹn ăn tối. Anh chàng gym bro tự ý gọi hai phần ức gà luộc với bốn lòng trắng trứng không gia vị, My xin gọi bát phở bò tái lăn thì bị ép tối về chạy bù một tiếng. **Twist:** "Thôi anh gửi số tài khoản đi, em chuyển tiền buổi PT rồi về ăn phở!"

**Trend khai thác:** Gym bro / PT date — meme toàn cầu, thuật ngữ PT, mỡ xấu, chạy bù rất quen thuộc với Gen Z Việt Nam.

## Tình huống

Hẹn ăn tối tại quán ăn / nhà hàng. Tuấn tự ý gọi ức gà và lòng trắng trứng cho cả hai. My muốn gọi phở bò tái lăn, Tuấn nghiêm túc tính toán bắt tối nay chạy bù một tiếng. My đặt menu xuống, rút điện thoại xin số tài khoản để trả tiền "buổi PT" rồi về ăn phở. Không lời dẫn, không nhìn camera kể chuyện.

## Nhân vật, trang phục và nguồn

- Thảo My: mặt/tóc `thao-my-face-front-v002.png`, body `thao-my-body-front-v003-face-v002-review.png` trong `02_characters/thao-my/approved/`.
- Trang phục theo tập, chưa chốt. Son đỏ + móng tự nhiên.
- Tuấn: ảnh casting đã duyệt (`02_characters/tuan/approved/tuan-front-casting-20261118-v001.png`) hoặc quay lưng áo ôm sát.
- Quán ăn / nhà hàng. Ảnh ứng viên: `03_locations/date-cafe/`. Location chưa duyệt.

## Storyboard (r03 — 4 shot × 8s = 32s)

Mỗi shot một người nói, đúng 1 câu trọn ý, quay đơn và cắt qua lại; người nghe ngoài khung.

| Shot | Người nói | Thoại tiếng Việt | Số tiếng | Một hành động chính | Góc máy | Thời lượng nguồn |
|---|---|---|---|---|---|---|
| sh010 | Tuấn | Hai phần ức gà luộc, bốn lòng trắng trứng, không gia vị nhé em. | 14 | Gọi món cho cả hai, giọng PT quyết đoán | Cận vừa Tuấn, nhìn My ngoài khung | 8s |
| sh020 | Thảo My | Mình đi hẹn hò mà anh, cho em gọi bát phở bò tái lăn nhé! | 15 | Giơ menu, mắt thèm thuồng hỏi nhẹ | Cận vừa My, nhìn Tuấn ngoài khung | 8s |
| sh030 | Tuấn | Tái lăn nhiều mỡ xấu lắm, ăn xong tối nay em chạy bù một tiếng nhé. | 16 | Lấy điện thoại ra bấm lịch tập, nghiêm túc | Cận vừa Tuấn, nghiêm túc | 8s |
| sh040 | Thảo My | Thôi anh gửi số tài khoản đi, em chuyển tiền buổi PT rồi về ăn phở! | 16 | Đặt menu xuống, rút điện thoại nhìn thẳng Tuấn | Cận vừa My, deadpan, giữ mặt 2s cuối | 8s |

Tuấn gọi đồ với giọng huấn luyện viên nghiêm túc, không diễn ác — anh ta thật sự tin mình đang lo cho sức khỏe My. My nhẹ nhàng ở sh020, đến sh040 mới tỉnh bơ rút điện thoại. Trim phần chờ thừa khi dựng.

**Câu chốt quotable:** "Thôi anh gửi số tài khoản đi, em chuyển tiền buổi PT rồi về ăn phở!"

**Hook 3 giây:** "Hai phần ức gà luộc, bốn lòng trắng trứng, không gia vị nhé em."

## Sản xuất và âm thanh

Prompt và thoại đồng bộ trong `episode.yaml` (revision 2). My dùng hướng giọng nữ miền Bắc; giữ native nếu đúng, sai thì tắt native và lồng clone ThaoMy. Tuấn dùng hướng giọng nam miền Bắc; giữ native Veo, không lồng giọng ThaoMy vào Tuấn.

Hard cut, phụ đề Remotion BasicCaptions boxed và SRT. Một SFX Freesound tại cú chốt cuối, chọn nguồn/license khi hậu kỳ; không nhạc nền. Chưa có frame/take, chưa gen hoặc render.

## Lịch sử

- r01: monologue Thảo My tường thuật, giữ tại `prep/before-dialogue-r02/`.
- r02 (2026-11-18): sửa thành đối thoại trực tiếp Thảo My ↔ Tuấn; đổi số ep013 → ep030 ngày 2026-11-25.
- r03 (2026-12-01): sửa cờ vàng (gộp mỗi shot đúng 1 câu), đẩy độ ám ảnh PT của Tuấn ("bốn lòng trắng trứng, không gia vị", "chạy bù một tiếng"), đổi câu chốt "client" thành "chuyển tiền buổi PT rồi về ăn phở!".
