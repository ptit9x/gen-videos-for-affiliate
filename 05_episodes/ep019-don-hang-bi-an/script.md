# ep019 — Đơn Hàng Bí Ẩn

Trạng thái: kịch bản do Richard gửi 30/11/2026 (bản đầy đủ, kèm phân tích so sánh
"Đơn hàng bí ẩn" vs "Vị khách không mời"), đã lưu vào repo. Chiếm slot ep018
trống sau khi xóa ep018 cũ 'Cắm Điện Thoại' (commit `2db16d5`, 30/11).
6 frame đã duyệt hết 30/11 (sh015 v2). Review 06:30 1/12 verdict CẦN SỬA;
Richard duyệt hết 1/12 — sửa hồ sơ theo review (bỏ câu My ở sh050, sửa số
từ, viết motion prompt, sửa manifest giọng), gen sh010 09:35 1/12. **1/12
(Richard): sh010 VỀ LẠI KỊCH BẢN CŨ — không mặt ThaoMy ở shot này nữa**
(mặt không giống qua 2 take video + 3 frame v1/v2/v3): sh010 về lại thùng
ở cửa, My chỉ thoại off-screen; sh015 gộp vào sh010 rồi bỏ. Còn 5 shot.

## Ý tưởng và twist

Một buổi sáng, Thảo My nhận được một thùng hàng mà cô không hề đặt. Bên trong
là một chú Golden Retriever cùng tờ giấy ghi "Bảo hành trọn đời — Không hỗ trợ
đổi trả". Trong lúc My vẫn hoang mang, Golden đã nằm chễm chệ trên sofa như
nhà của mình. Bất ngờ nhất: chú chó này biết nói tiếng người.

**Châm ngôn sản xuất của tập này (Richard):** "Kịch bản phi lý, hình ảnh chân
thực, chuyển động đơn giản."

**Cơ chế hài:** kể chuyện bằng bố cục hình ảnh + âm thanh + cắt cảnh, không phụ
thuộc vào diễn xuất phức tạp. Hook = thùng carton động đậy; leo thang = tiếng
hắt xì → Golden lộ diện → tờ giấy "không đổi trả"; chốt = Golden hỏi "nhà
mình có Netflix không?" rồi cắt đen.

**Vì sao chọn kịch bản này để giới thiệu Golden (phân tích của Richard,
30/11):** so với "Vị khách không mời", "Đơn hàng bí ẩn" ít tương tác người–chó
hơn, không bắt Golden đi bằng hai chân, chỉ cần đồng bộ khẩu hình 1–2 câu
(thực tế: 1 câu, lồng voice-over hậu kỳ nên không cần khớp môi), ít tương tác
với đồ vật, bối cảnh nhất quán dễ hơn, dùng ảnh tĩnh làm frame đầu rất tốt.
Độ phù hợp với Flow ước tính 9/10 (so với 6,5/10 của "Vị khách không mời").
Tính cách ngang nhiên, thích cà khịa của Golden trong "Vị khách không mời"
được giữ lại để phát triển các tập sau, không làm khó Flow ở tập mở màn.

## Khóa nhân vật và bối cảnh

### Thảo My (lên hình sh020; ngoài khung hình sh010, sh030, sh040, sh050)
- Mặt/tóc: `thao-my-face-front-v002.png`; body:
  `thao-my-body-front-v003-face-v002-review.png`. Nguồn tại
  `02_characters/thao-my/approved/`.
- Trang phục: **váy đỏ U&M Fashion — aff-0010
  https://s.shopee.vn/3g5bZHIBfJ (CHỐT 30/11: giữ aff-0010 cho tập này)**.
  **CHỐT kiểu 30/11 (Richard — "lấy luôn kiểu cổ trắng ấy"): kiểu (1) cổ
  Peter Pan trắng, 2 nơ nhỏ, tay phồng ngắn, xếp ly midi** — ref
  `um-red-dress-01-white-collar-pleated.jpg`. Kiểu (2) bodycon và (3) nơ to
  không chọn. Xem `wardrobe.md`. Link chưa xác minh đích/giá (Shopee chặn
  login).
- Son đỏ + móng tự nhiên (quy tắc QC 19/11: ghi rõ trong mọi image prompt,
  kiểm tra từng frame).
- Diễn xuất: chỉ lên hình ở sh020 (ngồi cạnh thùng quan sát, giật mình vì
  tiếng hắt xì); các shot còn lại chỉ thoại ngoài khung hình (sh010: thoại
  off-screen, không người trong khung). Đúng nguyên tắc "hạn chế My và
  Golden cùng khung hình" — My và Golden không chung khung hình trong tập
  này.

