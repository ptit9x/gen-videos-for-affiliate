# Work log — ep018 Đơn Hàng Bí Ẩn

## 2026-11-30 20:03 — Slot ep018 trống sau khi xóa tập cũ

- Richard lệnh xóa thẳng ep018 cũ 'Cắm Điện Thoại' sau review 30/11 (6,5/10).
  Đã pull mới nhất, xóa sạch + push commit `2db16d5` (12 file, 164 dòng xóa):
  thư mục ep018 cũ, nhân vật Long, dòng ep018 trong `05_episodes/README.md`
  và `02_characters/casting-2026-11-18.md/.json`. Slot ep018 trống, các tập
  khác không đánh số lại.
- Lưu ý lúc xóa: aff-0010 (váy đỏ U&M) trước đó dời sang ep18 nên mất tập
  đích — Richard chốt sau đó: giữ aff-0010 cho tập mới này.

## 2026-11-30 20:05 — Richard gửi kịch bản "Đơn hàng bí ẩn" (bản đầy đủ)

- Kèm phân tích so sánh "Đơn hàng bí ẩn" (Flow 9/10) vs "Vị khách không mời"
  (Flow 6,5/10): chọn "Đơn hàng bí ẩn" làm tập mở màn giới thiệu Golden vì
  kể chuyện bằng bố cục hình ảnh + âm thanh + cắt cảnh, không phụ thuộc diễn
  xuất phức tạp; giữ tính cách ngang nhiên, thích cà khịa của Golden trong
  "Vị khách không mời" để phát triển các tập sau.
- Kịch bản gốc: 5 scene, 25s, bối cảnh căn nhà Thảo My buổi sáng, nhân vật
  Thảo My + Golden Retriever, công cụ Google Flow / Nano Banana / CapCut.
  Châm ngôn: "Kịch bản phi lý, hình ảnh chân thực, chuyển động đơn giản."
- Váy đỏ aff-0010 CHỐT cho tập này (30/11) — chưa chốt kiểu nào trong 3 kiểu.
- Đã lưu hồ sơ draft vào repo (chưa commit): `script.md` (giữ nguyên nội dung
  gốc + ghi chú chuyển thể Flow), `episode.yaml` (5 shot, `editorial_status:
  draft`, `target_duration_seconds: 25` là master đích — nguồn Flow 4 clip ×
  8s + 1 ảnh tĩnh ≈ 36s, dựng cắt còn ~25s), `wardrobe.md`, `edit/manifest.yaml`.
- **Golden debut dời sang ep018:** sửa `02_characters/ghost/README.md` (debut
  ep018 thay vì ep025) + ghi chú ở ep025 `script.md` / `wardrobe.md` (dòng
  "xuất hiện lần đầu" cũ nay đã sai). Thêm dòng ep018 mới vào
  `05_episodes/README.md`.
- Bee đánh giá 30/11 (chưa commit — chờ Richard gật 1 trong 2 hướng): premise
  9/10, kịch bản 8/10, Flow ~8,5/10 — hay nhất trong các kịch bản Ghost. 4
  điểm còn chốt: (1) 25s trên giấy vs ~32–36s nguồn Flow, sh020 chỉ 1 từ
  "Ủa?" trong 8s dễ thành khoảng chết; (2) giọng Golden là điểm chết duy nhất
  — chưa có clone giọng nam; (3) nhạc nền trong kịch bản đụng luật series
  không nhạc nền; (4) tập đặt tên Ghost chưa có slot trước ep025 (ep019–ep024
  đã có tên khác).
- Chưa làm gì thêm: chưa duyệt kịch bản, chưa làm frame, chưa gen clip, chưa
  commit. Bước tiếp theo chờ Richard: duyệt lưu luôn, hay sửa 3 điểm trên
  rồi mới lưu.

## 2026-11-30 20:14 — Richard chốt 4 điểm, cho lưu hồ sơ

- **Độ dài clip:** Flow không bắt buộc 8s/clip — Bee kiểm chứng Google Flow
  Help 30/11: Veo 3.1 Lite/Fast/Quality (Text-to-Video, Frames-to-Video)
  hỗ trợ 4s, 6s, 8s; Ingredients bắt buộc 8s; Omni Flash tới 10s. Kế hoạch:
  sh010 4s, sh020 4s, sh030 6s, sh040 tĩnh 4s, sh050 8s → nguồn ≈ 26s, sát
  master đích 25s. **Clip ngắn không rẻ hơn** (Veo 3.1 Lite 1 giá 10cr cho
  4/6/8s); chỉ clip 8s mới Extend được. Đã ghi vào `script.md`.
- **Tên chó:** "Golden" là GIỐNG chó, không phải tên. Tập đặt tên làm riêng
  sau (My hỏi tên nó là gì), phải trước ep025. Slot tập đặt tên chưa chốt.
- **Giọng Golden:** cứ để Veo tự sinh giọng cho câu ở sh050, xem như nào;
  dở thì fallback voice-over/TTS hậu kỳ. Đã ghi vào `script.md` + manifest
  (`voice_status: veo_native_trial`).
- **Nhạc nền:** master v1 im lặng + cắt đen; nhạc phải tự tìm sau, lúc nào
  tìm được nhạc thích hợp thì chèn vào bản sau.
- Kiểu váy aff-0010 trong 3 kiểu VẪN CHƯA CHỐT — chốt trước khi làm frame.

## 2026-11-30 20:27 — Richard bắt My ít lên hình, thêm cảnh mở cửa sh010

- Bản gốc My chỉ lên hình sh020, 4 cảnh còn lại chỉ có giọng ngoài khung hình
  → bìa chỉ lấy được sh020 (tâm điểm là thùng), váy đỏ aff-0010 gần như không
  lên hình.
- Richard chốt: thêm cảnh My mở cửa ở sh010. Đã sửa hồ sơ:
  - sh010 mới (4s): My mở cửa chính từ trong nhà, nhìn xuống thùng, mặt ngạc
    nhiên, thoại "Ủa? Mình có đặt gì đâu ta?" — mặt My lên hình từ giây 0,
    làm bìa được, váy đỏ thấy rõ từ đầu.
  - sh015 mới (4s): thùng carton trước cửa khẽ động đậy, không thoại (SFX
    chuông cửa + động nhẹ ở hậu kỳ). Số shot cũ giữ nguyên (sh020–sh050
    không đánh số lại) để khỏi vỡ tham chiếu.
  - Tổng: 6 shot, 5 clip video + 1 ảnh tĩnh, master đích 30s (từ 25s), chi
    phí gen 5 × 10cr Lite = 50cr (tăng 10cr).
- Không thêm cảnh phản ứng của My ở sh030 — Richard chỉ chốt thêm sh010.

## 2026-11-30 20:42 — sh010 khó gen, Richard chốt thử mở cửa thật

- Bee cảnh báo sh010 là shot khó nhất tập: (1) tay + cửa là điểm yếu Veo,
  (2) 3 việc + 8 từ thoại nhét vào 4s — riêng thoại đã ~4s, (3) medium shot
  phải chứa cả mặt My lẫn thùng dưới chân trong khung dọc.
- Richard chốt: **thử mở cửa thật, hỏng thì fallback.** Kế hoạch ghi vào
  `script.md`: gen 1 lần với động tác mở cửa thật; nếu take lỗi tay/cửa thì
  fallback frame cửa mở sẵn, Veo chỉ làm cúi nhìn + thoại; không retry mở
  cửa quá 2 lần. sh010 kéo lên 6s (cùng 10cr) để thoại có chỗ thở; tổng
  master đích 32s (từ 30s), chi phí gen vẫn 50cr Lite.

## 2026-11-30 20:45 — Richard chốt kiểu váy aff-0010: cổ Peter Pan trắng

- "Lấy luôn kiểu cổ trắng ấy" → kiểu (1): cổ Peter Pan trắng, 2 nơ nhỏ, tay
  phồng ngắn, váy xếp ly midi, túi trắng — ref
  `um-red-dress-01-white-collar-pleated.jpg` (sha `d981e10c…`). Kiểu (2)
  bodycon và (3) nơ to không chọn. Đã ghi vào `script.md` + `wardrobe.md`.
- Hồ sơ ep018 giờ đã đủ để làm frame: kịch bản 6 shot 32s, váy chốt, giọng
  Golden thử Veo, master v1 im lặng. Chưa làm frame, chưa gen clip — chờ
  Richard gật làm frame (làm sh010 trước, frame duyệt rồi mới gen clip).

## 2026-11-30 20:48–20:57 — Frame sh010 v1 xong, chờ Richard duyệt

- Làm trên Flow (trình duyệt, acc tinphim2016): đăng nhập kẹt xác minh thiết
  bị, Richard xác nhận trên iPhone (bấm Yes + số 15) rồi vào được.
- Project Flow mới: https://flow.google.com/project/42d4187f-4e5b-4d7c-aafc-bf82621178fd
  ('CNTM · EP018 · Don Hang Bi An').
