# ep021 — Ai Mới Là Chủ Nhà?

Trạng thái: **script_approved — Richard duyệt kịch bản 04/12 18:54.** Bản chuyển thể 02/12/2026 từ kịch bản Tập 03 (mạch Golden/Báo) do Richard gửi, nối tiếp `ep020-em-co-ten-roi` (đổi số 03/12 thành ep021). Review 06:30 03/12 verdict CẦN SỬA; sửa xong 7 lỗi ngày 04/12 theo quyết Richard (xem dưới). Đã áp dụng sẵn các quy tắc đã chốt:
- Tên chó chuẩn series: **Báo** (chỉnh `"Golden, dịch ra..."` → **`"Báo, dịch ra cho chị ngồi!"`** ở `sh010`).
- Tách **1 người nói / 1 shot Flow**: `sh010`, `sh030`, `sh050` của Báo gen Veo lấy khẩu hình rồi **tắt hẳn tiếng gốc, lồng clone Báo** (mẫu `bao-voice-sh050-netflix.wav`, CHỐT 04/12); câu off-screen của My ở `sh010` tạo bằng clone `ThaoMy` ghép riêng khi dựng.
- Hậu kỳ: **Remotion (`BasicCaptions`) + ffmpeg QC**, không dùng CapCut làm quy trình mặc định; Flow tắt nhạc nền.
- **CHỐT 04/12 (Richard):** (1) tái dùng nguyên frame ep19/ep20 khi dùng được, không gen mới/upload lại; trang phục My lấy váy ep20 (váy len đỏ đô + cardigan); (2) Báo lồng clone; (3) chấp nhận gen lại frame khi cần. **21:34 Richard: 'thôi chấp nhận vậy, lồng tiếng hết nhé' — mặt My chấp nhận như hiện tại (không gen lại), lồng HẾT 6 câu bằng clone (3 Báo + 3 My gồm off-screen sh010), tắt hẳn tiếng Veo gốc cả 5 shot.** Âm thanh hậu kỳ giữ chuẩn series im lặng + 1 SFX cuối (Laugh Track 1). **Còn chờ:** Richard duyệt ảnh 3 frame gen mới (sh020/sh030/sh040) TRƯỚC khi gen clip (luật 26/11).

## Ý tưởng và tóm tắt nội dung

Cùng ngày với ep019/ep020, Thảo My muốn nằm trên sofa xem TV. Tuy nhiên, Báo đã nằm chiếm toàn bộ chiếc sofa và còn hỏi ngược lại xem cô có đặt chỗ trước không. My nhắc lại đây là nhà của ai, nhưng Báo tỉnh bơ đáp: sofa đã có mùi của mình rồi. Cuối cùng My bất lực ngồi bệt xuống thảm tự trách hôm trước không nên mở thùng (`ep018`), còn Báo nhắm mắt chốt hạ: *"Không đổi trả đâu chị. Em đọc kỹ điều khoản rồi."*

**Cơ chế hài:** leo thang bất lực của chủ nhà + callback kép về tờ giấy `"Không hỗ trợ đổi trả"` trong `ep018-don-hang-bi-an`.

## Khóa nhân vật và bối cảnh

### Thảo My (`sh020`, `sh040`; thoại off-screen hậu kỳ ở `sh010`)
- Mặt/tóc: `thao-my-face-front-v002.png`; body: `thao-my-body-front-v003-face-v002-review.png` (`02_characters/thao-my/approved/`).
- Trang phục: **CHỐT 04/12 (Richard): váy len đỏ đô + cardigan** (bộ ep20, ảnh EP016 `ep016-v002-copy5-mirror.png` làm ref toàn thân; `aff0009-01-post.jpg` giữ trong references chỉ làm ref trang phục). Bỏ phương án áo thun kem mặc nhà + áo hồng pastel `aff-0004` đã đề xuất trước đó.
- Son đỏ + móng tự nhiên + nốt ruồi cằm trái giữ nguyên.
- Diễn xuất: `sh020` đứng cạnh sofa khoanh tay hơi nhướng mày; `sh040` ngồi trên thảm tựa lưng cạnh sofa, giữ ánh mắt hướng ngang/hơi ngước (không cúi gục đầu để tránh lệch nhận diện mặt).

### Báo — Golden Retriever (`sh010`, `sh030`, `sh050`)
- Ref mặt đã chốt: `02_characters/ghost/approved/ghost-golden-front-v001.webp` (sha256 `f416ad786e81f54d813ef4294b2684f98cc1af8f299693270f5d4f1226a1e7d6`).
- Ngoại hình: Golden Retriever trưởng thành, lông vàng mật ong, tai cụp tự nhiên, mắt nâu, hình thể chó thật, KHÔNG hoạt hình, KHÔNG mặc quần áo, KHÔNG có bàn tay/cơ thể người.
- **Giọng nói Báo:** nam trẻ miền Bắc, hơi trầm, nói tỉnh bơ. **CHỐT 04/12 (Richard): lồng clone** — gen Veo lấy khẩu hình rồi tắt hẳn tiếng gốc, lồng clone Báo (mẫu `02_characters/ghost/source/bao-voice-sh050-netflix.wav`, như ep020) cho đồng nhất cả 3 shot (`sh010`, `sh030`, `sh050`).

