# ep018 — Nợ 800 Triệu

Revision r04 — Richard chốt bản thoại trong chat ngày 2026-12-01. Bản r03 lưu tại `prep/before-r04/`.

Trạng thái sản xuất (cập nhật 2026-12-03): ĐÃ GEN XONG toàn bộ shot (sh010/sh020/sh050 bằng Google Flow Veo 3.1 Lite trên project ULTRA; sh030+sh040 bằng Kling; sh060 phản ứng bằng Flow ngày 03/12) và ĐÃ DỰNG XONG master v7 (26.40 giây, 1080×1920, 30 fps). ĐÃ LÊN LỊCH ĐĂNG 19:00 03/12/2026: Facebook Reel Page "Chuyện Nhà Thảo My" đã xác minh lịch hẹn; TikTok đang lên lịch tại thời điểm ghi. Chi tiết trong `work-log.md` và `edit/manifest.yaml`.

## Ý tưởng

My hỏi cưới sau một tuần quen nhau. Thảo đòi tìm hiểu kỹ, nhưng vừa nghe khoản tám trăm triệu chia đôi đã đòi cưới ngay Chủ nhật. My tỉnh bơ tiết lộ đó là khoản ngân hàng đang đòi. Chỉ chuyển thể tới cú chốt nợ; không lấy phần con cái của reel nguồn. Nguồn giữ tại `input/references/source-reel-hoang-hieu-cuoi-sau-mot-tuan.mp4`.

## Nhân vật, trang phục và bối cảnh

- My: mặt/tóc `02_characters/thao-my/approved/thao-my-face-front-v002.png`; body `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Áo dài Thanh Nghi hồng đậm, quần hồng nhạt đã chốt 21/11; tóc xõa, son đỏ, móng tự nhiên.
- Thảo: nhân vật khác Nam ep008 theo ý đồ Richard; nguồn `input/references/thao-front-temp-v001.jpg`. Sơ mi linen trắng tạm theo nguồn, chưa có duyệt frame mới.
- Quán cà phê sân vườn, bàn tròn gỗ, hai ly nước đá, hoa giấy hồng. Frame/bối cảnh cụ thể chờ duyệt. Hai góc đối diện giữ trục nhìn, vị trí bàn và ly.

## Storyboard

Thời lượng bản dựng chốt: 26.40 giây (master v7; các shot cắt theo thoại thật, không dùng đủ 8 giây nguồn).

| Shot | Người nói | Thoại nguyên văn | Hành động chính | Góc máy | Dự kiến dựng |
|---|---|---|---|---|---|
| sh010 | My | “Bao giờ anh cưới em?” | Chống cằm hỏi nũng nịu | Cận vừa, cùng trục đối thoại | 4s |
| sh020 | Thảo | “Mới quen một tuần! Cưới xin phải tìm hiểu kỹ chứ.” | Ngồi dè chừng, lắc đầu | Cận vừa, cùng trục đối thoại | 6s |
| sh030 | My | “Em có khoản tám trăm triệu. Cưới xong, mỗi đứa một nửa.” | Bình thản đưa ra lời đề nghị | Cận vừa, cùng trục đối thoại | 7s |
| sh040 | Thảo | “Anh tìm hiểu kỹ rồi. Chủ nhật này cưới luôn!” | Nghiêng người tới, đổi giọng chắc nịch | Cận vừa, cùng trục đối thoại | 5s |
| sh050 | My | “Thế anh lo bốn trăm nhé. Cuối tháng ngân hàng đòi rồi.” | Nói tỉnh bơ, hết câu mới nhấp nước (đuôi nhấp nước đã cắt bớt theo lệnh Richard 03/12) | Cận vừa, cùng trục đối thoại | 6.6s |
| sh060 | Thảo | — (không thoại) | Đứng hình ngạc nhiên: mắt mở to, mày nhướ, miệng hơi há, im lặng | Cận vừa, cùng trục đối thoại | 1.5s |

Sau cú chốt cắt sang Thảo đứng hình ở sh060 (đã gen 03/12, lấy đoạn raw 3.75–5.25s, tiếng thay bằng im lặng). Tiêu đề đăng: “Mới quen một tuần đã đòi cưới”; đã lên lịch đăng 19:00 03/12/2026 (Facebook đã xác minh; TikTok đang lên lịch tại thời điểm ghi).

## Thử Seedance

Dùng Dreamina web chính chủ theo yêu cầu mới, không mặc định cấu hình/giá Veo. Ưu tiên thử đoạn sh030 → sh040 để kiểm tra đổi lượt thoại/phản ứng nếu cấu hình phù hợp. Model, thời lượng gen và chi phí thực tế ghi trong `input/prompts/dreamina-test-plan.md` sau khi kiểm tra UI. Frame phải gửi Richard duyệt trước video. Không có affiliate.

## Âm thanh và hậu kỳ

Quyết định âm thanh cuối (master v7): sh010 tắt tiếng Veo, lồng clone ThaoMy (VieNeu clone-B, `ThaoMy-TikTok-7708358466150108423`); sh020 lồng clone giọng nam lấy từ đoạn Kling sh040 (donor 6.50–9.35s, đăng ký trong phiên là `Thao-ep021-Kling`); đoạn Kling sh030+sh040 giữ native (còn dính piano nhẹ — mục còn mở, hướng cũ tắt tiếng lồng lại để hoãn); sh050 giữ native; sh060 im lặng. Hard cut toàn bộ; không nhạc nền. SFX tiếng cười do Richard chọn: "small group laugh" của tim.kahn (freesound 30045, CC-BY 4.0 — đăng phải ghi credit), đặt sau sh040 (17.50–18.70s) và tại shot phản ứng sh060 (24.85–26.40s). Crop watermark 657×1168 tại (54,38) cho đoạn Kling, sh020, sh050, sh060; badge "AI" góc trên trái ở các đoạn đầu còn (mục còn mở). Phụ đề burn-in boxed kiểu Remotion BasicCaptions (style tái tạo faithful) + SRT rời.