### Golden / Ghost (sh030, sh050)
- Golden Retriever trưởng thành, lông vàng mật ong, tai cụp tự nhiên, mắt nâu,
  chân thực như chó ngoài đời, KHÔNG hoạt hình, KHÔNG mặc quần áo trong tập
  đầu tiên.
- Ref mặt đã chốt: `02_characters/ghost/approved/ghost-golden-front-v001.webp`
  (1600×1600, sha256
  `f416ad786e81f54d813ef4294b2684f98cc1af8f299693270f5d4f1226a1e7d6`).
- **"Golden" là GIỐNG chó (Golden Retriever), KHÔNG phải tên — Richard đính
  chính 30/11.** Trong tập này chó chưa có tên, chỉ gọi theo giống. **Tập đặt
  tên đã chốt tại `ep019-em-co-ten-roi` (01/12/2026):** chú chó tự chốt tên
  **Báo** (thay cho tên cũ `Ghost` trong `ep027`). Các tập tiếp theo theo định
  hướng của Richard: Tập 02 (`ep019`) đặt tên cho thành viên mới, Tập 03 ai mới
  là chủ nhà, Tập 04 bữa sáng do Báo chuẩn bị, Tập 05 Báo học mua hàng online,
  Tập 06 Báo đòi đi làm, Tập 07 Báo nhận tháng lương đầu tiên.
- **Debut dời:** Golden debut ở ep018 này, KHÔNG còn debut ở ep027 sh060 như
  hồ sơ cũ ghi. Đã sửa `02_characters/ghost/README.md` + ghi chú ở ep027
  (script.md, wardrobe.md) cho khớp.
- Tính cách: thông minh, tự tin, bình thản, hơi ngang nhiên, thích hưởng thụ,
  có suy nghĩ và giao tiếp như con người.
- **Giọng nói Golden:** nam trẻ, miền Bắc, hơi trầm, tỉnh bơ, tốc độ vừa
  phải, KHÔNG giọng hoạt hình/trẻ con. **CHỐT 30/11 (Richard): cứ để Veo tự
  sinh giọng cho câu Golden ở sh050, xem như nào** — ghi thoại vào prompt
  clip sh050, không lồng voice-over trước. Nếu giọng Veo dở (sai giới tính /
  sai miền / không ra tiếng) thì fallback lồng voice-over/TTS ở hậu kỳ. KHÔNG
  cần Golden chuyển động miệng.

### Bối cảnh
- Căn nhà của Thảo My vào buổi sáng: trước cửa nhà (sh010) + phòng khách
  (sh020–sh050), sofa be dài.
- Location: phòng khách căn hộ — có trong `03_locations/` (phòng khách căn hộ
  50 m²). Lưu ý: frame phòng khách ep016 có cây thông Noel + quà; tập này
  không nhắc Noel — khi làm frame quyết dùng phòng khách có cây thông hay
  không, tránh lạc bối cảnh.

## Storyboard (5 shot — 27s; về lại kịch bản gốc 5 scene sau khi bỏ cảnh mở cửa 1/12)

Kịch bản gốc chia 5 scene 4/4/6/4/7s = 25s. **SỬA 30/11 (Richard — My ít
lên hình): thêm cảnh My mở cửa ở sh010, thùng động đậy tách thành sh015
riêng.** **VỀ LẠI KỊCH BẢN CŨ 1/12 (Richard): mặt My không giống qua 2 take
video + 3 frame (v1/v2/v3) nên bỏ hẳn cảnh mở cửa** — sh010 về lại thùng ở
cửa, My chỉ thoại off-screen; sh015 gộp vào sh010 rồi bỏ. Tổng 5 shot,
4 clip video + 1 ảnh tĩnh, master đích 27s (vẫn trong chuẩn series
25–40s). Bìa lấy sh020 (My ngồi cạnh thùng) thay vì sh010.
Veo 3.1 Lite/ Fast/ Quality ở chế độ Text-to-Video và Frames-to-Video (first
/ first+last) hỗ trợ 4s, 6s, 8s; chỉ Ingredients mới bắt buộc 8s; Gemini Omni
Flash lên tới 10s. **Lưu ý 1: clip ngắn KHÔNG rẻ hơn** — Veo 3.1 Lite tính
1 giá cho 4/6/8s (10cr/clip), chỉnh ngắn chỉ sửa nhịp, không tiết kiệm credit.
**Lưu ý 2: chỉ clip 8s mới Extend được** — clip 4/6s không extend.
Kế hoạch độ dài (chốt 1/12, sau khi về kịch bản cũ): sh010 6s, sh020 ~3s,
sh030 6s, sh040 ảnh tĩnh 4s, sh050 8s → nguồn ≈ 27s. Chi phí gen: 4 clip ×
10cr Lite = 40cr. sh010 6s vì riêng thoại 7 từ đã ~4s, cần thêm chỗ cho
thùng động đậy. **SỬA 1/12 20:20 (Richard): sh020 take002 cắt giữ ~3s đầu
khi ráp master** — mặt chỉ tạm được 3s đầu; cả beat (hắt xì → giật mình →
"Ủa?") nằm trọn trong ~2.5s đầu, phần còn lại chỉ giữ nguyên biểu cảm.

