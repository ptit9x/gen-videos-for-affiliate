# Work log — ep027-nhan-chung

## 09/12/2026 — Chuẩn bị gói bàn giao Muse

Theo yêu cầu Richard: không điều khiển Flow trực tiếp, chuẩn bị prompt + tài liệu để Muse làm. Đã lập: `episode.yaml` (schema 2, 6 shot, approved_for_generation=false, frame_status=pending_review, flow_project=null); 12 prompt `input/prompts/` (6 image + 6 motion, tiếng Việt, theo template ep026); references copy từ ep026 — 5 hash khớp 100% manifest ep026 (đối soát bằng shasum); `production/muse-handoff.md` (thứ tự dựng frame từ 5 frame ep026 đã duyệt 23:54 08/12, cổng duyệt luật 26/11, giới hạn sửa ảnh ~3 lượt); tracker thêm dòng ep027 `ready_for_muse`, chưa phân công Muse. LƯU Ý: validator `06_automation/validate_episode.py` chưa chạy được trên máy này (thiếu jsonschema/pyyaml, venv tạo không thành công) — cấu trúc mirror ep026 nhưng CHƯA qua validator. Chưa tạo frame/media.

## 09/12/2026 — Richard duyệt r04

Richard duyệt trong chat sau khi xem cấu trúc r04 + hook siết. Trạng thái: thoại/premise đã duyệt; frame, trang phục-frame và gen chưa duyệt — bước tiếp theo tra sổ `00_docs/flow-frame-locations.csv` + `REGISTRY.md`, dựng/trình từng frame trước gen (luật 26/11). Chiến lược `00_docs/content-strategy-2026-12-09.md` vẫn ghi đề xuất (chưa có câu duyệt riêng cho tài liệu này).

## 09/12/2026 — R04: sửa nhịp sau phản hồi Richard "r03 nhạt"

Richard nhận xét r03 chưa thấy hay, nghi nhạt. Chẩn đoán: bí ẩn chết từ giây đầu (thấy dép dưới cằm ngay khi đọc hình), sh020–030 nhại lại một lời đòi đồ, My thắng quá dễ, không có beat để share. R04 đổi cấu trúc: bắt quả tang ngay giây đầu (Báo nằm trên kho đồ của My ở cửa), escalation 3 phản đòn của Báo (từ chối hối lộ gân bò → ôm cả kho khi bị đếm → giữ chặt nhất chiếc dép rách My định vứt), twist đổi màu sang cú ấm, My đầu hàng ("Kho này phê duyệt") rồi chốt câu hỏi hai vế "lấy lại hay cho hẳn". Lưu r03 tại `prep/before-r04/script.md`. Siết hook cùng ngày theo phản hồi Richard "cần hook 2 giây đầu đủ mạnh": sh010 đổi thành "Bị mất đồ bốn lần trong tháng. Trộm là người trong nhà." — giây 0–2 là số liệu + bị phạm tội, nửa cú cười (thủ phạm là chó) do hình trong cùng frame giơ, kèm ràng buộc trim đầu dựng thẳng vào khung mở màn. Chưa tạo frame/media; r04 chờ duyệt.

## 09/12/2026 — Viết lại r03 theo chiến lược sau scan 08/12

Richard báo videos flop, yêu cầu chiến lược cho các tập tiếp theo, viết lại ep027, trang phục giữ nguyên ep026. Đã lập `00_docs/content-strategy-2026-12-09.md` (đề xuất chờ duyệt) và viết lại script thành r03: bỏ toàn bộ thoại Báo (r02 lồng clone 5 shot — đúng dạng scan 08/12 chấm 1–3 views TikTok), chuyển My solo 6 shot ~33s, hook số tiền 189 nghìn trong 2 giây đầu, twist chuyển sang diễn xuất của Báo (ôm dép ở sh040), kết bằng câu hỏi hai vế cho người xem. Lưu r02 tại `prep/before-r03/script.md`. Lập `wardrobe.md`: váy SANJOLI trắng giữ nguyên ep026 theo chỉ định Richard. Chưa tạo frame/prompt/media; kịch bản r03 và chiến lược chờ duyệt.

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 42s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Trang phục chốt kem + sửa wardrobe theo r04 (Bee)

Richard chốt kem 15:32 09/12 (thay chỉ định trắng trong r04). Đã sửa: wardrobe.md (váy SANJOLI kem, ref ep002-sanjoli-kem sha 214c8c45…, đạo cụ đống 4 món theo r04 thay mô tả đôi dép cũ), script.md (3 chỗ trắng → kem), 6 image prompt (trắng → kem, ref kem), episode.yaml (script_note + image_sources kem + sha image_prompt tính lại, verify PASS), muse-handoff.md (váy kem), tracker (váy kem). Ref trắng đã xóa khỏi input/references của ep027. Thoại r04 không đổi. Tiếp theo: làm 6 frame theo handoff, gốc 5 frame ep026 đã duyệt, trình Richard duyệt từng frame trước khi gen clip.

## 09/12/2026 — 6 frame v1 về từ Flow, chờ Richard duyệt (Bee)