### Bối cảnh
- Phòng khách căn hộ hiện đại, **ánh sáng ban ngày** nối tiếp ep020 cùng ngày (`living-room-empty-v001.png` làm neo bố cục sofa be dài, thảm phòng khách; frame tái dùng đều là ánh sáng ban ngày nên bỏ mốc buổi tối trong kịch bản cũ).
- Giữ nhất quán vị trí gối tựa đầu và điều khiển TV cạnh Báo trên sofa qua `sh010` / `sh030` / `sh050`.
- Không quay 2 nhân vật chung khung hình; không quay cảnh Báo di chuyển khỏi sofa hay My ngồi xuống sàn (dùng jump cut).

## Storyboard (5 shot — target 25s; clip nguồn Flow ~8s cắt nhịp khi dựng)

| Shot | Scene | Thoại hiển thị / hậu kỳ | Từ | Một hành động chính (Flow) | Góc máy | Nhịp dựng |
|---|---|---|---:|---|---|---|
| `sh010` | 01 Sofa hết chỗ | **My (off-screen clone hậu kỳ đầu shot):** "Báo, dịch ra cho chị ngồi!" *(6 từ)*<br>**Báo (lồng clone hậu kỳ):** "Chị có đặt chỗ trước không?" *(6 từ)* | 6 + 6 | Báo nằm dài chiếm sofa (gối cạnh đầu, điều khiển TV bên cạnh), chậm rãi mở mắt và nói (Veo native voice) | Medium-wide, máy tĩnh | 0–5s |
| `sh020` | 02 Nhắc nhở | **My (on-screen):** "Em nhớ đây là nhà của ai không?" *(8 từ)* | 8 | My đứng cạnh sofa, khoanh tay trước ngực, hơi nhướng mày | Medium close-up My, máy tĩnh | 5–9s |
| `sh030` | 03 Lập luận của Báo | **Báo (lồng clone hậu kỳ):** "Nhà của chị, nhưng sofa có mùi của em rồi." *(10 từ)* | 10 | Báo vẫn nằm trên sofa tựa gối, nhẹ nhàng nghiêng đầu bình thản nói (Veo native voice) | Close-up Báo, máy tĩnh | 9–15s |
| `sh040` | 04 Chủ nhà bất lực | **My (on-screen):** "Biết thế hôm trước không mở cái thùng." *(8 từ)* | 8 | My ngồi trên thảm dưới sàn tựa lưng cạnh sofa, thở dài bất lực, thùng carton rỗng ở góc khung (không có Báo trong khung) | Medium shot My, máy tĩnh | 15–20s |
| `sh050` | 05 CSKH | **Báo (lồng clone hậu kỳ):** "Không đổi trả đâu chị, em đọc kỹ điều khoản rồi." *(11 từ)* | 11 | Báo nằm thoải mái lim dim trên sofa, từ từ nhắm mắt ngây thơ nói (Veo native voice) → cắt đen | Close-up Báo, máy tĩnh | 20–25s |

- **Hook 3 giây:** Báo nằm chiếm hết sofa + My quát off-screen `"Báo, dịch ra cho chị ngồi!"` → Báo mở mắt hỏi `"Chị có đặt chỗ trước không?"`
- **Câu chốt quotable:** `"Không đổi trả đâu chị. Em đọc kỹ điều khoản rồi."`

## Tài sản và prompt

- Nguồn tham chiếu copy vào `input/references/` (6 file: mặt Thảo My v002, ref váy len đỏ đô toàn thân `ep016-v002-copy5-mirror.png`, ref Báo, ref phòng khách trống `living-room-empty-v001.png`; `aff0009-01-post.jpg` giữ lại chỉ làm ref trang phục).
- Prompt ảnh (`sh010-image.txt`..`sh050-image.txt`) và prompt chuyển động (`sh010-motion.txt`..`sh050-motion.txt`) lưu trong `input/prompts/`, đã khai báo SHA-256 trong `episode.yaml`.
- Frame tái dùng (đã duyệt ở tập gốc + Richard gật tái dùng 04/12): sh010 ← ep019 sh050, sh050 ← ep020 sh050 — đã có trong Flow, lấy lại qua picker "Chọn dự án", không upload lại. Frame gen mới: sh020 (My đứng khoanh tay), sh030 (close-up Báo trên sofa), sh040 (My ngồi thảm + thùng) — chưa làm, trình Richard duyệt ảnh TRƯỚC khi gen clip. Chưa tạo project Flow, chưa gen clip (`generated/`).

## Caption Facebook (draft)

Nhà mình mua.
Sofa mình chọn.
Tiền mình trả.

Cuối cùng mình ngồi dưới đất. 🙂

#chuyennhathaomy #phimnganai #haiviet #GoldenRetriever #AiMoiLaChuNha