| Shot | Scene | Thoại tiếng Việt | Từ | Một hành động chính | Góc máy | Thời lượng gốc |
|---|---|---|---|---|---|---|
| sh010 | 01 Thùng lạ | My (ngoài khung): "Ủa? Mình có đặt gì đâu ta?" | 7 | Thùng carton trước cửa khẽ động đậy, không có người, không người giao hàng | Medium shot, máy tĩnh | 0–6s |
| sh020 | 02 Sự nghi ngờ | My: "Ủa?" | 1 | My ngồi cạnh thùng quan sát; trong thùng phát ra tiếng hắt xì, My giật mình mở to mắt | Medium close-up, máy tĩnh | 6–10s |
| sh030 | 03 Golden lộ diện | My (ngoài khung): "Ơ? Ai gửi chó cho mình thế này?" | 8 | Golden ngồi trong thùng đã mở, nghiêng đầu nhìn camera, chớp mắt | Medium close-up vào Golden | 10–16s |
| sh040 | 04 Không đổi trả | My (ngoài khung): "Khoan... không cho đổi trả là sao?" | 7 | Cận cảnh tờ giấy bên cạnh thùng; camera zoom nhẹ vào tờ giấy | Extreme close-up | 16–20s |
| sh050 | 05 Plot twist | Golden: "Chị ơi, nhà mình có Netflix không?" | 7 | Golden nằm chễm chệ trên sofa, điều khiển TV cạnh chân trước, từ từ quay đầu nhìn My; cắt đen | Medium shot, máy tĩnh | 20–28s |

**Nội dung tờ giấy (sh040):** "ĐƠN HÀNG ĐẶC BIỆT — Sản phẩm: 01 Golden
Retriever. Bảo hành: Trọn đời. Đổi trả: Không hỗ trợ. Chúc quý khách may mắn!"

**Câu chốt quotable:** "Chị ơi, nhà mình có Netflix không?"

**Hook 3 giây:** thùng động đậy + "Ủa? Mình có đặt gì đâu ta?" (giọng My
off-screen) — bìa lấy sh020 (My ngồi cạnh thùng) thay vì sh010.

## Nguyên tắc sản xuất riêng cho Flow (Richard, 30/11)

- sh010 KHÔNG có người trong khung (về kịch bản cũ 1/12): chỉ thùng carton
  trước cửa khẽ động đậy + thoại My off-screen. Không quay My mở cửa —
  cảnh mở cửa đã thử 30/11–1/12 (2 take video + 3 frame) mà mặt không
  giống, bỏ hẳn.
- Không quay quá trình mở thùng, chỉ quay trước và sau khi mở.
- Không quay Golden trèo lên sofa, cắt thẳng sang cảnh đã nằm trên sofa.
- Không bắt Golden cầm nắm đồ vật, đặt sẵn đồ vật bên cạnh (điều khiển TV đặt
  cạnh chân trước, không cầm).
- Không cần Golden chuyển động miệng, thêm giọng nói ở hậu kỳ.
- Hạn chế xuất hiện đồng thời cả Thảo My và Golden trong cùng khung hình.
- Mỗi clip chỉ yêu cầu một chuyển động chính.
- Ưu tiên camera cố định, chuyển động nhẹ nhàng, tự nhiên.
- Không quay cảnh Thảo My bê thùng vào nhà; không quay Golden chui ra khỏi thùng.
- sh040 dùng ảnh tĩnh + CapCut (chữ trên tờ giấy làm bằng CapCut, KHÔNG để
  Veo/Flow sinh chữ — tránh chữ giả).

## Lưu ý khi chuyển thể (cần Richard chốt)

- **Kiểu váy aff-0010 — CHỐT 30/11: kiểu (1) cổ Peter Pan trắng, 2 nơ nhỏ,
  tay phồng ngắn, xếp ly midi** (ref `um-red-dress-01-white-collar-pleated.jpg`).
  Đã chốt xong, làm frame được.
- **Nhạc nền — CHỐT 30/11 (Richard): master v1 cứ im lặng + cắt đen đã, không
  nhạc nền.** Nhạc phải tự tìm sau; lúc nào tìm được nhạc thích hợp thì chèn
  vào bản sau. Luật series hiện hành (không nhạc nền, chỉ 1 SFX ở cú twist +
  Laugh Track cuối tập) vẫn giữ cho v1. Kịch bản gốc muốn nhạc bí ẩn (sh010)
  → vui vẻ (sh030) → dừng đột ngột khi Golden nói (sh050) — để dành cho bản
  có nhạc sau.