Browser Flow acc milo (PRO, panel hiện 790cr) làm xong 15:35–15:51, 0cr/ảnh (Nano Banana 2.1). Project mới 'CNTM · EP027 · Nhân Chứng' https://flow.google.com/project/f9d022c6-d628-4c99-b1a6-370544de8376; chuỗi sh010–sh030–sh050–sh060 cùng 1 asset history https://flow.google.com/project/f9d022c6-d628-4c99-b1a6-370544de8376/edit/3e15da7c-0ed4-4c4a-b3cb-0b830f7f186f, sh040 asset riêng https://flow.google.com/project/f9d022c6-d628-4c99-b1a6-370544de8376/edit/ef183c0a-f8a1-443b-9c05-afcf7078d52f. Ref váy kem đã upload vào project. sh010 gen lần đầu fail 'unusual activity' (0cr), thử lại được. Không gen clip, không Agent, không xóa gì.
File đã về input/frames/ (768×1376, sha khớp bản tải): sh010 e344c290…, sh020 1d450456…, sh030 828d1598…, sh040 2054bef3…, sh050 ca595b3d…, sh060 33294964….
QC của Bee trên file tải về (mặt do Richard quyết): váy kem đúng cả 6; mặt/tóc My nhất quán qua 6 frame; góc trên phải sạch, không badge AI. 3 lệch cần Richard xem: (1) vết sáng trắng hình sao ở góc dưới phải, CÓ trong file cả 6 frame (thừa hưởng từ frame gốc ep026, cũng có vết này) — giữ hay crop lúc dựng; (2) sh050/sh060 Báo NGẬM dép rách trong miệng thay vì gác cằm như prompt, và dép rách xám xuất hiện 2 chiếc (1 trong miệng, 1 trên thảm) — tay My ở sh050 đang chạm vào chiếc trong miệng; (3) sh010–sh030 Báo nằm CẠNH đống (chân chạm vào) chứ không nằm giữa/trên đống như script. episode.yaml first_frame vẫn null, frame_status pending_review — chỉ điền + commit sau khi Richard duyệt từng frame.

## 09/12/2026 — 5/6 frame v2 về, sh060 fail cổng Flow, đang thử lại (Bee)

17:20 Richard chốt làm lại TẤT CẢ (góc 3/4 cúi dễ sai mặt; sh060 v1 cũng không giống). Làm lại v2 17:20–17:44, 0cr/ảnh, ref mặt v002 đã upload vào project làm ingredient. Về 5/6, file trong input/frames/ (sha khớp bản tải): sh010 v2 6b5047e8…, sh020 v2 91d6ec96…, sh030 v2 b360fe06…, sh040 v2 21966617…, sh050 v2 f1087be0….
QC của Bee trên file: mặt đã xoay thẳng về máy cả 5 (mắt nhìn máy); sh030 v2 sạch nhất (đống đủ 4 món, Báo nằm trên đống); sh040 v2 giữ nguyên tư thế ôm đống, đủ 4 món. 3 lệch còn: (1) vết sáng trắng hình sao góc dưới phải VẪN CÓ trong file cả 5 v2 — thử xóa 3 lần ở sh010 vẫn bị model vẽ lại, coi như không xóa được bằng edit, chỉ còn crop lúc dựng; (2) sh010/sh020 v2: sửa 'Báo nằm trên đống' kéo theo 1 chiếc sneaker trắng lọt vào giữa đống (đống nhìn thành 5–6 món), sh020 Báo cúi đầu ngửi đống, lược My cầm đặt trên lưng chó; (3) sh050 v2: chỉ còn 1 dép rách, tay My đã rời ra, NHƯNG mõm Báo vẫn dúi vào dép (giống ngậm/ngửi) chứ chưa rõ là gác cằm, lược gỗ không thấy trong khung. sh060 v2 FAIL 3 lần cổng 'unusual activity' (0cr, không có file) — đang thử lại task riêng (chờ 3–5 phút giữa lần nếu cổng chặn). Mặt do Richard quyết; chưa gen clip, first_frame vẫn null.

## 09/12/2026 — sh010 v3 thử xong (giữ góc 3/4, chỉ thay mặt) (Bee)

v2 bị Richard reject 17:46 (mặt xoay về máy bị méo, không giống). Đổi cách: sh010 v3 làm từ v1 gốc, giữ nguyên góc 3/4 cúi xuống, chỉ thay mặt bằng mặt v002, không xoay — xong ngay lần đầu, 0cr, file input/frames/sh010-frame-v3.png (sha 979f9d8f…). QC của Bee: mặt nhìn tự nhiên, không méo, môi hồng nhạt + mặt dài hơn v1 (v1 son đỏ, mặt tròn hơn); đống đủ 4 món; góc trên phải sạch; vết sao góc dưới phải vẫn còn. 2 lưu ý: mắt My cúi gần như nhắm nên khó soi mắt; đầu Báo ngẩng lên nhìn My (v1 cúi xuống đống) — đổi nhỏ nhưng hợp cảnh phát hiện. Task thử lại sh060 v2 (cách xoay mặt cũ) đã dừng vì phương pháp đó bị reject — nếu Flow kịp gen 1 version thì cũng không dùng. CHỜ Richard xem mặt v3: đúng thì làm tiếp sh020/sh030/sh050/sh060 v3 cùng cách (sh040 không có mặt, giữ v2), sai thì dừng hẳn chờ hướng khác.

## 09/12/2026 — 4 frame v3 về, sh020/sh030 sạch, sh050/sh060 thừa 1 món (Bee)

18:25–18:36, 0cr/ảnh, cách v3 đã duyệt (giữ góc, chỉ thay mặt v002). File trong input/frames/ (sha khớp bản tải): sh020 v3 f8a1fe10…, sh030 v3 970affbf…, sh050 v3 080b8284…, sh060 v3 cfd8e0a8…. QC của Bee trên file (mặt do Richard quyết): mặt 4 shot nhất quán với sh010 v3, không méo; sh020/sh030 đống đủ 4 món, sạch. 2 lệch: (1) sh050 v3: gác cằm đúng, chỉ 1 dép rách, tay không chạm — NHƯNG tất trắng xuất hiện 2 chiếc (1 nằm dài + 1 vo tròn), đống thành 5 món (soi crop phóng to xác nhận, báo cáo worker ghi 'đủ 4' là sai); (2) sh060 v3: mặt giữ góc gần chính diện như v1, gác cằm đúng, chỉ 1 dép rách — NHƯNG trên thảm lòi thêm 1 chiếc dép xanh navy, đống thành 5 món. Vết sao góc dưới phải vẫn còn cả 4 (không xóa được bằng edit). CHỜ Richard: duyệt 4 cái này luôn, hay sửa tiếp 2 lỗi thừa món (1 lần sửa nhỏ mỗi cái, có rủi ro sửa lại làm hỏng mặt/gác cằm).

