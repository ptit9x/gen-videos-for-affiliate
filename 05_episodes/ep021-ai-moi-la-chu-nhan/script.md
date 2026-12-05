# ep021 — Ai Mới Là Chủ Nhà?

Trạng thái: bản nháp chuyển thể 02/12/2026 từ kịch bản Tập 03 (mạch Golden/Báo) do Richard gửi, nối tiếp `ep019-em-co-ten-roi` tại slot `ep020` (thay cho `ep020-nice-guy` đã xóa). Đã áp dụng sẵn các quy tắc đã chốt:
- Tên chó chuẩn series: **Báo** (chỉnh `"Golden, dịch ra..."` → **`"Báo, dịch ra cho chị ngồi!"`** ở `sh010`).
- Tách **1 người nói / 1 shot Flow**: `sh010`, `sh030`, `sh050` của Báo để **Veo tự sinh native voice** (theo quyết 02/12, Muse chốt giọng Báo sau); câu off-screen của My ở `sh010` tạo bằng clone `ThaoMy` ghép riêng khi dựng.
- Hậu kỳ: **Remotion (`BasicCaptions`) + ffmpeg QC**, không dùng CapCut làm quy trình mặc định; Flow tắt nhạc nền.
- **Điểm chờ chốt trước khi gen frame:** (1) duyệt kịch bản (`script_approved`) và chọn bộ đồ mặc nhà buổi tối cho Thảo My trong `wardrobe.md`, (2) xác nhận có chèn thêm tiếng TV nhỏ / nhạc nền buồn hài ở hậu kỳ hay đi theo chuẩn im lặng + 1 SFX cuối.

## Ý tưởng và tóm tắt nội dung

Sau một ngày mệt mỏi, Thảo My muốn nằm trên sofa xem TV. Tuy nhiên, Báo đã nằm chiếm toàn bộ chiếc sofa và còn hỏi ngược lại xem cô có đặt chỗ trước không. My nhắc lại đây là nhà của ai, nhưng Báo tỉnh bơ đáp: sofa đã có mùi của mình rồi. Cuối cùng My bất lực ngồi bệt xuống thảm tự trách hôm trước không nên mở thùng (`ep018`), còn Báo nhắm mắt chốt hạ: *"Không đổi trả đâu chị. Em đọc kỹ điều khoản rồi."*

**Cơ chế hài:** leo thang bất lực của chủ nhà + callback kép về tờ giấy `"Không hỗ trợ đổi trả"` trong `ep018-don-hang-bi-an`.

## Khóa nhân vật và bối cảnh

### Thảo My (`sh020`, `sh040`; thoại off-screen hậu kỳ ở `sh010`)
- Mặt/tóc: `thao-my-face-front-v002.png`; body: `thao-my-body-front-v003-face-v002-review.png` (`02_characters/thao-my/approved/`).
- Trang phục: **chờ chốt** đồ mặc nhà buổi tối trong `wardrobe.md` (tạm để mô tả áo thun mặc nhà màu kem đơn giản trong prompt ảnh; có thể đổi sang áo thun hồng pastel `aff-0004` nếu muốn cài affiliate).
- Son đỏ + móng tự nhiên + nốt ruồi cằm trái giữ nguyên.
- Diễn xuất: `sh020` đứng cạnh sofa khoanh tay hơi nhướng mày; `sh040` ngồi trên thảm tựa lưng cạnh sofa, giữ ánh mắt hướng ngang/hơi ngước (không cúi gục đầu để tránh lệch nhận diện mặt).

### Báo — Golden Retriever (`sh010`, `sh030`, `sh050`)
- Ref mặt đã chốt: `02_characters/ghost/approved/ghost-golden-front-v001.webp` (sha256 `f416ad786e81f54d813ef4294b2684f98cc1af8f299693270f5d4f1226a1e7d6`).
- Ngoại hình: Golden Retriever trưởng thành, lông vàng mật ong, tai cụp tự nhiên, mắt nâu, hình thể chó thật, KHÔNG hoạt hình, KHÔNG mặc quần áo, KHÔNG có bàn tay/cơ thể người.
- **Giọng nói Báo:** nam trẻ miền Bắc, hơi trầm, nói tỉnh bơ. **Chốt 02/12 (Richard):** để **Veo tự sinh native voice** khi gen Flow (`sh010`, `sh030`, `sh050`); Richard đang tìm nguồn giọng cố định và để Muse chốt sau (nếu take Veo không đạt thì fallback voice-over hậu kỳ).

