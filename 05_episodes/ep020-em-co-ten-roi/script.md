# ep020 — Em Có Tên Rồi!

Trạng thái: kịch bản do Richard gửi 01/12/2026 (bản đề xuất Tập 02 trong mạch Golden), đã review và chốt nối tiếp `ep018-don-hang-bi-an` tại slot `ep019` (thay cho `ep019-chup-anh` đã xóa). Chốt 01/12 (Richard):
- Tên chính thức của chú chó Golden Retriever: **Báo** (thay cho tên `Ghost` cũ trong `02_characters/ghost/` và `ep027`).
- Trang phục & continuity: nối tiếp cùng buổi sáng `ep018`, Thảo My giữ **váy đỏ U&M Fashion (`aff-0010`, kiểu 1 cổ Peter Pan trắng)**.
- Thoại & Flow: tách **1 người nói / 1 shot Flow** — thoại off-screen của My ghép ở hậu kỳ; các shot của Báo (`sh020`, `sh040`, `sh050`) để **Veo tự sinh native voice** (theo quyết 02/12, Muse chốt giọng Báo sau).
- Hậu kỳ: **Remotion (`BasicCaptions`) + ffmpeg QC**, tuân thủ quy định âm thanh repo (Flow tắt nhạc nền; nhạc nền/SFX bổ sung nếu dùng chỉ làm ở hậu kỳ theo cấu hình `edit/manifest.yaml`).
- Chưa tạo frame, chưa tạo project Flow.

## Ý tưởng và tóm tắt nội dung

Ngay buổi sáng nhận thùng hàng bí ẩn ở `ep018`, Thảo My hào hứng tìm một cái tên dễ thương cho chú chó vừa xuất hiện. Tuy nhiên, Báo liên tục phản đối những cái tên kiểu đồ ăn vặt mà My đưa ra. Cuối cùng, Báo nghiêm túc tự giới thiệu tên thật của mình là **Báo** — và yêu cầu Thảo My ở nhà phải gọi mình là **"Sếp"**.

**Cơ chế hài:** đối lập giữa thái độ hào hứng "cưng cưng" của chủ và gương mặt bình thản, ngang nhiên, tự phong làm sếp của chú chó Golden.

## Khóa nhân vật và bối cảnh

### Thảo My (`sh010`, `sh030`; thoại off-screen hậu kỳ trước `sh020`, `sh050`)
- Mặt/tóc: `thao-my-face-front-v002.png`; body: `thao-my-body-front-v003-face-v002-review.png` (`02_characters/thao-my/approved/`).
- Trang phục: **váy đỏ U&M Fashion — `aff-0010`** (`https://s.shopee.vn/3g5bZHIBfJ`), kiểu (1) **cổ Peter Pan trắng, 2 nơ nhỏ, tay phồng ngắn, xếp ly midi** — ref `um-red-dress-01-white-collar-pleated.jpg`, nối tiếp buổi sáng `ep018`.
- Son đỏ + móng tự nhiên + nốt ruồi cằm trái giữ nguyên.
- Diễn xuất: ngồi trên sofa, góc Medium close-up nhìn hơi chếch xuống ngoài khung hình (tránh cúi gập mặt để giữ nhận diện khuôn mặt). `sh010` cười ấm áp rồi tắt nụ cười thành mặt đơ ở cuối shot (không há miệng cười quá to ở frame đầu); `sh030` hơi nhướng mày bất lực.

### Báo — Golden Retriever (`sh020`, `sh040`, `sh050`; voice-over `sh010` tail, `sh020`, `sh040`, `sh050`)
- Ref mặt đã chốt: `02_characters/ghost/approved/ghost-golden-front-v001.webp` (sha256 `f416ad786e81f54d813ef4294b2684f98cc1af8f299693270f5d4f1226a1e7d6`).
- Ngoại hình: Golden Retriever trưởng thành, bộ lông vàng mật ong, tai cụp tự nhiên, mắt nâu, hình thể chó thật, KHÔNG hoạt hình, KHÔNG mặc quần áo, KHÔNG có bàn tay/cơ thể người.
- Tính cách: thông minh, tự tin, mặt tỉnh bơ, thích cà khịa.
- **Giọng nói Báo:** nam trẻ miền Bắc, hơi trầm, nói bình thản như người trưởng thành. **Chốt 02/12 (Richard):** để **Veo tự sinh native voice** cho các shot của Báo (`sh020`, `sh040`, `sh050`); Richard đang tìm nguồn giọng cố định và để Muse chốt sau (nếu take Veo không đạt thì fallback voice-over hậu kỳ). Riêng câu tail `sh010` (`"Em phản đối."`) ghép ở hậu kỳ để giữ 1 người nói / 1 shot Flow.

