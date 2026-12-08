# ep020 — Em Có Tên Rồi!

Trạng thái: kịch bản do Richard gửi 01/12/2026 (bản đề xuất Tập 02 trong mạch Golden), đã review và chốt nối tiếp `ep019-don-hang-bi-an` tại slot `ep020` (thay cho `ep019-chup-anh` đã xóa). Chốt 01/12 (Richard):
- Tên chính thức của chú chó Golden Retriever: **Báo** (thay cho tên `Ghost` cũ trong `02_characters/ghost/` và `ep025`).
- Trang phục & continuity: nối tiếp cùng buổi sáng `ep019`, Thảo My giữ **váy đỏ U&M Fashion (`aff-0010`, kiểu 1 cổ Peter Pan trắng)**.
- Thoại & Flow: tách **1 người nói / 1 shot Flow** — thoại off-screen của My ghép ở hậu kỳ; các shot của Báo (`sh020`, `sh040`, `sh050`) gen Veo để lấy khẩu hình, rồi **tắt hẳn tiếng Veo gốc và lồng hết bằng clone Báo** (chốt 03/12, xem mục Giọng nói Báo bên dưới).
- Hậu kỳ: **Remotion (`BasicCaptions`) + ffmpeg QC**, tuân thủ quy định âm thanh repo (Flow tắt nhạc nền; nhạc nền/SFX bổ sung nếu dùng chỉ làm ở hậu kỳ theo cấu hình `edit/manifest.yaml`).
- Chưa tạo frame, chưa tạo project Flow.

## Ý tưởng và tóm tắt nội dung

Ngay buổi sáng nhận thùng hàng bí ẩn ở `ep019`, Thảo My hào hứng tìm một cái tên dễ thương cho chú chó vừa xuất hiện. Tuy nhiên, Báo liên tục phản đối những cái tên kiểu đồ ăn vặt mà My đưa ra. Cuối cùng, Báo nghiêm túc tự giới thiệu tên thật của mình là **Báo** — và yêu cầu Thảo My ở nhà phải gọi mình là **"Sếp"**.

**Cơ chế hài:** đối lập giữa thái độ hào hứng "cưng cưng" của chủ và gương mặt bình thản, ngang nhiên, tự phong làm sếp của chú chó Golden.

## Khóa nhân vật và bối cảnh

### Thảo My (`sh010`, `sh030`; thoại off-screen hậu kỳ trước `sh020`, `sh050`)
- Mặt/tóc: `thao-my-face-front-v002.png`; body: `thao-my-body-front-v003-face-v002-review.png` (`02_characters/thao-my/approved/`).
- Trang phục: **váy đỏ U&M Fashion — `aff-0010`** (`https://s.shopee.vn/3g5bZHIBfJ`), kiểu (1) **cổ Peter Pan trắng, 2 nơ nhỏ, tay phồng ngắn, xếp ly midi** — ref `um-red-dress-01-white-collar-pleated.jpg`, nối tiếp buổi sáng `ep019`.
- Son đỏ + móng tự nhiên + nốt ruồi cằm trái giữ nguyên.
- Diễn xuất: ngồi trên sofa, góc Medium close-up nhìn hơi chếch xuống ngoài khung hình (tránh cúi gập mặt để giữ nhận diện khuôn mặt). `sh010` cười ấm áp rồi tắt nụ cười thành mặt đơ ở cuối shot (không há miệng cười quá to ở frame đầu); `sh030` hơi nhướng mày bất lực.

### Báo — Golden Retriever (`sh020`, `sh040`, `sh050`; voice-over `sh010` tail, `sh020`, `sh040`, `sh050`)
- Ref mặt đã chốt: `02_characters/ghost/approved/ghost-golden-front-v001.webp` (sha256 `f416ad786e81f54d813ef4294b2684f98cc1af8f299693270f5d4f1226a1e7d6`).
- Ngoại hình: Golden Retriever trưởng thành, bộ lông vàng mật ong, tai cụp tự nhiên, mắt nâu, hình thể chó thật, KHÔNG hoạt hình, KHÔNG mặc quần áo, KHÔNG có bàn tay/cơ thể người.
- Tính cách: thông minh, tự tin, mặt tỉnh bơ, thích cà khịa.
- **Giọng nói Báo:** nam trẻ miền Bắc, hơi trầm, nói bình thản như người trưởng thành. **Chốt 03/12 (Richard — "Lồng hết Báo bằng clone này"):** lồng hết 4 câu Báo bằng clone từ mẫu tập trước — `02_characters/ghost/source/bao-voice-sh050-netflix.wav` (3,10s, cắt từ ep019 sh050 take001 clip `6cdf1de2…`, "Chị ơi, nhà mình có Netflix không?", sha256 `5bc6df8d4dfc94d345bd93ab1217f1bf225f82de46eedda4cc2db352eddfe7a9`, VieNeu v3 Turbo trên Colab T4, zero-shot từ sample). Gen Veo sh020/sh040/sh050 để lấy khẩu hình rồi **tắt hẳn tiếng gốc, lồng clone word-aligned** như quy trình clone ThaoMy; câu tail `sh010` (`"Em phản đối."`) cũng lồng bằng clone Báo này ở hậu kỳ.

### Bối cảnh
- Phòng khách căn hộ hiện đại buổi sáng (ref nền trống `living-room-empty-v001.png` — sofa be + thảm, cùng căn hộ với `ep019`, KHÔNG cây thông/quà Noel), sofa be dài, thảm phòng khách.
- Không quay 2 nhân vật chung khung hình; không quay cảnh Báo đang trèo lên sofa (chỉ quay trạng thái đã nằm trên sofa).