### Bối cảnh
- Phòng khách căn hộ hiện đại vào **buổi tối**, ánh sáng đèn phòng ấm áp (`aff0009-01-post.jpg` làm neo bố cục sofa be dài, thảm phòng khách).
- Giữ nhất quán vị trí gối tựa đầu và điều khiển TV cạnh Báo trên sofa qua `sh010` / `sh030` / `sh050`.
- Không quay 2 nhân vật chung khung hình; không quay cảnh Báo di chuyển khỏi sofa hay My ngồi xuống sàn (dùng jump cut).

## Storyboard (5 shot — target 25s; clip nguồn Flow ~8s cắt nhịp khi dựng)

| Shot | Scene | Thoại hiển thị / hậu kỳ | Từ | Một hành động chính (Flow) | Góc máy | Nhịp dựng |
|---|---|---|---:|---|---|---|
| `sh010` | 01 Sofa hết chỗ | **My (off-screen clone hậu kỳ đầu shot):** "Báo, dịch ra cho chị ngồi!" *(6 từ)*<br>**Báo (Veo native):** "Chị có đặt chỗ trước không?" *(6 từ)* | 6 + 6 | Báo nằm dài chiếm sofa (gối cạnh đầu, điều khiển TV bên cạnh), chậm rãi mở mắt và nói (Veo native voice) | Medium-wide, máy tĩnh | 0–5s |
| `sh020` | 02 Nhắc nhở | **My (on-screen):** "Em nhớ đây là nhà của ai không?" *(9 từ)* | 9 | My đứng cạnh sofa, khoanh tay trước ngực, hơi nhướng mày | Medium close-up My, máy tĩnh | 5–9s |
| `sh030` | 03 Lập luận của Báo | **Báo (Veo native):** "Nhà của chị." *(ngừng 1 nhịp)* "Nhưng sofa có mùi của em rồi." *(10 từ)* | 10 | Báo vẫn nằm trên sofa tựa gối, nhẹ nhàng nghiêng đầu bình thản nói (Veo native voice) | Close-up Báo, máy tĩnh | 9–15s |
| `sh040` | 04 Chủ nhà bất lực | **My (on-screen):** "Biết thế hôm trước không mở cái thùng." *(9 từ)* | 9 | My ngồi trên thảm dưới sàn tựa lưng cạnh sofa, thở dài bất lực (không có Báo trong khung) | Medium shot My, máy tĩnh | 15–20s |
| `sh050` | 05 CSKH | **Báo (Veo native):** "Không đổi trả đâu chị." *(ngừng 1 nhịp)* "Em đọc kỹ điều khoản rồi." *(11 từ)* | 11 | Báo nằm thoải mái lim dim trên sofa, từ từ nhắm mắt ngây thơ nói (Veo native voice) → cắt đen | Close-up Báo, máy tĩnh | 20–25s |

- **Hook 3 giây:** Báo nằm chiếm hết sofa + My quát off-screen `"Báo, dịch ra cho chị ngồi!"` → Báo mở mắt hỏi `"Chị có đặt chỗ trước không?"`
- **Câu chốt quotable:** `"Không đổi trả đâu chị. Em đọc kỹ điều khoản rồi."`

## Tài sản và prompt

- Nguồn tham chiếu copy vào `input/references/` (4 file: mặt/body Thảo My, ref Báo, ref phòng khách `aff0009-01-post.jpg`).
- Prompt ảnh (`sh010-image.txt`..`sh050-image.txt`) và prompt chuyển động (`sh010-motion.txt`..`sh050-motion.txt`) lưu trong `input/prompts/`, đã khai báo SHA-256 trong `episode.yaml`.
- Chưa chốt đồ mặc nhà buổi tối, chưa tạo project Flow, chưa gen frame (`input/frames/`) hay video (`generated/`).

## Caption Facebook (draft)

Nhà mình mua.
Sofa mình chọn.
Tiền mình trả.

Cuối cùng mình ngồi dưới đất. 🙂

#chuyennhathaomy #phimnganai #haiviet #GoldenRetriever #AiMoiLaChuNha