- **Giọng Golden (CHỐT 1/12, Richard duyệt review):** nam trẻ miền Bắc, hơi
  trầm, tỉnh bơ. Để Veo tự sinh giọng cho câu Golden ở sh050, nghe thử rồi
  mới quyết có lồng voice-over/TTS ở hậu kỳ không. Không dùng giọng hoạt
  hình/trẻ con, không dùng VieNeu-TTS. Quyết lúc dựng, không chặn gen.
- **Tiếng hắt xì (sh020) + tiếng chuông cửa (sh010):** Veo không sinh chắc
  được — chèn SFX ở hậu kỳ (Freesound, ghi nguồn/license vào manifest).
- **Thùng động đậy (sh010):** chuyển động rất nhẹ, Veo có thể không làm rõ —
  fallback: thùng tĩnh + SFX động nhẹ + thoại My làm hook.
- **My lên hình — VỀ KỊCH BẢN CŨ 1/12 (Richard):** bản gốc My chỉ lên
  hình sh020, 4 cảnh còn lại chỉ có giọng. Đã thử thêm sh010 My mở cửa
  (30/11) nhưng mặt không giống qua 2 take video + 3 frame (v1/v2/v3) nên
  bỏ hẳn cảnh mở cửa, sh010 về lại thùng ở cửa không người, sh015 gộp vào
  sh010. Bìa lấy sh020. Không thêm cảnh phản ứng của My ở sh030.
- **27s vs chuẩn series 25–40s:** 27s nằm trong chuẩn (bản gốc 25s là tập
  ngắn nhất series tính đến nay).
- **Tập đặt tên Báo:** đã chốt slot `ep019-em-co-ten-roi` (01/12/2026).
- **Không tiết lộ nguồn gốc Golden / người gửi đơn hàng** — giữ bí mật qua các
  tập tiếp theo, theo định hướng của Richard.
- **Affiliate:** váy đỏ aff-0010 của My. Link Shopee CHỈ để ở comment sau khi
  đăng (luật khóa 30/11 — không để trong caption). Caption Facebook bản draft
  của Richard giữ ở "Tài sản và prompt" — lúc làm bộ đăng sẽ khớp hashtag
  series (#chuyennhathaomy #phimnganai #haiviet) và luật link.
- **Laugh Track (CHỐT 1/12, Richard duyệt review):** cú chốt sh050 là
  punchline + cắt đen — dùng Laugh Track 1 ở cuối tập.

## Tài sản và prompt

Khai báo trong `episode.yaml`. 5 frame đã duyệt (sh010 dùng lại frame thùng
sh015 v2 đã duyệt 30/11; sh020/sh030/sh040/sh050 duyệt 30/11); 5 motion
prompt viết 1/12 theo review 06:30, sh010 viết lại 1/12 khi về kịch bản cũ
(thùng động đậy + thoại off-screen), file `sh015-motion.txt` đã xóa.

Tài nguyên cần tạo (sau khi về kịch bản cũ 1/12): 5 ảnh (IMG_01 thùng trước
cửa; IMG_02 My ngồi cạnh thùng; IMG_03 Golden trong thùng đã mở; IMG_04 tờ
giấy; IMG_05 Golden nằm sofa) + 4 clip video (VID_01 thùng động đậy; VID_02
My giật mình; VID_03 Golden nghiêng đầu chớp mắt; VID_05 Golden quay đầu) +
1 phân cảnh ảnh tĩnh (sh040).

Caption Facebook (bản draft của Richard):
"Tự nhiên nhận được một đơn hàng không hề đặt. Mở ra thì dễ thương lắm, mỗi
tội không cho đổi trả... Chắc từ nay nhà có thêm một ông chủ rồi. 🐶
#ChuyenNhaThaoMy #GoldenRetriever #DonHangBiAn #AIShorts #FunnyDogs"

## Hậu kỳ

Chưa tới bước này. Dự kiến: giữ tiếng Veo gốc nếu giọng Bắc (thoại My), lồng
clone ThaoMy cho shot My nếu lệch giọng; **giọng Golden: để Veo tự sinh ở
sh050 (chốt 30/11), nghe thử rồi mới quyết có lồng lại bằng voice-over/TTS
không**; tờ giấy sh040 làm bằng CapCut trên ảnh tĩnh; SFX chuông cửa / hắt
xì / bất ngờ chèn ở hậu kỳ; **master v1 im lặng, không nhạc nền, cắt đen cuối
sh050**; Laugh Track 1 ở cú chốt sh050 (đã chốt 1/12).