## 09/12/2026 — sh020 v3 DUYỆT, 3 shot còn lại chưa ok (Bee)

Richard duyệt sh020 v3 (tin nhắn 18:46) — đã ghi episode.yaml (first_frame v3, sha f8a1fe10…, asset 3e15da7c…) + commit/push 2190d40; sh020 v1 đã xóa local. sh030/sh050/sh060 CHƯA ok theo Richard — chưa rõ lỗi cụ thể ở sh030 (Bee thấy sạch); sh050 thừa 1 tất, sh060 thừa dép navy (đã biết). CHỜ Richard nói rõ chỗ chưa ok (mặt hay đống) rồi mới sửa tiếp. sh040 giữ v1, chưa trình riêng.

## 09/12/2026 — Richard: gen lại 3 shot còn lại với máy đối diện My (Bee)

18:47 Richard: 'Gen lại hoặc làm bối cảnh đối diện ThaoMy cho đỡ nhầm mặt' (sh030/sh050/sh060 vẫn chưa ok). Đang gen lại v4 cho 3 shot: máy quay đối diện My, mặt nhìn thẳng máy, dựng tươi từ ref v002 ngay từ đầu (KHÔNG xoay mặt từ frame 3/4 như v2 — cách đó đã méo). Giữ nguyên hành động + đống đúng 4 món + sh050/sh060 gác cằm 1 dép rách. sh040 (chỉ có chó) giữ v1, chưa trình riêng.

## 09/12/2026 — 3 frame v4 về (máy đối diện), chờ duyệt (Bee)

18:47–18:56, gen tươi 0cr/ảnh, dựng từ mặt v002 ngay từ đầu, máy đối diện My (không xoay mặt từ frame 3/4). File trong input/frames/ (sha khớp bản tải): sh030 v4 5df37126…, sh050 v4 9281aa53…, sh060 v4 b35f1c7d…. QC của Bee trên file (mặt do Richard quyết): mặt cả 3 nhìn thẳng máy, không méo, nhất quán với nhau; đống đủ 4 món cả 3; sh050/sh060 gác cằm đúng, chỉ 1 dép rách. Lưu ý: (1) sh030 v4 góc máy đổi hẳn sang đối diện (cửa sang phải, đống xếp thành hàng ngay ngắn trước mặt) — khác hẳn sh010/sh020 quay nghiêng, cắt sang sẽ thấy đổi góc; (2) sh050 v4 lược gỗ nằm rời dưới thảm, không nằm trong đống trên thảm; (3) vết sao trắng góc dưới phải vẫn còn ở sh030/sh050 (sh060 không thấy rõ). sh040 giữ v1, chưa trình riêng.

## 09/12/2026 — sh050 + sh060 v4 DUYỆT, sh030 v4 reject, đang gen v5 (Bee)

19:09 Richard duyệt sh050 v4 + sh060 v4, sh030 v4 'vẫn ko giống'. Đã ghi episode.yaml (sh050 v4 sha 9281aa53…, asset aff5417f…; sh060 v4 sha b35f1c7d…, asset 43bb4743…) + commit/push 19c70cf; file v1/v3 thừa của sh050/sh060 và v3/v4 của sh030 đã xóa local (giữ sh030 v1 làm gốc). sh030 v5 đang gen lại tươi, mặt đối diện, nhấn khớp đúng mặt các shot đã duyệt (môi hồng nhạt, mặt oval dài, mày cong) — v4 mặt tròn hơn + môi đỏ hơn. sh040 v1 vẫn chưa trình riêng.

## 09/12/2026 — sh030 v5 về, chờ duyệt (Bee)

19:10–19:12, gen tươi 0cr, mặt đối diện, nhấn khớp mặt các shot đã duyệt (môi hồng nhạt, mặt oval dài, mày cong). File input/frames/sh030-frame-v5.png (sha 5ec8ca98…). QC của Bee trên file (mặt do Richard quyết): mặt nhìn thẳng máy, cười nhẹ môi khép, giống mặt các shot đã duyệt hơn v4 (v4 mặt tròn hơn, môi đỏ hơn); đống đủ 4 món xếp hàng trước mặt; Báo nằm cạnh nhìn máy; góc trên phải sạch; hành lang về đúng hướng cũ (cửa trái) như sh010/sh020 — không bị lật như v4. Lưu ý: vết sao trắng vẫn còn ở góc dưới phải; ngón tay hơi mềm khi soi kỹ.

## 09/12/2026 — sh030 dùng chung frame sh050, sh040 v1 soi lại có lỗi (Bee)

19:13 Richard: sh030 v5 'ko giống, đung luôn sh050 làm 2 sh'. Đã ghi episode.yaml: sh030 first_frame = sh050-frame-v4.png (sha 9281aa53…, asset aff5417f…), approved_for_generation true + commit/push (xem log). sh030 v1/v5 đã xóa local (không còn cần). HẬU QUẢ cần nói rõ với Richard: sh030 sẽ thấy Báo gác cằm trên dép rách sớm hơn kịch bản 1 shot (đó là beat sh050), và hình sh030/sh050 gần như giống nhau, chỉ khác thoại + motion. sh040 v1: soi lại bằng crop phóng to thấy THỪA 1 dép nâu — có 2 chiếc (1 kẹp dưới cằm Báo, 1 dưới chân trước phải), đống thành 5 món thay vì 4; dép nâu kẹp dưới cằm chứ không ngậm trong miệng. Đã trình cho Richard kèm lỗi, chờ chốt duyệt nguyên hay sửa.

## 09/12/2026 — sh040 v1 DUYỆT nguyên, đủ 6 frame (Bee)