## Storyboard (5 shot — target 27s; clip nguồn Flow ~8s cắt nhịp khi dựng)

> Flow web hiện xuất cố định ~8s/clip (`7.93s`–`8.00s`). Các hành động chính thiết kế gọn trong ~5s đầu để cắt nhịp thành phẩm ~27s mà không bị cụt động tác.

| Shot | Scene | Thoại hiển thị / hậu kỳ | Từ | Một hành động chính (Flow) | Góc máy | Nhịp dựng |
|---|---|---|---:|---|---|---|
| `sh010` | 01 Đặt tên | **My (on-screen):** "Từ nay chị gọi em là Bơ nhé!" *(8 từ)*<br>**Báo (VO clone Báo hậu kỳ cuối shot):** "Em phản đối." *(3 từ)* | 8 (+3 VO) | My ngồi sofa nhìn xuống hào hứng nói câu thoại, rồi tắt nụ cười sang mặt đơ | Medium close-up, máy tĩnh | 0–5s |
| `sh020` | 02 Không thích | **My (off-screen clone hậu kỳ đầu shot):** "Thế Bắp? Mochi?" *(3 từ)*<br>**Báo (clone Báo, mute Veo):** "Chị đang đặt tên hay lên thực đơn đấy?" *(9 từ)* | 3 + 9 | Báo nằm trên thảm duỗi 2 chân trước, nhẹ nhàng nghiêng đầu nói (khẩu hình Veo, lồng clone Báo hậu kỳ) | Close-up Báo, máy tĩnh | 5–11s |
| `sh030` | 03 Thế tên gì? | **My (on-screen):** "Thế em muốn chị gọi em là gì?" *(8 từ)* | 8 | My ngồi sofa nhìn Báo ngoài khung hình, hơi nhướng mày bất lực | Medium close-up My, máy tĩnh | 11–15s |
| `sh040` | 04 Giới thiệu | **Báo (clone Báo, mute Veo):** "Em tên Báo, nhưng ở nhà, chị cứ gọi em là sếp." *(12 từ)* | 12 | Báo ngồi ngay ngắn nghiêm túc trên thảm, hơi ngẩng cằm tự tin nói (khẩu hình Veo, lồng clone Báo hậu kỳ) | Close-up ngang tầm mắt, máy tĩnh | 15–21s |
| `sh050` | 05 Sếp mới | **My (off-screen clone hậu kỳ đầu shot):** "Sếp cái đầu em!" *(4 từ)*<br>**Báo (clone Báo, mute Veo):** "Thế nhân viên cho sếp xin bữa sáng." *(8 từ)* | 4 + 8 | Báo nằm chễm chệ trên sofa (điều khiển TV cạnh chân trước), chớp mắt bình thản nói (khẩu hình Veo, lồng clone Báo hậu kỳ) | Medium shot, máy tĩnh | 21–27s |

- **Hook 3 giây:** My hào hứng `"Từ nay chị gọi em là Bơ nhé!"` → khựng mặt khi Báo đáp `"Em phản đối."`
- **Câu chốt quotable:** `"Em tên Báo, nhưng ở nhà, chị cứ gọi em là sếp."` / `"Thế nhân viên cho sếp xin bữa sáng."`

## Nguyên tắc sản xuất Flow & Hậu kỳ (đã chốt 01/12)

- **Tách người nói theo shot:** `sh010` chỉ đưa câu của My vào prompt Flow (câu `"Em phản đối."` lồng clone Báo ở đuôi hậu kỳ); `sh020`, `sh040`, `sh050` gen Veo để lấy khẩu hình rồi tắt hẳn tiếng gốc, lồng clone Báo word-aligned ở hậu kỳ (chốt 03/12), còn thoại off-screen của My ở đầu `sh020`/`sh050` ghép bằng clone `ThaoMy` ở hậu kỳ.
- **Giữ nhận diện Thảo My:** `sh010` và `sh030` dùng giọng gốc Veo nếu đúng nữ miền Bắc, lệch giọng thì tắt tiếng gốc lồng clone `ThaoMy`.
- **Hậu kỳ & Phụ đề:** dựng qua **Remotion (`BasicCaptions`) + ffmpeg QC**, xuất kèm `.srt` UTF-8 riêng. Crop watermark Veo trước lớp phụ đề nếu có trên clip.
- **Âm thanh & Nhạc nền:** giữ luật Flow không tự sinh nhạc. Về bản dựng hậu kỳ: mặc định theo chuẩn series không nhạc nền + 1 SFX Freesound ở cú twist cuối (`sh050` + cắt đen); nếu Richard xác nhận muốn giữ riêng hiệu ứng nhạc nền vui ngắt nhịp ở `sh010` thì bổ sung ở hậu kỳ trong `edit/manifest.yaml`.
- **Affiliate:** váy đỏ `aff-0010` (`https://s.shopee.vn/3g5bZHIBfJ`). Link Shopee chỉ đặt dưới comment sau khi đăng, không để trong caption.

## Tài sản và prompt

- Nguồn tham chiếu lưu trong `input/references/` (5 file copy nguyên byte từ nguồn đã duyệt).
- Prompt ảnh (`sh010-image.txt`..`sh050-image.txt`) và prompt chuyển động (`sh010-motion.txt`..`sh050-motion.txt`) lưu trong `input/prompts/`, đã khai báo SHA-256 trong `episode.yaml`.
- Chưa tạo project Flow, chưa gen frame (`input/frames/`), chưa gen video (`generated/`).

## Caption Facebook (draft)

Tưởng nuôi thêm một chú chó.

Ai ngờ tuyển nhầm sếp về nhà. 🐶

#chuyennhathaomy #phimnganai #haiviet #GoldenRetriever #EmCoTenRoi