- Mặt ThaoMy002 lấy lại từ project EP003 trong Flow ('ep003-sap-toi-test',
  picker chỉ hiện 5 project gần nhất nên không thấy tên 'CNTM · EP003 · Sap
  toi') qua 'Add from project', đổi tên ThaoMy002 trong project mới; KHÔNG
  upload lại file mặt. Ảnh váy đỏ kiểu 1 + body v003 đã upload làm ref.
- Frame v1 (Nano Banana 2.1, image mode, 9:16, 0 credit, chỉ 1 vòng sửa):
  My váy đỏ cổ Peter Pan trắng mở cửa nhìn xuống thùng carton, mặt ngạc
  nhiên, máy hơi cao, cả mặt lẫn thùng trong khung. File
  `input/frames/sh010-frame-v1.png` (1536×2752, 8.133.317 byte, sha256
  `e4b3355d…9300f`), đã lưu repo + ghi vào `episode.yaml`
  (`frame_status: pending_review`, Flow edit URL:
  https://flow.google.com/project/42d4187f-4e5b-4d7c-aafc-bf82621178fd/edit/806a6227-fc42-457f-bc59-0d96e09b453b).
- Lưu ý: (1) Flow hiện banner 'credits exhausted' nhưng sửa ảnh/upscale 2K
  vẫn 0 credit và chạy được — gen clip (10cr/clip) có thể phải chờ reset
  credit (3/12 09:32) hoặc nạp lại ngày; kiểm tra lại trước khi gen. (2)
  Bản variant không dùng có nhãn ship in chữ trên thùng + tay nắm vụng — đã
  bỏ. (3) Frame chốt: My đi chân trần ở cửa (cởi giày ở nhà, hợp cảnh).
- CHƯA gen video — chờ Richard duyệt frame này đã.

## 2026-11-30 21:18 — Richard duyệt frame sh010 v1, lệnh kiểm tra credit + gen thử

- Richard: "ok đó còn credit ko gen thử" → frame sh010 v1 ĐÃ DUYỆT
  (`frame_status: approved`, `approved_for_generation: true`).
- Lệnh gen thử clip sh010: kiểm tra credit Flow trước (lúc làm frame có banner
  'credits exhausted'), nếu còn ≥10cr thì gen 1 clip Veo 3.1 Lite, Frames trực
  tiếp, frame đầu = sh010-frame-v1.png, 6s, 9:16, 1 output, tắt Agent, motion
  prompt ngắn (mở cửa + cúi nhìn + thoại "Ủa? Mình có đặt gì đâu ta?", giọng
  nữ miền Bắc, không nhạc, không phụ đề, không chữ, máy tĩnh). Thử mở cửa
  thật; lỗi tay/cửa thì retry tối đa 1 lần nữa rồi dừng báo cáo (fallback
  frame cửa mở sẵn làm sau, không gen mù thêm).

## 2026-11-30 21:20 — Kiểm tra credit: 0, CHƯA gen được clip sh010

- Số dư Flow (acc tinphim2016, PLUS): **0 Google Flow credit** — kiểm chứng
  cả panel Flow lẫn trang Google One (one.google.com/ai/activity, AI credit
  cũng 0). Không gen, không tốn credit nào. Frame sh010 đã duyệt còn nguyên
  trong project.
- Giờ reset mâu thuẫn giữa 2 trang Google: panel Flow ghi "Đặt lại lúc 09:32
  vào 3 thg 12" (reset tháng), trang Google One ghi "Làm mới vào ngày mai"
  (1/12 — có thể là 50 credit/ngày làm mới). Nhật ký chi tiêu cho thấy các
  khoản trừ 10 credit ngày 29–30/11 (đúng giá 1 clip Lite). Chờ credit về
  rồi gen lại sh010 (Veo 3.1 Lite, 6s, Frames trực tiếp). Lịch gen đã đặt
  09:35 1/12 (cron `ep018-gen-sh010-1-dec`).

## 2026-11-30 21:25–21:41 — 5 frame còn lại xong, chờ Richard duyệt

- Richard lệnh "gen hết 1 lượt các ảnh của các cảnh đi" → làm luôn sh015,
  sh020, sh030, sh040, sh050 trên Flow (Nano Banana 2.1, 9:16, 0 credit, mỗi
  frame 1 vòng sửa), tải 2K về, đã lưu repo + ghi `episode.yaml`
  (`frame_status: pending_review` từng shot). CHƯA gen video.
- sh015 (thùng ở cửa, không người, không nhãn): `sh015-frame-v1.png`
  1536×2752, sha `6b67a99a…`.
- sh020 (My váy đỏ ngồi cạnh thùng, phòng khách): `sh020-frame-v1.png`,
  sha `9ee351a6…`. My đi chân trần (nhất quán sh010).
- sh030 (Golden ngồi trong thùng mở, nghiêng đầu): `sh030-frame-v1.png`,
  sha `6ed116a6…`. Ref Golden `ghost-golden-front-v001.webp` đã upload vào
  Flow; chó đeo vòng cổ sẫm màu như trong ảnh ref (không mặc quần áo khác).
- sh040 (tờ giấy TRẮNG cận cảnh, không chữ — chữ thêm bằng CapCut sau):
  `sh040-frame-v1.png`, sha `5990d50b…`.
- sh050 (Golden nằm sofa, điều khiển TV cạnh chân): `sh050-frame-v1.png`,
  sha `7d41f0bf…`. Lần gen đầu lỗi cả 2 output ('could not be created',
  không tốn credit), retry 1 lần thì được; tile lỗi còn lại trong project,
  không tải về. Chó đeo vòng cổ sẫm như sh030.
- Phòng khách: project ep016 không có Scene lưu sẵn, picker chỉ hiện 8 ảnh
  → lấy lại qua 'Add from project' ảnh `aff0009-01-post.jpg` (sofa be, bàn
  gỗ, rèm voan), KHÔNG cây thông; mọi prompt đều ghi 'NO Christmas tree, NO
  gifts'. Kết quả: không cây thông/quà Noel trong frame nào. File
  `aff0009-01-post.jpg` không có trong repo (chỉ có trong Flow) nên chỉ ghi
  ở đây, không đưa vào `image_sources` của yaml (validator yêu cầu file
  local).
- Flow edit URL từng frame: sh015
  `.../edit/6057860f-84d6-44c9-a9f0-189e13c679ea`, sh020
  `.../edit/1b066e45-cb30-4ae5-bada-25c54e8e72f6`, sh030
  `.../edit/0fd9b3f3-792d-4544-8e6c-ee934b559398`, sh040
  `.../edit/6555960b-6ab3-4aa8-b201-de6b9f7815cc`, sh050
  `.../edit/e82fad05-ea83-496f-9cdc-042ae3c52cae` (project
  `42d4187f-4e5b-4d7c-aafc-bf82621178fd`).

## 2026-11-30 22:12 — Richard duyệt 4 frame cuối, sh015 chờ quyết

- Richard duyệt sh020, sh030, sh040, sh050 (`frame_status: approved`,
  `approved_for_generation: true` trong `episode.yaml`). sh015 chưa duyệt:
  cậu ấy hỏi sao có cái gương bên trái.
- Nguyên nhân: ảnh tham chiếu phòng khách `aff0009-01-post.jpg` vốn là ảnh
  chụp CÁI GƯƠNG (gương soi thấy sofa/be) — model sửa ảnh mang theo cái
  gương sang frame hành lang sh015. Không phải lỗi kịch bản; gương ở hành
  lang vốn cũng hợp lý về mặt trang trí, nhưng là chi tiết thừa do ref lọt
  vào. Chờ Richard chốt: làm lại sh015 không gương, hay duyệt luôn bản có
  gương.

## 2026-11-30 22:36–22:42 — sh015 v2 xong, chờ Richard duyệt

- Richard chọn "Bỏ gương, làm lại sh015" → sửa thẳng từ frame v1 bằng Nano
  Banana (0 credit, 2 vòng): vòng 1 xóa gương + bàn console + chậu cây ở
  tường trái, thay bằng tường trơn; vòng 2 xóa nốt chậu cây cao đứng trong
  cửa (còn sót sau vòng 1). File `sh015-frame-v2.png` 1536×2752, sha
  `533ef029…`; v1 giữ nguyên làm lịch sử. Gương/chậu cây đã hết hẳn, thùng +
  cửa + ánh sáng giữ nguyên (đã xem trực tiếp file tải về).
- Lưu ý: phiên Flow lần này bị đăng xuất, đăng nhập lại bằng saved login
  thì KHÔNG hỏi xác minh thiết bị trên iPhone (khác lần tối 20:57). Lịch gen
  clip sh010 09:35 mai vẫn giữ nguyên.

## 2026-11-30 22:47 — Richard DUYỆT sh015 v2 → đủ 6 frame

- Cả 6 frame đều đã duyệt: sh010 v1, sh015 v2, sh020, sh030, sh040, sh050
  (`frame_status: approved`, `approved_for_generation: true`).
- Bước tiếp theo: gen clip sh010 trước theo lịch 09:35 1/12 (cron
  `ep018-gen-sh010-1-dec` — check credit rồi gen thử 1 clip 6s, tải 1K).
  Các shot còn lại gen sau khi sh010 có take duyệt.

## 2026-12-01 09:35–09:50 — sh010 take001 gen xong, Richard REJECT mặt

- Lịch 09:35 chạy: credit 50 (đã về), gen sh010 take001 (clip
  `9af04e98…`, Veo 3.1 Lite, 10cr, 720×1280 24fps, 7.93s thay vì 6s —
  Flow không có chọn thời lượng). File `generated/sh010-take001.mp4`,
  sha `fc994459…`, commit `b36cffb`.
- QC kỹ thuật: cửa mở đúng chiều, tay rời handle tự nhiên, Whisper nghe
  đúng 7 từ theo thứ tự, không nhạc nền.
- **Richard REJECT 09:50: "Mặt không giống :("** — take001
  `status: rejected_editorial` trong `episode.yaml`. Ghi chú cũ của worker ghi "mặt
  khớp frame" là SAI theo mắt Richard — đã sửa lại note. Mặt do Richard
  quyết, Bee không kết luận thay.
- Credit còn ~40 sau take001. Chờ Richard chốt hướng tiếp: gen lại take002
  từ frame đã duyệt, làm lại frame sh010 rồi gen, hay để sh010 sau và gen
  các shot khác trước.

## 2026-12-01 10:06–10:16 — sh010 take002 gen xong, chờ Richard duyệt

- Richard chọn gen lại từ frame cũ → take002 (clip `4baaec33…`, Veo 3.1
  Lite, 10cr, 7.85s, 1080×1920 24fps — bản 1080p sau upscale, commit
  `61bcd6a` đã push). Credit còn ~30.
- Whisper base (kiểm chứng lại, không tin transcript của trình duyệt):
  câu thoại LẶP LẠI 2 LẦN — "Ủa! Mình có đặc gì đâu ta? Mình có đặc gì
  đâu ta?" [0.00–4.34]; nửa sau clip (4.34–7.85s) không có thoại.
- Veo tự thêm nhãn vận chuyển có barcode/chữ giả trên thùng (frame gốc
  không có nhãn) — lỗi chữ giả cần lưu ý khi duyệt.
- Cửa mở đúng chiều, tay trên tay nắm tự nhiên, không nhạc nền, máy tĩnh.
  Mặt: Richard quyết.

## 2026-12-01 10:21 — Richard REJECT take002, lệnh làm lại frame sh010

- **Richard REJECT take002 10:21: "mặt vẫn ko giống, gen ảnh lại nào"**
  — take002 `status: rejected_editorial`. Cả 2 take từ cùng frame v1 đều
  lệch mặt, nên làm lại frame thay vì gen take003 từ frame cũ.
- Lưu ý: frame v1 vốn đã được Richard duyệt 30/11 ("ok đó") — lệch mặt
  xảy ra ở bước gen video, không phải ở frame. Làm frame v2 là thử hướng
  mới (mặt bám sát ref ThaoMy002 hơn); nếu video từ v2 vẫn lệch thì phải
  tính hướng khác, không phải cứ gen lại frame mãi.
- Credit còn ~30. Frame v2 đang làm trên Flow (Nano Banana, 0 credit).

## 2026-12-01 10:22–10:28 — sh010 frame v2 xong, chờ Richard duyệt

- Sửa tại chỗ từ frame v1 bằng Nano Banana (0 credit, đúng 3 vòng, ref
  ThaoMy002 gắn kèm mỗi vòng, chỉ đổi mặt, giữ nguyên mọi thứ khác):
  vòng 1 thay mặt theo đúng mắt/mày/mũi/môi + mái thưa + tóc dài đen của
  v002; vòng 2 mặt tròn mềm hơn, má đầy, mắt tròn to; vòng 3 mặt tròn rộng
  hơn, cằm tròn ngắn, hàm mềm.
- File `sh010-frame-v2.png` 1536×2752, sha `38e57dc0…`; v1 giữ nguyên làm
  lịch sử. Lưu ý: Flow sửa tại chỗ nên v2 CHUNG asset URL/ID với v1
  (`.../edit/806a6227-fc42-457f-bc59-0d96e09b453b`) — bản hiện tại trên
  trang đó là v2, v1 còn trong lịch sử sửa.
- Bố cục giống v1: váy đỏ cổ Peter Pan trắng, mở cửa nhìn xuống thùng
  (thùng trơn, không nhãn), tay trên tay nắm. Nhận xét thẳng: v2 gần v002
  hơn v1 (mái + tóc khớp, mặt tròn mềm hơn) nhưng chưa phải giống rõ ràng
  — mặt vẫn hơi dài/hẹp hơn mặt tròn của v002, và vì cúi nhìn xuống nên
  mắt gần như khép, không soi được dáng mắt. `frame_status:
  pending_review`, `approved_for_generation: false` — chờ Richard duyệt
  frame v2 rồi mới gen clip.

## 2026-12-01 10:31 — Richard REJECT frame v2 (mặt béo + gương còn nguyên)

- **Richard: "nhìn như con lợn, giống ThaoMy của tao chỗ nào? tao bảo
  ảnh bỏ cái gương đi rồi mà"** — cả 2 lỗi đều đúng, lỗi của Bee:
  (1) 3 vòng sửa v2 tao dặn "mặt tròn hơn, má đầy hơn" nên mặt bị đẩy
  quá tay thành béo/phúng phính, không giống v002; (2) gương vẫn còn
  trong frame sh010 v2 — soi crop tường trái thấy rõ gương chữ nhật lớn
  cạnh khung cửa. Gương này có từ frame v1 (lọt từ ảnh ref gương
  `aff0009-01-post.jpg`), v2 sửa tại chỗ nên mang theo; Bee kiểm frame
  v2 đã không soi tường trái nên không phát hiện.
- Bài học ghi lại: sửa mặt KHÔNG dặn "tròn hơn/má đầy hơn" — v002 sao thì
  giữ y vậy; kiểm frame phải soi từng góc (tường trái, mép ảnh), không
  tin báo cáo "không có gương" của trình duyệt.
- Hướng sửa: làm lại frame v3 TỪ ĐẦU (asset mới, không sửa nối tiếp v1/v2
  nữa), từ ref mặt v002 + body + váy đỏ; tường trái trơn, KHÔNG gương;
  mặt đúng v002, không làm tròn thêm. Đang làm trên Flow (Nano Banana,
  0 credit).

## 2026-12-01 10:39 — Richard: v3 "Vẫn không giống lắm :(" — VỀ LẠI KỊCH BẢN CŨ

- Frame v3 đã sửa đúng 2 lỗi (không gương, mặt không béo) nhưng mặt vẫn
  chưa giống ThaoMy đủ — lần thứ 3 mặt sh010 không đạt (2 take video từ v1
  + v3). Richard lệnh: **quay trở lại kịch bản cũ, không có mặt ThaoMy ở
  shot này nữa.**
- Thực hiện 10:40–10:45:
  - sh010 về lại SC01 gốc: thùng carton trước cửa khẽ động đậy, KHÔNG
    người trong khung, My chỉ thoại off-screen ("Ủa? Mình có đặt gì đâu
    ta?"). Frame sh010 = `sh015-frame-v2.png` (đã duyệt 30/11, không
    gương) — frame v1/v2/v3 giữ nguyên trong `input/frames/` làm lịch sử,
    take001/take002 giữ nguyên trong yaml làm lịch sử.
  - sh015 gộp vào sh010 rồi BỎ khỏi yaml; `sh015-motion.txt` đã xóa.
  - `sh010-motion.txt` viết lại: thùng động đậy + thoại off-screen
    (sha `f99b4fcf…`). `approved_for_generation: true`,
    `frame_status: approved` (frame đã duyệt thật, không tự ghi).
  - `target_duration_seconds` 32 → 28; tổng còn 5 shot (sh010 6s, sh020
    4s, sh030 6s, sh040 tĩnh 4s, sh050 8s); chi phí gen còn 4 clip × 10cr
    = 40cr. Bìa lấy sh020 thay vì sh010.
  - `script.md` sửa theo: header, vai My, storyboard 5 shot, bảng thời
    lượng, hook, nguyên tắc sản xuất, ghi chú My lên hình + 28s, mục tài
    sản/prompt.

## 2026-12-01 10:44–11:02 — sh010 take003 xong (kịch bản cũ, thùng không người)

- Richard: "làm gem thử đi" — gen thử sh010 theo kịch bản cũ.
- Clip `3dac9e14…`, Veo 3.1 Lite, Frames-direct, 10cr, 7.85s, 1080×1920
  24fps (bản 1080p; upscale chậm ~13 phút, 4 lần thử đầu không ra file).
  Credit 30 → 20 sau clip (reset 09:32 3/12). Frame: sh015-frame-v2.png
  (asset `6057860f…`). File `generated/sh010-take003.mp4` (2.827.223
  byte, sha `9cdba183…`).
- QC (Bee tự verify bằng Whisper base + frame trích xuất, không tin
  transcript trình duyệt): thoại ĐẦY ĐỦ 7 từ 1 lần đúng thứ tự "Ủa? Mình
  có đặt gì đâu ta?" [0.00–4.00], không lặp; thùng nghiêng lên góc, động
  đậy rõ; KHÔNG nhãn giả trên thùng; không nhạc nền. LỖI: tay + cẳng tay
  + chút mặt phụ nữ ló ra từ mép phải ~1.2s, tay chạm vào thùng — phạm
  luật "không có ai". Veo thêm vệt sáng lấp lánh (starburst) ở góc dưới
  phải suốt clip. Watermark "Voo" góc dưới phải (crop lúc delivery).
- Status `needs_review` — CHỜ Richard duyệt take003.

## 2026-12-01 13:41 — Richard DUYỆT TẠM take003 + lệnh LỒNG GIỌNG ThaoMy, gen sh020

- Richard duyệt tạm take003 (chấp nhận lỗi tay ở ~1.2s tạm thời);
  status yaml → `accepted_editorial` (ghi rõ "duyệt tạm" trong note).
- **Giọng: Richard lệnh PHẢI LỒNG GIỌNG CLONE ThaoMy cho sh010** — tắt
  hẳn tiếng Veo gốc, lồng clone (skill `ai_sitcom_dubbing`, VieNeu v3
  Turbo trên Colab T4; thoại off-screen nên không cần khớp môi, nhưng
  phải verify onset bằng energy envelope, không đặt theo timestamp
  Whisper). Đã giao worker làm bản dubbed riêng
  (`generated/sh010-take003-dubbed.mp4`); trình duyệt riêng trước khi ráp
  master, không tự ráp.
- **Gen sh020 take001 đang chạy** (cửa sổ browser mới, cloud Env 2):
  frame sh020-frame-v1 đã duyệt, motion prompt đúng file repo
  (sha `787a9988…`), Veo 3.1 Lite, Frames-direct, 10cr, tải 1K. Credit
  kỳ vọng ~20 trước gen.

## 2026-12-01 13:49 — Dub sh010 take003 XONG, QC pass, chờ Richard nghe duyệt

- Bản lồng `generated/sh010-take003-dubbed.mp4` (2.602.258 byte, sha
  `7eb62d96…`, 7.85s, 1080×1920, 24fps; video copy nguyên từ take003,
  chỉ thay audio). Giọng clone `ThaoMyVeo`, VieNeu v3 Turbo trên Colab T4
  (session `ep018-dub-sh010`, đã stop, slot đã trả). Enroll từ ref-clip
  có sẵn `chuyen-nha-vy/voice-test/clone-test/ref-clip2.wav`, không làm
  enrollment mới. TTS `thaomy-ep018-sh010.wav` (3.44s).
- Timing verify bằng energy envelope (48kHz stereo, bucket 0.05s),
  KHÔNG dùng timestamp Whisper: onset 1.55s — P1 "Ủa?" 1.55–1.85s, gap,
  P2 "Mình có đặt gì đâu ta?" 2.30–4.35s. Đính chính: Whisper báo
  [0.00–4.00] là smear (nó còn báo 2.10–3.62 ở lần check khác) — cửa sổ
  thoại thật là 1.55–4.35s. P1 đặt bằng atempo 1.400, P2 0.800, gain
  +4dB, peak 0.946. Thử adelay đầu tiên đặt sai cả 2 phrase nên bỏ, căn
  sample-accurate bằng numpy theo pattern ep016.
- Tiếng Veo gốc TẮT HẲN (mute, không ducking) theo skill + ep014. QC
  pass: Whisper base có prompt nghe đủ 7/7 từ đúng thứ tự; envelope bản
  lồng chỉ có tiếng trong 2 cửa sổ, im hoàn toàn chỗ khác; corr rò giọng
  gốc per-channel ~0 (P1 +0.028/+0.029, P2 +0.002/+0.001); corr dubbed vs
  aligned wav +1.000. F0 clone P1 204 Hz vs TTS 202 Hz (giọng gốc native
  P2 là 331 Hz — khác rõ).
- File kèm: script `edit/build_wordalign_sh010.py`, báo cáo
  `edit/dub-qc-ep018-sh010.md` + `edit/wordalign-sh010-report.md` +
  `edit/wordalign/` (aligned wav + TTS từng phrase + dub_qc.py).
- Chưa ráp master — chờ Richard nghe duyệt bản lồng. (Gen sh020 vẫn
  đang chạy song song ở browser.)

## 2026-12-01 13:42–13:55 — sh020 take001 xong (clip IM — Flow không tạo được âm thanh)

- Prompt gốc (hắt xì + "Ủa?") lỗi "Không tạo được âm thanh" 2 lần; prompt
  sửa lại (bỏ hắt xì, giữ "Ủa?") lỗi lần 3 — cả 3 lần đều được hoàn credit
  (không tốn credit). Bee quyết: gen bằng cài đặt tắt âm thanh (fallback),
  clip im hoàn toàn; cài đặt đã trả về OFF sau khi tải.
- Clip `8c966ea7…`, Veo 3.1 Lite, Frames-direct, 10cr, 8.00s, 720×1280,
  24fps, 1K (kích thước gốc, không upscale). Credit 20 → 10 sau clip
  (reset 09:32 3/12). File `generated/sh020-take001.mp4` (1.651.930 byte,
  sha `3ac946f3…`); ffprobe: chỉ 1 stream video, KHÔNG có audio track.
- QC (Bee tự soi 3 frame trích xuất): giật mình RÕ — mắt mở to, miệng
  chữ O, người ngả về sau, tay chống xuống sàn; miệng chữ O hợp để lồng
  "Ủa?"; mặt/váy/phòng khách nhất quán, máy tĩnh, không chữ giả. LỖI:
  vệt sáng vàng (starburst) lớn ở góc dưới phải thùng trong ~2s đầu,
  biến mất sau đó. Watermark "Veo" góc dưới phải (crop lúc delivery).
- Giọng "Ủa?" + tiếng hắt xì thêm ở hậu kỳ (lồng clone + SFX) theo kế
  hoạch sản xuất. Status `needs_review` — CHỜ Richard duyệt take001.

## 2026-12-01 15:12 — Dub sh020 take001 XONG, QC pass, chờ Richard nghe duyệt

- Bản lồng `generated/sh020-take001-dubbed.mp4` (1.649.438 byte, sha
  `28fa6691…`, 8.00s, 720×1280, 24fps; video copy nguyên từ take001).
  Giọng clone `ThaoMyVeo` nói "Ủa?" + hắt xì Freesound jes5ika
  "sneeze.wav" **CC0** (https://freesound.org/people/jes5ika/sounds/370761/).
  VieNeu v3 Turbo, Colab T4 (session `ep018-dub-sh020`, đã stop, slot đã
  trả); không làm enrollment mới.
- Đặt theo HÌNH (clip gốc im, không có onset âm thanh): trích frame thấy
  miệng khép tới 2.25s, mở lần đầu 2.29s, chữ O đầy ~2.46s, giật mình
  (ngả về sau) 3.4–4.0s → hắt xì 1.55–2.25s (gain 0.36, mức ngang giọng,
  nghe như từ trong thùng), giọng "Ủa?" 2.29–2.74s (gain +4dB, không
  atempo vì miệng mở lâu). Peak track trộn 0.513. Căn sample-accurate
  bằng numpy (không adelay).
- QC: Whisper base có prompt nghe đúng "Ủa"; envelope bản lồng chỉ có
  tiếng ở 1.60–2.15 (hắt xì, 2 burst) và 2.30–2.65 (giọng), im hoàn toàn
  chỗ khác kể cả gap 2.15–2.30; kiểm tra từng frame ở 2.20/2.29/2.40/
  2.60/2.74s: giọng bắt đầu đúng lúc miệng mở và chạy trong lúc miệng
  chữ O rộng — lip-sync confirmed. F0 giọng lồng 181 Hz vs TTS 186 Hz.
- Bee tự verify lại bằng envelope: tiếng chỉ ở 1.6–2.2 và 2.3–2.7, im
  hoàn toàn từ 2.7–8.0s — khớp báo cáo. (Whisper KHÔNG prompt nghe nhầm
  1 từ ngắn "Ư eigen" — điểm yếu đã biết của Whisper với từ đơn, không
  phải lỗi bản lồng; báo cáo QC dùng Whisper có prompt + envelope +
  lip-sync làm chứng cứ.)
- Lưu ý: hắt xì là tiếng hắt xì người nữ (người trong thùng theo cốt
  truyện), không phải tiếng chó — không có bản hắt xì chó free sạch; muốn
  đổi thì sửa 1 dòng trong `build_wordalign_sh020.py`.
- File kèm: script `edit/build_wordalign_sh020.py`, báo cáo
  `edit/dub-qc-ep018-sh020.md` + `edit/wordalign-sh020-report.md` +
  `edit/wordalign-sh020/` (aligned wav + TTS + sneeze trim + dub_qc.py).
- Chưa ráp master — chờ Richard nghe duyệt bản lồng sh020 (bản lồng sh010
  vẫn đang chờ Richard nghe duyệt từ 13:49).

## 2026-12-01 18:19 — Richard: sh020 "hắt xì xong mới ủa chứ" + "ThaoMy cũng ko giống lắm"

- **Nhịp thoại:** Richard chê v1 — giọng "Ủa?" ở 2.29s chỉ cách hắt xì
  (hết 2.25s) 0.04s, chạy dính nhau không có nhịp, lại đến trước lúc
  giật mình (3.4–4.0s). **Đã sửa v2:** dời giọng sang 3.40–3.85s (đúng
  lúc ngả về sau, cách hắt xì 1.15s); miệng mở 2.29–~6s nên giọng vẫn
  trong cửa sổ miệng mở. Hắt xì giữ nguyên 1.55–2.25s. File cùng tên,
  sha mới `f94ca487…` (v1 `28fa6691…` còn trong git commit `422f334`).
  Bee tự verify envelope: tiếng chỉ ở 1.6–2.2 (hắt xì) và 3.4–3.8
  (giọng), im hoàn toàn chỗ khác; peak 0.513.
- Kỹ thuật: mp3 hắt xì trong `/tmp` đã mất (VM restart/cleanup) — script
  v2 dùng lại `edit/wordalign-sh020/sneeze-trim.wav` đã commit, có
  fallback trong script; đừng để file cần thiết chỉ ở `/tmp`.
- **Mặt:** Richard bảo mặt My ở sh020 "cũng ko giống lắm" — cùng lỗi trôi
  mặt như sh010. Credit còn ~10 (đúng 1 clip) trước reset 09:32 3/12.
  CHỜ Richard chọn: gen take002 (hết credit) hay chấp nhận mặt take001
  hay để sh020 lại gen sh030 trước.
- Richard chọn **gen take002 (10cr cuối)** 18:30.

## 2026-12-01 18:42 — sh020 take002 XONG, chờ Richard duyệt mặt

- Browser (cloud Env 2): clip `bd305adf…`, Veo 3.1 Lite, Frames-direct,
  Agent OFF, frame sh020 v1 đã duyệt, prompt sửa lại (bỏ hắt xì, giữ
  "Ủa?"), gen im. File `generated/sh020-take002.mp4` (1.515.815 byte,
  sha `0fa87535…`), 8.00s, 720×1280, 24fps, 1K (không upscale), ffprobe:
  chỉ 1 stream video — im hoàn toàn.
- Credit: 10 → **0** (reset 09:32 3/12). Lần đầu LỖI "Không tạo được âm
  thanh" vì cài đặt "trả về video không có âm thanh" đang OFF — được hoàn
  10cr đầy đủ trong ~2 phút; bật cài đặt ON rồi bấm "Thử lại" 1 lần thì
  thành công (net 10cr). Lúc bắt đầu gen có hiện thoáng dialog "Không có
  đủ tín dụng" dù số dư = 10 = giá clip — vẫn gen được bình thường
  (quirk UI, ghi lại để lần sau khỏi hoảng). Chưa xác minh cài đặt âm
  thanh đã trả về OFF sau khi tải hay chưa.
- Đăng nhập Flow lần này cần xác minh thiết bị: Google gửi thông báo về
  iPhone 13 Pro Max của Richard, cậu ấy bấm Yes + số 21 rồi báo "xong"
  thì task chạy tiếp (18:30–18:43).
- QC (Bee tự soi frame, strip 4fps `edit/qc-take002/`): frame đầu khớp
  frame duyệt; giật mình RÕ từ ~2.0s — mắt mở to, miệng chữ O rộng từ
  ~2.25s, tay phải nhấc khỏi sàn, người ngả về sau; mặt/váy/phòng khách
  nhất quán, máy tĩnh, không chữ giả, không starburst. Watermark "Veo"
  góc dưới phải + vệt sáng nhỏ hình sao trên thùng (crop lúc delivery).
  **Mặt do Richard quyết — Bee không nhận định khớp hay không.**
- take001 + bản lồng v2 vẫn còn trong repo (dự phòng nếu take002 cũng
  bị chê mặt). Nếu take002 được duyệt thì lồng lại từ đầu theo timing
  take002 (miệng mở ~2.0s, khác take001 là 2.29s) — không dùng lại bản
  lồng take001.

## 2026-12-01 19:51 — Richard: take002 "tạm được 3s đầu" + lệnh lồng tiếng

- Richard duyệt TẠM take002 (3s đầu) → status `accepted_editorial`
  (ghi chú tạm). Lệnh: lồng hắt xì xong mới "Ủa" (theo nhịp v2).
- Đã giao lồng take002: dùng lại file giọng "Ủa?" clone ThaoMyVeo từ
  bản lồng take001 + hắt xì trim đã commit (không cần chạy TTS/Colab
  mới); đo lại timing từng frame vì take002 nhanh hơn take001 (giật
  mình ~2.0s, miệng chữ O ~2.25s; take001 là 2.29s/3.4s). Đang làm,
  xong trình Richard nghe duyệt.

## 2026-12-01 19:54 — Dub take002 XONG, QC pass, chờ Richard nghe duyệt

- Bản lồng `generated/sh020-take002-dubbed.mp4` (1.513.208 byte, sha
  `db532782…`, 8.00s, 720×1280, 24fps; video copy nguyên từ take002).
  Dùng lại file giọng clone ThaoMyVeo "Ủa?" từ bản lồng take001
  (`colab-t4-test/ep018-dub-sh020/thaomy-ep018-sh020.wav`) + hắt xì trim
  đã commit (jes5ika CC0) — không mở Colab, không gen TTS mới.
- Timing đo lại trên take002, KHÔNG copy take001: miệng khép 0.00–0.33s,
  mở lần đầu frame 9 = 0.38s, chữ "O" đầy ~0.67s, giật mình ~1.0–2.5s,
  miệng "O" rộng giữ suốt clip → hắt xì 0.05–0.75s, giọng "Ủa?"
  2.00–2.45s (gain +4dB, không atempo), nhịp 1.25s giữa hắt xì và giọng.
- LƯU Ý TRUNG THỰC (đã ghi trong script + báo cáo QC): ở take002 không
  thể để hắt xì kết thúc trước khi miệng mở — miệng mở 0.38s trong lúc
  hắt xì còn chạy (0.05–0.75s). Luật "hắt xì xong mới ủa" giữ được ở
  phía GIỌNG: hắt xì xong 1.25s mới nói, pattern "gasp trước, nói sau"
  như take001 v2. Nghe như cô ấy nghe hắt xì rồi há miệng giật mình
  giữa tiếng hắt xì, rồi mới "Ủa?" — trình Richard đúng sự thật này.
- QC: envelope bản lồng chỉ có tiếng ở 0.1–0.7s (hắt xì, 2 burst) và
  2.0–2.4s (giọng), im hoàn toàn chỗ khác kể cả nhịp 0.75–2.00s; peak
  0.513; Whisper có prompt nghe đúng "Ủa"; lip-sync từng frame ở
  1.90/2.00/2.10/2.30/2.45s đều miệng "O" rộng + mắt mở to; F0 TTS
  174 Hz = giọng lồng 174 Hz; corr 0.999998. Bee tự verify lại bằng
  envelope: tiếng chỉ ở 0.1–0.7 và 2.0–2.4 — khớp báo cáo.
- File kèm: script `edit/build_wordalign_sh020_take002.py`, báo cáo
  `edit/dub-qc-ep018-sh020-take002.md` + `edit/wordalign-sh020-take002-report.md`
  + `edit/wordalign-sh020-take002/`, bằng chứng timing trong
  `edit/qc-take002/` (face-grid4/5, mouth-strip2, lip-strip). Worker đã
  dọn frames24 thừa (4 file lỡ commit ở b88118e đã xóa trong commit này).
- Chưa ráp master — chờ Richard nghe duyệt bản lồng take002 (bản lồng
  sh010 vẫn đang chờ từ 13:49).

## 2026-12-01 20:20 — Richard: sh020 take002 "sẽ phải cắt giữ khoảng 3s đầu"

- Richard hỏi "hợp lý ko nhỉ" — Bee xác nhận hợp lý: cả beat (hắt xì
  0.05–0.75s → giật mình ~1.0–2.5s → "Ủa?" 2.00–2.45s) nằm trọn trong
  ~2.5s đầu; 5.5s còn lại cô ấy chỉ giữ nguyên biểu cảm ngạc nhiên,
  cắt đi không mất gì mà nhịp còn gọn hơn. Bản lồng vẫn dùng được nguyên
  (giọng kết thúc 2.45s, trong 3s đầu) — chỉ trim file lồng ở ~3.0s lúc
  ráp master, không cần lồng lại.
- Tổng master đích 28s → **27s** (sh010 6s + sh020 ~3s + sh030 6s +
  sh040 4s + sh050 8s), vẫn trong chuẩn series 25–40s. Bìa vẫn lấy sh020
  (frame giật mình miệng chữ O ~2.25s nằm trong 3s đầu).
- Đã cập nhật: `target_duration_seconds` 28 → 27 trong episode.yaml;
  script.md (storyboard, master đích, kế hoạch độ dài, mục 27s vs chuẩn).

## 2026-12-01 21:44 — Bản cắt 3s sh020 take002 XONG, chờ Richard review

- Richard lệnh "cắt tao review" → file `generated/sh020-take002-dubbed-cut3s.mp4`
  (664.700 byte, sha `74b879c6…`, 3.00s đúng, 720×1280, 24fps) — cắt cứng
  từ bản lồng take002 ở 3.00s (re-encode libx264 crf 18, không fade).
  Giọng "Ủa?" kết thúc 2.45s, còn 0.55s im làm nhịp trước điểm cắt.
- Bee tự verify envelope: tiếng chỉ ở 0.1–0.7s (hắt xì) và 2.0–2.4s
  (giọng) — cả beat nằm trong 3s. Bản lồng đầy đủ 8s vẫn giữ nguyên
  trong repo; bản cắt này chỉ để review, lúc ráp master trim lại từ bản
  đầy đủ (không dùng file cắt làm nguồn ráp nếu có thể tránh re-encode
  2 lần — ghi chú cho khâu ráp).
- **Richard 1/12 21:48: "ổn" — DUYỆT bản cắt 3s** (kể cả bản lồng trong
  đó). sh020 chốt: dùng take002 cắt ~3s đầu trong master. Còn chờ
  Richard nghe duyệt bản lồng sh010 (từ 13:49) trước khi ráp master.
  sh030 + sh050 chưa gen — credit 0, chờ reset 09:32 3/12.

## 2026-12-01 10:32–10:38 — sh010 frame v3 xong, chờ Richard duyệt

- Gen mới hoàn toàn từ đầu (asset mới `31878d41…`, KHÔNG sửa v1/v2),
  Nano Banana 2.1 Image mode, 1 lần gen, 0 credit. Ref: ThaoMy002 (mặt),
  body v003, váy đỏ aff-0010, ảnh thùng hành lang không gương.
- File `sh010-frame-v3.png` 1536×2752, sha `3eadfa59…`; v1/v2 giữ nguyên
  làm lịch sử. Flow URL mới:
  `.../edit/31878d41-dc75-4dd7-b82a-f32d4cd6b47a`.
- Bee tự soi trước khi trình (crop tường trái + crop mặt): tường trái
  TRƠN, không gương/kính phản chiếu ở bất cứ mép nào; mặt thon/oval, má
  tự nhiên, KHÔNG phúng phính như v2; thùng trơn không nhãn; tay trên tay
  nắm tự nhiên. Khác v1/v2: bố cục chặt hơn (My ở 1/3 phải, cửa bên phải,
  thùng nhỏ hơn trong khung). Giống ThaoMy hay không thì Richard quyết.
  `frame_status: pending_review`, `approved_for_generation: false`.

## 2026-12-01 10:39 — Richard: v3 "Vẫn không giống lắm :("

- Frame v3 đã sửa đúng 2 lỗi (không gương, mặt không béo) nhưng mặt vẫn
  chưa giống ThaoMy đủ. Đây là lần thứ 3 mặt sh010 không đạt (2 take
  video từ v1 + v3). Không gen v4 mù nữa — chờ Richard chọn hướng:
  (a) làm v4 từ ảnh v002 làm gốc + đổi góc (mặt ngẩng lên nhìn máy một
  nhịp rồi mới cúi xuống thùng, vì cúi xuống che mất mắt — điểm nhận
  diện chính của v002); (b) để sh010 lại sau, gen 5 clip còn lại trước
  (frame đã duyệt hết, credit còn ~30 đủ 3 clip).

## 2026-12-01 06:40 — Richard duyệt hết review 06:30, sửa hồ sơ theo review

- Richard bấm "Duyệt hết, sửa theo review" 06:40 1/12. Sửa xong, validator
  mặc định exit 0 (xem dưới).
- sh050: bỏ câu "ỦA???" của My — chỉ còn 1 câu Golden 7 từ, cắt đen ngay
  sau câu đó, Laugh Track 1 gánh phản ứng. Bảng số từ script.md sửa: sh010
  7, sh020 1, sh030 8, sh040 7, sh050 7 (episode.yaml vốn chỉ ghi câu Golden
  nên tự khớp, không sửa dialogue).
- 6 motion prompt viết mới, file `input/prompts/sh0XX-motion.txt`, ghi vào
  `episode.yaml` kèm SHA-256 (sh010 dùng đúng mẫu Richard duyệt; sh040 là
  ảnh tĩnh + CapCut, file motion ghi rõ không gen video).
- Manifest giọng sửa theo luật hiện hành: `mute_veo_native: false` (mute
  theo từng shot My, không mute toàn tập), `engine: Colab-TTS-clone`,
  `voice_preset: ThaoMy`, `voice_status: locked_by_user_2026_11_18`,
  policy ghi rõ sh050 để Veo tự sinh giọng Golden thử. Lưu ý: câu engine
  trong review ("clone ThaoMy (My) + Veo native trial (Golden sh050)")
  không dùng nguyên văn được vì validator chỉ nhận 3 tên engine
  (VieNeu-TTS / Colab-TTS-clone / clone ThaoMy (Colab)); phần trial Golden
  ghi ở policy + note trong manifest.
- Laugh Track 1 chốt dùng ở cuối tập (sh050 punchline + cắt đen), ghi vào
  manifest `sfx` (file `~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3`,
  Freesound LittleRainySeasons, CC BY).
- sh050 nhận điều khiển TV làm neo cho câu Netflix, không sửa frame đã duyệt.
- Đặt tên Ghost để sau (không chặn ep018).
- Ref phòng khách `aff0009-01-post.jpg` đã có file local tại
  `~/workspace/chuyen-nha-vy/art-images/christmas-2026-11-28/` — copy vào
  repo `input/references/aff0009-01-post.jpg` (433.772 byte, sha
  `edf26b20…`), thêm vào `image_sources` của sh015/sh020/sh030/sh050.
  sh010 (cửa nhà) không dùng ref này; sh040 để trống (nguồn frame giấy
  chưa rõ, không đoán).
- Cron gen sh010 09:35 đã cập nhật prompt theo đúng mẫu Richard duyệt + sửa
  dòng "sh015–sh050 chưa duyệt frame" (đã duyệt hết 30/11).
- Validator: `python3 06_automation/validate_episode.py
  05_episodes/ep018-don-hang-bi-an` exit 0. Lưu ý: `--stage generation`
  vẫn exit 1 vì `image_prompt` còn null cả 6 shot + `image_sources` trống
  ở sh040 — ngoài phạm vi review lần này, không chặn gen sh010 09:35 (cron
  chỉ chạy validator mặc định sau khi gen).
- Bước tiếp theo: gen sh010 09:35 theo cron (check credit trước); các shot
  còn lại gen sau khi sh010 có take duyệt.

## 2026-12-01 09:35–09:47 — Gen thử sh010 (cron ep018-gen-sh010-1-dec)

- Credit lúc kiểm tra 09:35: **50** (panel Flow: "50 tín dụng Google Flow",
  reset 09:32 ngày 3/12) — đủ 10cr nên gen luôn, không kẹt xác minh thiết bị.
  Không cần Richard bấm xác nhận trên iPhone lần này.
- Gen đúng 1 clip sh010, Frames-direct (không Ingredients, không Agent),
  frame sh010 đã duyệt sẵn trong project (không upload lại file),
  Veo 3.1 Lite, 9:16, 1 output, 10cr, prompt đúng mẫu Richard duyệt 1/12.
  Clip ID `9af04e98-f44b-41f7-a764-049a461405b5`,
  https://flow.google.com/project/42d4187f-4e5b-4d7c-aafc-bf82621178fd/edit/9af04e98-f44b-41f7-a764-049a461405b5
- **LƯU Ý: Flow không có chỗ chọn thời lượng** — composer cố định 8s nên
  clip ra **7.93s thay vì 6s** như kế hoạch (cắt còn 6s lúc dựng).
  `episode.yaml` vốn ghi `generation.duration_seconds: 8` nên khớp.
- Tải 1K (720p gốc, KHÔNG 1080p upscale), verify thật trên disk:
  `generated/sh010-take001.mp4`, 1.837.121 byte, sha
  `fc994459…`, ffprobe 720×1280, 24fps, h264 + AAC, 7.93s.
- QC take (Bee đo, mặt do Richard quyết):
  - Cửa/tay: cửa mở vào trong đúng chiều, tay rời tay nắm tự nhiên,
    không dính cửa, không xoay ngược; camera tĩnh.
  - Mặt: khớp frame đã duyệt qua các khung 1s/3s/5s/7s (váy đỏ, cổ Peter
    Pan trắng, tóc dài); có watermark Veo góc phải dưới (crop lúc dựng).
  - Thoại: Whisper base nghe "Ủa" [0.00–2.00] + "Mình có đặc gì đâu ta"
    [3.26–4.50] — đủ 7 từ đúng thứ tự ("đặc" là nhầm đồng âm đặt/đặc
    của Whisper), không vội/không cắt.
  - Giọng: nữ, nghe tự nhiên; có phải miền Bắc không thì Richard nghe
    bằng tai mới quyết (F0 không chứng minh được miền).
  - Không nhạc nền.
- Take ghi vào `episode.yaml` (status `needs_review`), validator mặc định
  exit 0. **CHỜ Richard duyệt take** — sh015–sh050 chưa gen, gen sau khi
  sh010 có take duyệt.

## 2026-12-02 — Dọn file trung gian ep018

- Richard xác nhận chủ động xóa 5 file thừa/trung gian trên máy: `input/frames/sh010-frame-v1.png`, `input/frames/sh010-frame-v2.png`, `generated/sh020-take001-dubbed.mp4`, `generated/sh020-take002.mp4`, `generated/sh020-take002-dubbed.mp4`.
- Đã cập nhật `episode.yaml` trỏ `sh020/take002` sang bản cắt 3s đã duyệt (`generated/sh020-take002-dubbed-cut3s.mp4`, sha256 `74b879c6…`) và ghi nhận việc dọn file.

## 2026-12-02 09:35–09:48 — Gen sh030 + sh050 take001 xong, chờ Richard duyệt

- Cron `ep018-gen-sh030-sh050-0212` chạy 09:35. Credit lúc kiểm tra 09:36: **50**
  (panel Flow: "50 tín dụng Google Flow", acc tinphim2016 PLUS, reset 09:32 3/12)
  — đủ 20cr nên gen luôn, không kẹt xác minh thiết bị.
- **Cài đặt âm thanh:** lúc bắt đầu, "Trả về video không có âm thanh" đang **ON**
  (sót từ sh020 take002 1/12 — lần đó chưa xác minh đã trả về OFF) — đã tắt OFF
  trước khi gen sh030, xác minh vẫn OFF sau khi tải xong sh050.
- **sh030 take001** (clip `d65eeac0…`, Veo 3.1 Lite, Frames-direct, Agent OFF,
  10cr, 7.93s, 720×1280, 24fps, 1K không upscale). Credit 50 → 40. File
  `generated/sh030-take001.mp4` (1.194.053 byte, sha `2f1f3ab2…`); ffprobe:
  h264 + AAC stereo 48kHz — CÓ audio track. Gen có tiếng ngay lần đầu, KHÔNG
  lỗi "Không tạo được âm thanh", không cần fallback im, không hoàn credit.
  Frame từ picker (asset `0fd9b3f3…`, bản dup 1/2 — project có 2 biến thể frame
  thùng gần giống nhau). Whisper base có prompt nghe đủ 8 từ "Ơ? Ai gửi chó
  cho mình thế này?" đúng thứ tự. QC (Bee tự soi frame): Golden ngồi trong
  thùng mở, nghiêng đầu về phía máy giữa clip, chớp mắt; KHÔNG chữ giả/nhãn
  trên thùng; máy tĩnh, không nhạc nền. LỖI: vệt sáng trắng hình sao
  (starburst) ở góc dưới phải suốt clip + watermark "Veo" góc dưới phải
  (crop lúc delivery). Giọng nữ miền Bắc chưa xác minh bằng tai — Richard
  quyết. Flow: `.../edit/d65eeac0-1d17-4ce2-87cf-58a26b2d2740`.
- **sh050 take001** (clip `6cdf1de2…`, Veo 3.1 Lite, Frames-direct, Agent OFF,
  10cr, 7.93s, 720×1280, 24fps, 1K không upscale). Credit 40 → 30. File
  `generated/sh050-take001.mp4` (1.138.630 byte, sha `50f95fce…`); ffprobe:
  h264 + AAC stereo 48kHz — CÓ audio track. Gen có tiếng ngay lần đầu, KHÔNG
  lỗi — **thử giọng Veo native cho Golden THÀNH CÔNG**: Whisper base có prompt
  nghe đúng 7 từ "Chị ơi, nhà mình có Netflix không?" [0.00–5.00]. Giọng nam
  trẻ miền Bắc hay không thì Richard nghe bằng tai mới quyết. Frame từ picker
  (bản dup 1/2 — project có 2 biến thể frame sofa gần giống nhau). QC (Bee tự
  soi frame): Golden nằm thoải mái trên sofa be, điều khiển TV cạnh chân
  trước, quay đầu về phía máy, mở miệng nói ~4s; máy tĩnh, không nhạc nền,
  không chữ giả. LỖI: vệt sáng trắng hình sao nhỏ ở góc dưới phải +
  watermark "Veo" góc dưới phải (crop lúc delivery). Flow:
  `.../edit/6cdf1de2-a5f6-4f7f-bccd-710700e4fdd8`.
- Cả 2 clip đều `status: needs_review` trong `episode.yaml`, validator mặc định
  exit 0. **CHỜ Richard duyệt mặt/giọng cả 2 clip.** Còn lại: sh040 là ảnh
  tĩnh (không gen video). Sau khi duyệt xong 2 clip này mới ráp master
  (sh010 lồng + sh020 cắt 3s đã duyệt, sh030, sh040 tĩnh, sh050).

## 2026-12-02 09:54 — Richard DUYỆT sh030 + sh050 take001 ("khá ổn")

- Cả 2 clip take001 DUYỆT (hình + giọng Veo native): status yaml →
  `accepted_editorial`.
- sh030: giọng Veo nữ miền Bắc giữ nguyên (Richard nghe duyệt) — không cần
  lồng clone cho shot này.
- sh050: giọng Veo native cho Golden giữ nguyên (Richard nghe duyệt) — thử
  giọng native THÀNH CÔNG, không cần fallback voice-over.
- sh020 nguồn ráp: CHỈ còn bản cắt 3s đã duyệt
  (`generated/sh020-take002-dubbed-cut3s.mp4`) — file gốc 8s + bản lồng đầy
  đủ đã dọn theo quy tắc backup 2/12 (Richard xóa trên máy, yaml đã trỏ
  take002 sang file cắt); lúc ráp dùng thẳng file cắt này, KHÔNG trim lại
  từ bản đầy đủ nữa (bản đầy đủ không còn).
- Còn chặn ráp master: **CHỜ Richard nghe duyệt bản lồng sh010 take003**
  (từ 1/12 13:49). sh040 là ảnh tĩnh, không gen video.

## 2026-12-02 11:48 — Richard DUYỆT bản lồng sh010 ("ok chấp nhận đc") → ĐỦ 5 SHOT, RÁP MASTER

- sh010 take003 dubbed DUYỆT (ghi vào episode.yaml take003 note).
- Cả 5 shot đã duyệt: sh010 lồng clone (7.85s), sh020 take002 cắt 3s,
  sh030 take001 (7.93s, tiếng Veo giữ), sh040 ảnh tĩnh 4s, sh050 take001
  (7.93s, tiếng Veo giữ).
- Ráp master v1 ngay theo luật repo (AGENTS.md + skill
  sitcom-flow-assembly): 1080×1920 30fps, hard cut, crop watermark Veo
  từng shot theo vị trí thực, phụ đề BasicCaptions boxed + .srt riêng,
  Laugh Track 1 ở cuối (sh050 punchline + cắt đen), không nhạc nền,
  manifest ghi đủ lệnh dựng + vùng crop + QC.

## 2026-12-02 05:15 — MASTER v1 XONG (1080p, 27.50s)

- Delivery: `delivery/ep018-master-1080p.mp4` sha256
  `cea5c787d54cb082433f285ae8e713c863486257e05ee0aa2361dc9aeaebf66e`,
  1080×1920 30fps H.264 yuv420p, AAC 48kHz stereo, 27.50s.
- SRT: `delivery/ep018-subtitles.srt` (4 cues; sh040 KHÔNG có cue — không
  có audio thoại ở v1). Script dựng: `edit/build_master_1080p.py`
  (adapt từ ep009 build_master_2k.py), log chạy
  `edit/build1080p/build-run.log`, báo cáo `edit/build1080p/build-report.md`.
- Nguồn (đều đã duyệt): sh010 take003 dubbed trim 6.0s; sh020 take002
  cắt 3s nguyên file; sh030 take001 trim 6.0s; sh040 ảnh tĩnh zoompan 4.0s
  (không chữ trên giấy, không audio); sh050 take001 full 7.93s.
  Video 27.00s (concat thực đo 27.00s, hơn 26.93s danh nghĩa 0.07s do
  AAC priming — lấy theo số đo thực) + 0.5s cắt đen = 27.50s.
- Crop watermark (Veo/Voo + sao ở góc dưới phải, đã kiểm từng clip;
  góc trên phải sạch cả 4): sh010 `crop=960:1707:60:0`; sh020/sh030/sh050
  `crop=640:1138:40:0`; sh040 pre-crop `crop=1333:2370:101:0` rồi zoompan
  1.00→1.12. Scale lanczos lên 1080×1920, 30fps, hard cut.
- Phụ đề: Remotion BasicCaptions boxed (không title card, accent #F59E0B),
  render CHUNKED 3 chunk (0-286, 287-573, 574-809), concurrency=1, muted,
  chrome-headless-shell 131 (đường dẫn đúng có thêm
  `chrome-headless-shell-linux64/` — lần chạy đầu fail vì thiếu đoạn này,
  đã sửa script). Whisper base chạy lại trên audio assembly, 23/23 từ
  khớp script, energy-refine; sh020 lấy timing từ dub đã biết
  (8.00-8.45s). Input ep017 ở Remotion public/ đã backup sang
  `public-ep017-1080p-backup`.
- Laugh Track 1: stem_start 23.48s, nghe rõ ~23.74s (từ cuối 23.59s +
  0.15s), gain 1.0, hết 25.58s; không nhạc nền. Loudnorm cuối
  I=-15.5:TP=-1.0:LRA=11, đo lại input_i -15.84.
- QC: ffprobe đúng spec; envelope từng shot đúng vị trí thoại, sh040 im,
  laugh đúng vùng, cắt đen 27.0-27.5s im + frame mean 0.0; contact sheet
  `edit/build1080p/qc-contact.png` (mid + trước/sau mỗi cut) — framing
  nguyên, phụ đề đúng chữ đúng lúc; Whisper transcript final khớp 3 câu
  thoại; SRT đã kiểm (4 cue, không overlap, tối đa 1 dòng/cue).
- CÒN TỒN TẠI (ghi rõ, không giấu):
  - sh010 còn vệt tia sáng mờ + chấm xanh nhỏ ở mép dưới; sh030 còn đầu
    sao trắng nhỏ (~15px) ở mép dưới — đã kiểm trên final
    (`edit/build1080p/qc/final-br-corners.png`). sh020/sh050 sạch.
  - sh040 im + không phụ đề ở v1: câu "Khoan... không cho đổi trả là
    sao?" chưa từng thu/lồng; chữ trên giấy không burn (CapCut sau).
    Muốn nghe câu này thì lồng clone cho v2.
- Manifest đã cập nhật (selected_takes 4 shot có take, crops, per-shot
  audio, sfx gain/placement, delivery sha, qc pass_with_notes).

## Master v2 — 2/12 (lệnh Richard 15:01: crop sâu hơn; giấy trắng không chữ; lồng thêm tiếng sh040)
- Lồng sh040: clone ThaoMyVeo, VieNeu v3 Turbo trên Colab T4 (session
  `ep018-dub-sh040`, đã tạo/dùng/dừng, slot đã trả). TTS
  `~/workspace/colab-t4-test/ep018-dub-sh040/thaomy-ep018-sh040.wav`
  2.88s, 48kHz mono; "Khoan..." 0.10-0.45s, pause "..." ~0.5s,
  "không cho đổi trả là sao?" 1.00-2.40s. Segment
  `edit/wordalign-sh040/sh040-segment-audio.wav` (sha
  `116bcdd463515292c65c6f3938b7eede04ceec124c9bee655a29cebf9eaa75b8`,
  48kHz stereo, đúng 4.00s, peak 0.934): line onset ~0.40s, hết ~2.75s,
  beat cuối ~1.25s, gain +4dB, không atempo, dry clone (still vốn im,
  không có tiếng gốc để mute). Script `edit/build_wordalign_sh040.py`,
  báo cáo `edit/dub-qc-ep018-sh040.md` + `edit/wordalign-sh040-report.md`.
  QC: envelope chỉ có tiếng 0.4-2.7s; Whisper có prompt nghe đủ 7 từ
  đúng thứ tự; không prompt nghe 6/7 ("Khoan" → "Hoàng", artifact đã
  biết như sh010). Lưu ý: downmix stereo→mono bằng `ffmpeg -ac 1` đọc
  peak 1.32 do scale √2 — file stereo gốc không clip, dùng stereo as-is.
- Crop sâu (đo từ frame nguồn, không đoán mắt): sh010 chấm xanh
  y 1622-1635 + tia sáng core y 1682-1799 (đầu mờ ~1643) → crop mới
  `crop=906:1610:87:0` (đáy 1610); sh030 đầu sao trắng y 1115-1127 →
  `crop=619:1100:50:0` (đáy 1100). sh020/sh050 giữ crop v1 (sạch).
  Kiểm trên final: đáy 100 hàng bright>200 = 0, blue-dot = 0 ở sh010
  t=3s và sh030 t=12s. Không cắt mặt/tay/đạo cụ.
- Chữ giấy burn vào v2 (5 dòng theo script.md, thay bước CapCut):
  ĐƠN HÀNG ĐẶC BIỆT / Sản phẩm: 01 Golden Retriever. / Bảo hành:
  Trọn đời. / Đổi trả: Không hỗ trợ. / Chúc quý khách may mắn!
  DejaVu Sans 31px (L1 bold), pitch 42, cx 910, y0 1730 (tọa độ
  pre-crop), màu #1a1a1a. ĐÃ KIỂM: chữ đủ 5 dòng trên giấy, dấu đúng,
  font cuối ~25px (z=1.00) đến ~28px (z=1.12), xem frame 15.3/17.0/18.7s.
  LƯU Ý ĐỘ LỆCH (ghi rõ để Richard veto): brief bảo burn SAU crop/
  zoompan trên frame cuối, nhưng đo hình học chứng minh không thể —
  giao của tờ giấy qua zoom 1.00→1.12 chỉ là lens chéo cao ~90-150px,
  5 dòng cần ~200px ngay cả ở font 24 (đo: không fit ở font≥24, margin 0).
  Nên chữ burn TRƯỚC zoompan, lên pre-crop, rồi zoom cùng tờ giấy:
  chữ luôn nằm trên giấy ở mọi mức zoom. Muốn chữ to hơn thì phải
  reframe (crop chặt vào tờ giấy) — chưa làm. Lúc ~17.0s caption boxed
  "TRẢ LÀ SAO?" đè lên chữ giấy một thoáng khi đang nói (hành vi phụ đề
  bình thường); chữ giấy hiện đủ ở đầu (15.3s) và cuối (18.7s) đoạn.
- Build: `edit/build_master_1080p_v2.py`, chạy bằng
  `~/MoneyPrinterTurbo/.venv/bin/python` (python3 hệ thống thiếu
  faster-whisper — lần chạy đầu chết ở stage 2 với ModuleNotFoundError,
  đã ghi vào docstring script). Vẫn pipeline v1: 5 segment, concat
  filter, loudnorm I=-15.5:TP=-1.0:LRA=11, Remotion BasicCaptions boxed
  chunked 3 chunk (0-286, 287-573, 574-809), concurrency=1, muted,
  chrome-headless-shell 131; Laugh Track 1 stem_start 23.46s, nghe rõ
  ~23.72s, hết 25.56s; không nhạc nền; hard cut.
- Giao v2: `delivery/ep018-master-1080p-v2.mp4` (sha
  `99ff2b2b2196fdd388d23e22fdb58c01fea112bb15625dd4b956b0828df57ded`,
  **27.50s**, 1080×1920 30fps, H.264 yuv420p, AAC 48kHz stereo) +
  `delivery/ep018-subtitles-v2.srt` (5 cue, sh040 15.44-17.73
  "Khoan... không cho đổi trả là sao?"). v1 giữ nguyên, không ghi đè.
- QC v2: ffprobe đúng spec; Whisper trên assembly 30/30 từ (sh040 7/7,
  "Khoan" nghe thành "Hoàng" p=0.52 — caption lấy từ script nên vẫn
  đúng chữ); envelope từng shot đúng vị trí thoại, sh040 chỉ có tiếng
  15.4-17.7s; frame mean 107-146, cắt đen 27.0-27.5s mean 0.0; contact
  sheet `edit/build1080p-v2/qc-contact.png`; SRT đã kiểm (5 cue, không
  overlap, tối đa 1 dòng/cue). QC pass_with_notes (ghi chú: caption đè
  chữ giấy thoáng qua lúc 17.0s + độ lệch burn-trước-zoom ở trên).
- Manifest đã cập nhật (crops v2, sh040 dub + paper text, sfx 23.46/23.72/25.56,
  delivery v2 sha, qc pass_with_notes; revision giữ 1 theo episode.yaml).
- Chờ Richard nghe/xem v2 (giọng lồng sh040 + chữ giấy + crop sâu).

## 2026-12-04 19:30 — Ghim ep019 lên TikTok: video ĐÃ LÊN SÓNG, nhưng TikTok web KHÔNG có nút ghim — chờ Richard ghim bằng app điện thoại

- Video ĐÃ LÊN SÓNG đúng giờ: TikTok @chuyennhathaomy, video ID
  7714677262049905921 (đúng ID lúc hẹn), đăng 19:00 4/12, dài 00:27
  (~27.5s), 6 view lúc kiểm 19:29. URL:
  https://www.tiktok.com/@chuyennhathaomy/video/7714677262049905921.
  Nội dung đã xác minh: Golden trong thùng carton, My váy đỏ, câu "Nhà
  mình có Netflix không?". Caption: "Tự nhiên nhận được một đơn hàng
  không hề đặt. Mở ra thì dễ thương lắm, mỗi tội không cho đổi trả...
  Chắc từ nay nhà có thêm một ông chủ rồi. 🐶" + hashtag
  #ChuyenNhaThaoMy #GoldenRetriever #DonHangBiAn #AIShorts #FunnyDogs.
- GHIM KHÔNG LÀM ĐƯỢC TRÊN WEB: đã kiểm đủ 3 chỗ — menu "..." trên
  trang video (chỉ có Privacy settings + Delete), menu "..." Actions
  trong TikTok Studio > Posts (chỉ Download + Delete), trang edit bài
  trong Studio (chỉ Caption/Cover/Location/Settings, không có mục ghim).
  Không bấm lung tung, không đổi gì trên tài khoản.
- 3 slot ghim ĐANG ĐẦY (0 slot trống):
  (1) 7709931957366377735 "Tôi hẹn với người tôi thích nhất. Là tôi. 😌"
  — 291 view; (2) 7709707638719778066 "Em muốn hẹn hò với anh. Không
  phải hẹn hò với mẹ anh." — 272 view; (3) 7710391308421958920 "Không
  có thì khỏi cần. 😌" — 280 view.
- KHÔNG bỏ ghim video nào: dù Richard đã cho phép bỏ ghim (18:31 4/12),
  bỏ ghim lúc này chỉ mất 1 video đang ghim mà không ghim được ep019
  vào — nên giữ nguyên cả 3.
- Xác minh cuối 19:33: reload trang profile, 3 video trên vẫn "Pinned",
  ep019 vẫn chưa ghim.
- CÒN LẠI — Richard ghim bằng app TikTok trên điện thoại: mở video ep019
  (link trên) → menu "..." → Pin; vì hết slot nên bỏ ghim 1 trong 3 video
  trên trước (đã được phép 18:31). Đây là video Báo thứ 1 trong 3 video
  sẽ ghim (ep020 tối mai 5/12, ep021 sau khi đăng).
- Lưu ý: lúc 19:32 mở trực tiếp URL 1 video đang ghim bị lỗi 403 thoáng
  qua; reload profile ngay sau đó bình thường.

## 07/12/2026 — Dọn backup theo yêu cầu Richard

- Đã xóa 51 file dư (47959704 byte). Danh sách, SHA-256 và lý do từng file tại `00_docs/cleanup-all-episodes-2026-12-07.json`.
- Giữ nguồn/frame đang khai báo, clip nguồn take chọn ở độ phân giải cao và bản lồng cần dùng, hồ sơ chữ và nguồn dùng chung. Phần chưa xác minh giữ lại theo danh sách trong báo cáo.
- Đường dẫn lịch sử ở manifest/lệnh dựng/báo cáo được giữ để truy vết; tài sản đã dọn tra theo inventory, không tự khôi phục.