19:42 Richard duyệt sh040 v1 nguyên (chấp nhận thừa 1 dép nâu, đống 5 món). Đã ghi episode.yaml (first_frame v1, sha 2054bef3…, asset ef183c0a…) + commit/push (xem log). CẢ 6 FRAME ĐÃ DUYỆT: sh010 v3, sh020 v3, sh030 = frame sh050 v4 dùng chung, sh040 v1, sh050 v4, sh060 v4. CHƯA gen clip — chờ Richard lệnh gen 6 clip Veo 3.1 Lite (60cr, acc milo còn ~790cr).

## 09/12/2026 — Richard lệnh gen 6 clip, đang chạy (Bee)

19:50 Richard: 'có'. Đang gen 6 clip Veo 3.1 Lite, Frames-direct, 8s, 10cr/clip = 60cr, prompt motion nguyên văn từ input/prompts/ (sh030 dùng chung frame sh050 v4 theo lệnh Richard). 1 attempt/shot, fail thì báo, không retry. Chờ kết quả về QC từng clip (thoại 'bốn' sh010, pacing sh030/sh060, timing ôm đống sh040).

## 09/12/2026 — 6 clip take001 về, QC của Bee: 2 giữ được, 4 phải gen lại (Bee)

19:51–20:11, 6 clip Veo 3.1 Lite Frames-direct 8s, 60cr (acc milo 840 → 780). File trong generated/ (sha đã ghi episode.yaml + commit/push, xem log). QC CỦA BEE TRÊN FILE (không tin báo worker — báo sai 2 chỗ): aHash frame 0 vs frame duyệt: sh010 37/256, sh020 24/256, sh030 1/256, sh040 4/256, sh050 1/256, sh060 65/256. sh010/sh020 Veo BỎ QUA frame đầu — cảnh khác hẳn (My ngồi xổm, đống có sneaker trắng + dép navy, Báo ngậm dép xám). sh060 Veo đổi tư thế (ngồi xổm gối lên thay vì ngồi xếp chân) + thêm 1 tất trắng. sh040 giữ frame lúc đầu nhưng nền trôi thành đèn nháy + mặt/tóc người lạ lọt góc phải trên (~2s) + Báo nhai/liếm dép nâu nửa sau clip (prompt cấm nhai). sh030 giữ frame, Báo quay mặt đi đúng prompt. sh050 giữ frame nhưng thừa âm 'Hơi' đầu câu (Whisper 2 lần đều nghe) + tay My nhấc dép rách lên giữa clip (chỉ được khựng tay). Thoại: sh010 'bốn' đủ, sh020 đủ 2 câu (câu sau kết ~7s), sh030/sh040 đủ, sh060 chỗ 'bị chó giữ — bạn lấy lại' nhòe cả 2 lần nghe. Đuôi 6 clip đều không có outro lạ (sh020 đuôi ồn là do câu thoại thứ 2). Kết luận Bee: REJECT sh010/sh020/sh040/sh060, needs_review sh030/sh050 — CHỜ Richard xem clip + chốt gen lại 4 clip (40cr) hay không, và sh050 giữ hay gen lại cùng.

## 09/12/2026 — Richard: gen lại 2 shot đầu, mặt không giống (Bee)

20:32 Richard nhắn 'gen lại 3 sh đầu' rồi sửa thành 'gen lại 2 sh đầu mặt ko giống' — chốt 2 shot: sh010 + sh020 take002 (20cr). Chỉ gen 2 shot này, không đụng sh040/sh060/sh050. Đã giao browser kèm yêu cầu kiểm frame đầu khớp frame duyệt trước khi tải (take001 bỏ qua frame, aHash 37/24). Chờ kết quả về QC lại.

## 09/12/2026 — Richard duyệt sh030/sh040/sh050 giọng nguyên, sh060 giọng lồng (Bee)

20:33 Richard: duyệt sh030, sh040, sh050 lấy giọng nguyên; sh060 giọng lồng. Đã ghi episode.yaml takes: sh030/sh040/sh050/sh060 accepted_editorial + commit/push (xem log). Giọng: sh030/sh040/sh050 giữ tiếng Veo; sh060 tắt hẳn tiếng Veo, lồng clone ThaoMy ở tốc độ tự nhiên (không kéo quá 1.15x) — làm sau khi take002 sh010/sh020 về, trình riêng clip lồng cho Richard duyệt trước khi dựng master. sh010/sh020 take002 đang gen (browser task trên máy Richard). Lưu ý đã ghi: sh040 duyệt nguyên dù còn lỗi nền trôi + mặt lạ lọt góc + Báo nhai dép; sh050 duyệt nguyên dù còn thừa âm Hơi + nhấc dép.

## 09/12/2026 — sh010/sh020 take002 về, Veo bỏ qua frame LẦN 2 (Bee)

20:33–20:45, 2 clip Veo 3.1 Lite, 20cr (acc milo 780 → 760). File trong generated/ (sha đã ghi episode.yaml + commit/push, xem log). QC CỦA BEE TRÊN FILE: aHash frame 0 vs frame duyệt sh010 38/256, sh020 24/256 — y hệt take001, cảnh sai y hệt (ngồi xổm, sneaker trắng + dép navy, Báo ngậm dép xám). Bên gen báo 'PASSED, khớp frame' là SAI — mô tả của nó chính là cảnh sai, không phải frame duyệt. Thoại: sh010 đủ 1 lần (đuôi -43.1dB, KHÔNG có lần nói thứ 2 như bên gen báo — đó là loop player); sh020 đủ 2 câu. Kết luận Bee: REJECT cả 2 take002 — Veo bỏ qua frame kiểu DETERMINISTIC (2 lần y hệt, giống vụ sh090 ep026). Chờ Richard chọn hướng: (A) gen take003 y nguyên, (B) làm lại frame sh010/sh020 kiểu đối diện như sh030/sh050 rồi gen lại, (C) dùng luôn take002.