### Bối cảnh
- Phòng khách căn hộ hiện đại buổi sáng (`aff0009-01-post.jpg` — đồng bộ cùng bối cảnh `ep018`), sofa be dài, thảm phòng khách.
- Không quay 2 nhân vật chung khung hình; không quay cảnh Báo trèo lên sofa.

## Storyboard (5 shot — target 27s; clip nguồn Flow ~8s cắt nhịp khi dựng)

> Flow web hiện xuất cố định ~8s/clip (`7.93s`–`8.00s`). Các hành động chính thiết kế gọn trong ~5s đầu để cắt nhịp thành phẩm ~27s mà không bị cụt động tác.

| Shot | Scene | Thoại hiển thị / hậu kỳ | Từ | Một hành động chính (Flow) | Góc máy | Nhịp dựng |
|---|---|---|---:|---|---|---|
| `sh010` | 01 Đặt tên | **My (on-screen):** "Từ nay chị gọi em là Bơ nhé!" *(9 từ)*<br>**Báo (VO hậu kỳ cuối shot):** "Em phản đối." *(3 từ)* | 9 (+3 VO) | My ngồi sofa nhìn xuống hào hứng nói câu thoại, rồi tắt nụ cười sang mặt đơ | Medium close-up, máy tĩnh | 0–5s |
| `sh020` | 02 Không thích | **My (off-screen clone hậu kỳ đầu shot):** "Thế Bắp? Mochi?" *(3 từ)*<br>**Báo (Veo native):** "Chị đang đặt tên hay lên thực đơn đấy?" *(10 từ)* | 3 + 10 | Báo nằm trên thảm duỗi 2 chân trước, nhẹ nhàng nghiêng đầu nói (Veo native voice) | Close-up Báo, máy tĩnh | 5–10s |
| `sh030` | 03 Thế tên gì? | **My (on-screen):** "Thế em muốn chị gọi em là gì?" *(9 từ)* | 9 | My ngồi sofa nhìn Báo ngoài khung hình, hơi nhướng mày bất lực | Medium close-up My, máy tĩnh | 10–15s |
| `sh040` | 04 Giới thiệu | **Báo (Veo native):** "Em tên Báo." *(ngừng 1 nhịp)* "Nhưng ở nhà, chị cứ gọi em là sếp." *(13 từ)* | 13 | Báo ngồi ngay ngắn nghiêm túc trên thảm, hơi ngẩng cằm tự tin nói (Veo native voice) | Close-up ngang tầm mắt, máy tĩnh | 15–21s |
| `sh050` | 05 Sếp mới | **My (off-screen clone hậu kỳ đầu shot):** "Sếp cái đầu em!" *(4 từ)*<br>**Báo (Veo native):** "Thế nhân viên cho sếp xin bữa sáng." *(9 từ)* | 4 + 9 | Báo nằm chễm chệ trên sofa (điều khiển TV cạnh chân trước), chớp mắt bình thản nói (Veo native voice) | Medium shot, máy tĩnh | 21–27s |

- **Hook 3 giây:** My hào hứng `"Từ nay chị gọi em là Bơ nhé!"` → khựng mặt khi Báo đáp `"Em phản đối."`
- **Câu chốt quotable:** `"Em tên Báo. Nhưng ở nhà, chị cứ gọi em là sếp."` / `"Thế nhân viên cho sếp xin bữa sáng."`

## Nguyên tắc sản xuất Flow & Hậu kỳ (đã chốt 01/12)

- **Tách người nói theo shot:** `sh010` chỉ đưa câu của My vào prompt Flow (câu `"Em phản đối."` ở đuôi ghép hậu kỳ); `sh020`, `sh040`, `sh050` để Veo gen native voice cho Báo (Muse chốt giọng cố định sau), còn thoại off-screen của My ở đầu `sh020`/`sh050` ghép bằng clone `ThaoMy` ở hậu kỳ.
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