## 09/12/2026 — Richard chọn B: làm lại frame sh010/sh020 kiểu đối diện (Bee)

21:05 Richard chọn B. Đang gen lại sh010 v4 + sh020 v4 tươi, máy đối diện, mặt nhìn thẳng máy (cùng cách sh030/sh050 đã giữ được frame), đống đúng 4 món, Báo miệng trống. Frame mới PHẢI chờ Richard duyệt rồi mới gen clip lại — không gen clip trước. sh010 v3/sh020 v3 vẫn đang là frame duyệt trong episode.yaml cho tới khi frame mới được duyệt thay.

## 09/12/2026 — sh020 v4 về (chờ duyệt), sh010 v4 fail gen, đang sửa bản attempt-1 (Bee)

21:05–21:18, gen tươi 0cr. sh020 v4 VỀ (input/frames/sh020-frame-v4.png, sha e0a6d9c3…): mặt đối diện, môi hồng nhạt, cầm lược, đống đủ 4 món (lược trên tay + dép nâu + tất + dép rách), Báo miệng trống, góc trên phải sạch; lưu ý dép rách nằm dưới thảm (không trên thảm). CHỜ Richard duyệt. sh010 v4 FAIL sau 3 lần: attempt-1 ra frame mặt đúng nhưng đống 5 món (2 tất); attempt 2-3 chết ở 99% 'unusual activity' (nghi rate limit, cần cooldown). Đang sửa attempt-1 bằng 1 edit: bỏ đúng 1 chiếc tất, giữ nguyên còn lại (tối đa 2 lần, gặp block thì dừng báo cooldown).

## 09/12/2026 — sh010 v4 edit bị Flow chặn 'unusual activity', chờ cooldown (Bee)

21:18–21:19, edit bỏ 1 tất ở frame sh010 v4 attempt-1 chết sau ~13s vì Flow báo 'unusual activity' (không trừ credit) — cùng block đã fail 2 lần gen tươi trước đó. Đã dừng đúng lệnh (không retry). Task đã chuyển sang cloud browser khác chạy tiếp; chờ kết quả về. Frame gốc attempt-1 vẫn còn trong project (asset cee6fb09…), chưa sửa, vẫn 5 món.

## 09/12/2026 — sh010 v4 sửa xong (chờ duyệt cùng sh020 v4) (Bee)

21:20, edit lần 2 trên browser khác THÀNH CÔNG, không còn block. sh010 v4 (input/frames/sh010-frame-v4.png, sha 975cb49a…): bỏ đúng 1 tất, đống đủ 4 món (dép nâu + 1 tất + lược + dép rách), mặt cúi nhìn xuống đúng kịch bản, Báo miệng trống, góc trên phải sạch. Lưu ý tao soi thấy: (1) My đang đi giày bệt trắng (trên chân, không phải trong đống); (2) có 1 chiếc giày tối màu nằm ở mép cửa sau chân trái My; (3) đốm sáng trắng góc dưới phải vẫn còn, khá rõ. CHỜ Richard duyệt sh010 v4 + sh020 v4 rồi mới gen clip lại.

## 09/12/2026 — Richard duyệt sh010 v4, lệnh gen cả 2 (Bee)

21:58 Richard: 'duyệt sh010 v4 thôi'. 21:58:42 'gen cho cả hai đi' → gen sh010 take003 từ v4 (frame ĐÃ duyệt) + sh020 take003 từ v4 (frame CHƯA duyệt riêng — gen theo lệnh 'gen cả hai', duyệt frame sh020 v4 chờ xem clip). episode.yaml đã đổi first_frame cả 2 sang v4 (sh010 asset cee6fb09…, sh020 asset 3ea48cb7…). LƯU Ý: git pull/push đang lỗi SSH ('Please make sure you have the correct access rights') — commit local trước, push sau khi remote thông lại. Không phải lỗi repo local (HEAD vẫn a7413c9).

## 09/12/2026 — take003 cả 2 về, QC GIỮ FRAME (chờ duyệt) (Bee)

21:59–22:05, gen 20cr (Flow còn ~740cr). sh010 take003 (07953db1…, sha c6f71c10…, 7.93s): aHash frame 0 vs v4 3/256 — GIỮ FRAME (take001/002: 37/38). Thoại đủ 0–4.94s, nghe được số 4. Đuôi khuếch đại 4x nghe 'Cảm ơn' (outro Veo thì thầm, cắt khi dựng). sh020 take003 (ee2ee2a6…, sha 1cd655d9…, 7.93s): aHash 5/256 — GIỮ FRAME (take001/002: 24/24). Thoại đủ 2 câu 0–4.84s. Đuôi khuếch đại 4x nghe 'Hãy subscribe cho kênh Ghiền Mì Gõ' (outro Veo, cắt khi dựng). Cả 2: camera tĩnh, mặt ổn định, Báo nằm yên miệng trống, đống đủ 4 món, không chữ giả, góc trên phải sạch; còn đốm sáng trắng góc dưới phải + watermark Veo nhỏ (crop khi dựng). KẾT LUẬN: frame đối diện đã sửa được lỗi Veo bỏ frame. CHỜ Richard duyệt 2 clip + chọn giọng (nguyên/lồng) từng shot. Git push vẫn lỗi SSH — commit local sau.

## 09/12/2026 — Richard DUYỆT take003 cả 2, giữ giọng gốc (Bee)

22:34 Richard: 'duyệt, giữ giọng gốc luôn' → sh010 take003 + sh020 take003 APPROVED, voice native. Đã ghi episode.yaml (sh020 frame v4 cũng coi như duyệt qua clip). Cả 6 shot ep027 giờ đã có take duyệt: sh010/sh020/sh030/sh040/sh050 native, sh060 hình duyệt + LỒNG clone (chốt từ 20:33). Còn lại: lồng sh060 → trình duyệt riêng → dựng master. Git push vẫn lỗi SSH — 3 commit local (e4a09f0, f33e5a1 + commit này) chưa lên remote.

## 09/12/2026 — sh060 lồng clone XONG, QC ĐẠT, chờ Richard duyệt bằng tai (Bee)

22:35–22:45 (giờ UTC+7 ~15:35–15:45). Clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4, session ep027-dub — đã stop, không orphan) từ ref-clip2.wav, gen 3 cụm + 1 bản full-line backup. Onset xác minh bằng energy envelope: 0.68s (thump 0.0–0.36s không phải tiếng nói; speaker = My, miệng mở 2.50/5.20s). Word-align 3 cụm, atempo 1.15x mỗi từ (không vượt): A 0.68–2.43, B 2.43–4.08, C 4.12–6.26; tràn đuôi +0.52s (từ "nó" nói trên miệng khép từ 5.74s — khớp lỏng, cùng loại ep020 +0.45/+0.55s đã duyệt). File dubbed: generated/sh060-take001-dubbed.mp4 (sha 0a21c679…, 720×1280, 7.93s). WAV float32 IEEE tag 3 (offset 20 = 3, ffprobe pcm_f32le, read-back diff 0, corr 1.0). QC: Whisper base đủ 19/19 từ đúng thứ tự; năng lượng ngoài cửa sổ = 0.000000; corr dubbed-vs-native L/R -0.010/-0.011; corr dubbed-vs-aligned 0.999994. Chi tiết: edit/dub-qc-ep027-sh060.md + edit/wordalign-sh060-report.md. Native tắt hẳn (mute), không ducking. Git push vẫn lỗi SSH — commit local, chưa push được.

## 09/12/2026 — Richard DUYỆT lồng sh060, đủ 6 shot (Bee)

22:45 Richard duyệt bản lồng sh060. Đã ghi episode.yaml (sh060 take001 status approved, voice dubbed). Cả 6 shot ep027 đã duyệt xong: sh010/sh020 take003 native, sh030/sh040/sh050 take001 native, sh060 take001 dubbed. CÒN CHỐT TRƯỚC KHI DỰNG MASTER: đốm sáng trắng góc dưới phải — giữ hay crop (chưa quyết). Commit local sau (push vẫn lỗi SSH).

## 09/12/2026 — Richard CHỐT crop đốm sáng (Bee)

22:47 Richard: 'crop' → đốm sáng trắng góc dưới phải sẽ CROP khi dựng master (cùng vùng crop watermark Veo). Đủ điều kiện dựng master: 6 shot duyệt + lồng sh060 duyệt + chốt crop. Đang dựng master.

## 09/12/2026 — Master v1 XONG, QC đạt, CHỜ Richard quyết lại vụ đốm sáng (Bee)

23:00–23:20. Dựng master v1 từ 6 take duyệt (sh010/sh020 take003 native, sh030/sh040/sh050 take001 native, sh060 take001 dubbed clone ThaoMy, native tắt hẳn). Build: edit/build_ep027_master_v1.py (numpy mix, loudnorm I=-15.5, concat filter, hard cut, crop 702:1248:9:0 rồi scale 1080×1920, 30fps). Trim clip-local: sh010 0.50–4.97, sh020 0.10–5.00, sh030 0.30–5.20, sh040 0.20–6.10, sh050 1.30–5.33, sh060 0.00–7.00. Tổng 31.17s. SFX duy nhất: Laugh Track 1 (LittleRainySeasons, CC BY, Freesound 395410) 24.21–24.76s sau twist sh050, fade hẳn trước sh060 (gap 24.76–24.85s max 0.0003). Phụ đề Boxed Remotion (4 chunk 285/285/285/80 frames, 1 worker, muted, mean Y 110–114, không chunk đen) + SRT riêng 6 cue khớp kịch bản.

QC: ffprobe 31.166667s 1080×1920 30fps H.264 yuv420p AAC 48kHz; A/V drift 0.0007s; loudness I=-16.64 LUFS TP=-2.44 dBTP; clip_qa.py ok (onset 0.31s, sync +0.000s, a/v +0.001s); contact sheet 6/6 caption hiện; watermark Veo đã crop hết; outro thì thầm đã cắt (Whisper 4x tail sạch — lưu ý: cửa sổ 0.5s 6x ở tail sh040 ảo giác 'Hãy subscribe', kiểm lại bằng cửa sổ dài 4x trên clip gốc + master đều sạch, đó là artifact Whisper). corr(final, dialogue-mix) 0.9968.

ĐỐM SÁNG — LỆCH SO VỚI LỆNH 'crop' 22:47: đốm sáng VẪN CÒN trong master. Đã chứng minh crop 9:16 sạch không tồn tại (crop kiểu ep026 608:1080:40:0 xóa cả đống đồ); delogo/patch/inpaint đều để vệt (bằng chứng ~/workspace/ep027-qc/frames/). Master chỉ crop watermark Veo (702:1248:9:0). KHÔNG trình master là bản final cho tới khi Richard chọn: (a) giữ đốm sáng, (b) crop dưới mất đống đồ, (c) inpaint có vệt mờ. Chi tiết edit/manifest.yaml.

Giao: delivery/ep027-master-1080p.mp4 (sha 537bbae8…, 31.17s) + delivery/ep027-subtitles.srt (sha 8bfdadc3…); bản v1 cùng tên giữ trong delivery/; nocap edit/master-v1-nocap.mp4 (sha eb76f7f7…). Đã ghi episode.yaml (master block + editorial_status master_built) + edit/manifest.yaml. Lệch còn tồn tại: đốm sáng; sh050 âm 'Hơi' thừa; sh060 dub tràn +0.52s, cụm A lệch ~0.3–0.4s, từ 'nó' trên miệng khép; sh040 cửa biến thành đèn fairy + tóc/mặt lạ góc trên phải + Báo liếm dép. Git push vẫn lỗi SSH — commit local, chưa push được.

## 09/12/2026 — master v1 XONG, QC pass, NHƯNG đốm sáng vẫn còn — chờ Richard quyết lại (Bee)

23:15–23:18, master v1 delivery/ep027-master-1080p.mp4 (sha 537bbae8…, 31.17s, 1080x1920 30fps, H.264 yuv420p, AAC 48kHz stereo) + SRT 6 cue (sha 8bfdadc3…). QC pass: A/V drift 0.0007s, loudness -16.64 LUFS, caption Boxed đủ 6/6, SFX Laugh Track 1 (LittleRainySeasons CC BY, Freesound 395410) 24.21–24.76s sau twist sh050, outro thì thầm đã cắt sạch. Bee tự soi 2 frame master: caption hiện đúng, watermark Veo đã hết, NHƯNG đốm sáng trắng góc dưới phải VẪN CÒN (thấy rõ ở 2.0s và 27.5s). Lý do: crop 9:16 loại đốm sáng (x≥555, y≥1095) trong khi giữ đầu My + đáy đống đồ là không tồn tại về hình học — crop kiểu ep026 đã thử và xóa cả đống đồ; delogo/inpaint để vệt smear/tàn sao. Đã trình Richard 3 phương án: (a) giữ nguyên đốm sáng, (b) crop dưới mất đống đồ, (c) inpaint còn vệt mờ. CHỜ quyết. Commit local 92edab6 (push vẫn lỗi SSH).

## 09/12/2026 — Richard chọn B crop đốm sáng + lồng sh050 (Bee)

23:36 Richard: 'B, crop hết đốm sáng' + 'Chỗ sh gần cuối (không phải cuối) cần lồng giọng ThaoMy' → hiểu là sh050 (áp chót; sh060 cuối đã lồng rồi). sh050 take001 trước đó duyệt giọng nguyên 20:33 nhưng có âm thừa 'Hơi' ở đầu câu — nay lồng clone thay. Việc: (1) lồng sh050 bằng clone ThaoMy (VieNeu v3 Turbo, Colab T4, tắt hẳn tiếng gốc, atempo ≤1.15x, WAV float32 tag 3, QC như sh060); (2) dựng lại master v2 với sh050 dubbed + crop dưới hết đốm sáng ở các shot có đốm (sh040 không có đốm nên giữ crop v1), chấp nhận mất đống đồ ở shot rộng. Trình master v2 + bản lồng sh050 riêng cho Richard duyệt.

## 09/12/2026 — sh050 lồng clone XONG, QC ĐẠT, chờ Richard duyệt bằng tai (Bee)

23:38–23:45. Clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4, session ep027-dub-sh050 — đã stop, không orphan) từ ref-clip2.wav, gen 3 cụm + 1 bản full-line backup. Speaker = My (miệng mở 1.70/2.90/4.20/5.10s, Báo khép). Onset câu chính xác minh bằng energy envelope: 2.70s (Whisper "đây" 2.56 là smear); âm thừa "Hơi" là burst 1.48–1.86s, KHÔNG lồng — biến mất nhờ tắt hẳn tiếng native. Câu chính 10 từ (không phải 11 — 11 là đếm gộp âm "Hơi"). Word-align 3 cụm, atempo 1.15x mỗi từ (không vượt): A 2.70–3.69, B 4.06–4.73, C 4.73–5.60; tràn A +0.27s, B +0.25s, C +0.10s; C bắt đầu muộn 0.13s do B tràn sang. File dubbed: generated/sh050-take001-dubbed.mp4 (sha b7905669…, 720×1280, 7.93s). WAV float32 IEEE tag 3 (offset 20 = 3, ffprobe pcm_f32le, read-back diff 0, corr 1.0). QC: Whisper base đủ 10/10 từ đúng thứ tự (xếp/xách/chỉ/đỉnh/phức/tôn là artifact Whisper trên giọng clone; prompted khôi phục đúng); năng lượng ngoài cửa sổ bucket max 0.000167 (sàn nhiễu AAC, không phải lọt tiếng gốc — âm "Hơi" đã biến mất); corr dubbed-vs-native L/R -0.032/-0.032; corr dubbed-vs-aligned 0.999994; miệng mở ở 2.90/3.40/4.30/4.90/5.30s. Chi tiết: edit/dub-qc-ep027-sh050.md + edit/wordalign-sh050-report.md. Native tắt hẳn (mute), không ducking. KHÔNG dựng master trong việc này — master v2 làm riêng. Git push vẫn lỗi SSH — commit local, chưa push được.

## 10/12/2026 — master v2 XONG, QC pass, đốm sáng ĐÃ HẾT (Bee)

(1) Lồng sh050 XONG (VieNeu v3 Turbo Colab T4 session ep027-dub-sh050, đã stop): file generated/sh050-take001-dubbed.mp4 (sha b7905669…, 7.93s, mono 48kHz); onset 2.70s (energy; Whisper 'đây' 2.56 là smear); 3 cụm atempo 1.15x (A 2.70–3.69, B 4.06–4.73, C 4.73–5.60), tràn +0.27/+0.25/+0.10s; native tắt hẳn, âm 'Hơi' biến mất (bucket 1.5–1.9s <0.001); Whisper đủ 10/10 từ đúng thứ tự (câu chính 10 từ, không phải 11 — 11 là đếm gộp âm Hơi); năng lượng ngoài cửa sổ max RMS 0.000167 (sàn nhiễu AAC, không phải lọt tiếng); corr dubbed-vs-native -0.032, corr dubbed-vs-aligned 0.999994; WAV tag 3. Commit local dcef3e4.
(2) Master v2 XONG: delivery/ep027-master-v2.mp4 (sha b939bbc9…, 31.10s, 1080x1920 30fps, H.264 yuv420p, AAC 48kHz stereo) + SRT v2 6 cue (sha 95eb01e2…). Thay đổi vs v1: sh050 dubbed (trim 2.30–6.25, line 2.70–5.60); crop dưới 598:1064:56:0 ở 5 shot có đốm (sh040 giữ crop v1 702:1248:9:0). QC pass: A/V drift 0.000s; clip_qa.py ok (onset 0.31s, a/v +0.000s; r=0.08 <0.3 nên lip-sync không kết luận được); Remotion 4 chunk mean Y 110.9–112.5, không chunk đen; caption Boxed đủ 6/6; đốm sáng ĐÃ HẾT (scan 62 frame 2fps toàn master: 0 px trắng ở góc dưới phải; 6/6 crop zoom góc dưới phải sạch); watermark Veo hết; outro thì thầm đã cắt (Whisper 4x tail sạch); laugh 23.52–24.07s, fade trước sh060 (max 0.0003); loudness -16.97 LUFS, TP -2.44; SRT khớp kịch bản verbatim, không chồng; corr(final, dialogue-mix) 0.9934. Đống đồ dưới bị cắt ở 5 shot theo đúng phương án B Richard chọn. Manifest v2 edit/manifest-v2.yaml; script edit/build_ep027_master_v2.py + edit/build_captions_v2.py; report edit/build-v2/build-report-v2.json. CHỜ Richard duyệt master v2 (nghe cả lồng sh050 trong đó). Commit local sau (push vẫn lỗi SSH).

## 10/12/2026 — master v2 XONG, đốm sáng HẾT, chờ duyệt (Bee)

00:02, worker báo xong. Bee tự verify trên disk: master v2 delivery/ep027-master-v2.mp4 sha b939bbc9… (khớp báo cáo), 31.10s, 1080x1920 30fps, AAC 48kHz stereo; SRT delivery/ep027-master-v2.srt sha 95eb01e2… (LƯU Ý: báo cáo worker ghi nhầm tên file là ep027-subtitles-v2.srt — file thật là ep027-master-v2.srt, nội dung đúng 6 cue verbatim); dubbed sh050 sha b7905669… (khớp). Soi 2 frame master (2.0s, 22.0s): KHÔNG còn đốm sáng góc dưới phải, không watermark Veo, caption Boxed hiện đúng; đánh đổi đúng phương án B: khung hình chặt hơn, đáy đống đồ bị cắt ở 5 shot có đốm. Đã trình Richard duyệt master v2 + bản lồng sh050 riêng.

## 10/12/2026 — Richard DUYỆT master v2 (Bee)

00:05 Richard: 'duyệt' → master v2 APPROVED. Đã ghi episode.yaml (master status approved, approved_at 00:05 10/12). SỬA HỒ SƠ: srt_file v2 ghi sai tên (ep027-subtitles-v2.srt) — file thật là delivery/ep027-master-v2.srt, sha khớp 95eb01e2…, đã sửa. CHƯA hẹn đăng — chờ Richard chốt caption + giờ đăng. Commit local sau (push vẫn lỗi SSH).

## 10/12/2026 — Richard CHỐT caption + hẹn đăng ep027 (Bee)

00:37 Richard: 'chốt' → caption 'Mất đồ 4 lần trong tháng, trộm là người trong nhà. 🐶', hẹn 19:00 T7 12/12 cả TikTok + Facebook Page Chuyện Nhà Thảo My (nối sau ep025 10/12 và ep026 11/12, đúng luật 1 video/ngày). Đang hẹn đăng cả 2 bên bằng master v2 (31.10s). Chờ post ID về rồi ghi hồ sơ + hẹn kiểm chứng 19:20 12/12.

## 10/12/2026 — TikTok ĐÃ HẸN, Facebook đang hẹn (Bee)

00:40 TikTok XONG: post 7717360434323590418, hẹn 19:00 T7 12/12, caption đúng chữ, nhãn AI BẬT, bìa 00:04 mặt My đứng ở cửa; đã xác minh trong Posts list (thumbnail + caption + giờ + Everyone + 0 view). Facebook đang hẹn qua Business Suite (trình duyệt trên máy Richard), chưa có kết quả. Kiểm chứng lên sóng 19:20 12/12 cả 2 bên + share story TikTok tay sau lên sóng.

## 10/12/2026 — Facebook ĐÃ HẸN, đủ 2 bên (Bee)

01:07 Facebook XONG: post 30019535190966258, hẹn 19:00 T7 12/12, caption đúng chữ, Public, không link, không boost; đã xác minh trong Planner + Scheduled list. LƯU Ý 2 điểm kiểm sau lên sóng: (1) story share đã bật trong composer + bật lại 2 lần nhưng toggle hiện OFF mỗi lần mở lại — KHÔNG xác minh được đã lưu; (2) composer không có nút nhãn AI — kiểm sau lên sóng. Lần thử đầu trên trình duyệt máy Richard bị kẹt upload 16+ phút rồi chuyển sang cloud browser, làm lại từ đầu thì xong trong <1 phút; không có bài trùng. ĐÃ HẸN đủ 2 bên. Kiểm chứng 19:20 12/12 cả 2 bên (lên sóng + nhãn AI Facebook + story Facebook + story TikTok share tay).

## 12/12/2026 — ep027 LÊN SÓNG 19:00 cả 2 bên, đã kiểm chứng 19:20 (Bee)

TikTok live 19:00 ID 7717360434323590418, caption đúng, không Shopee, nhãn AI BẬT, 00:31; bìa lưới không kiểm được do captcha. Facebook live 19:00 reel 1549382918257417 (khác ID hẹn 30019535190966258, đúng pattern ID hẹn khác ID public), caption đúng, không Shopee, bìa mặt My, 00:31, 2 view; story CÓ xuất hiện dù toggle hiện OFF; nhãn AI KHÔNG hiển thị. Còn tay Richard: share story TikTok + ghim TikTok.
