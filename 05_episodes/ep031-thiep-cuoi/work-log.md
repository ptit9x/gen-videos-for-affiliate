# Work log — ep031-thiep-cuoi

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 42s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep031-anh-tu-nhien → ep030-anh-tu-nhien bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 09/12/2026 — R03: viết lại thành talking-head một góc máy (chuyển đổi format mới)

Richard duyệt hướng chuyển đổi format talking-head trong chat 09/12. R03 "Banner Xuất Sắc": trụ tiền/công việc (sếp hứa tăng lương), My kể vào máy 1 góc cố định, 6 clip ~44s cùng 1 frame nền, Báo nằm nền im, hook mốc tháng 9→12, twist banner "Nhân viên xuất sắc quý IV" thay lương + mẹ gửi 3 group họ hàng, câu hỏi hai vế nhận tiếng/đòi tiền. Ảnh banner không gen chữ, chèn đồ họa hậu kỳ. Tiêu đề theo công thức lặp lại: "Sếp giữ lời tăng lương tháng thứ tư, chỉ bằng một tấm banner." Đề xuất đổi tên folder → ep030-banner-xuat-sac, chờ duyệt. Lưu r02 tại prep/before-r03/script.md. R03 nháp chờ duyệt; chưa tạo prompt/frame/media.

## 09/12/2026 — R04: viết lại sau phản hồi "không hay, làm sao lấy được comment"

Richard chê r03 vì thiếu cơ chế lấy comment. R04: thêm cú rage-bait — My đòi tiền lịch sự, sếp cười xòa "hài hước đấy", My trả tre "chờ quý sau, tôi cũng hài hước lại" (khán giả giận thay My, vào comment góp kế); câu hỏi "đòi tiếp hay đợi quý sau" hai vế không phe nào đúng giáo trình; caption mời kể chuyện thưởng kỳ lạ. Hook chốt "bằng giấy, không bằng tiền". Giữ format 1 frame nền, tiêu đề công thức, ảnh banner không gen chữ, spec như r03. Lưu r03 tại prep/before-r04/script.md. Chưa duyệt, chưa gen.

## 10/12/2026 — R05 "Xuất Sắc Theo Lương": viết lại sau phản hồi "quá nhạt, cần viral"

Richard chê r04 nhạt. Chẩn đoán: My chỉ là nạn nhân, mọi người cùng phe → không cãi; trả tre yếu. R05: giữ banner + ba group họ hàng, thêm phản đòn gây chia rẽ — My làm đúng bằng lương cũ (5 giờ tắt máy); sếp phê "sa sút", My đáp "xuất sắc đúng bằng mức lương ạ"; banner cliffhanger "nhân sự hẹn lên phòng"; câu hỏi "đứng về phía tôi hay phía sếp". Đề xuất đổi folder ep030-xuat-sac-theo-luong. Lưu r04 tại prep/before-r05/script.md. Chưa duyệt, chưa gen.

## 10/12/2026 — R06 "Thiệp Cưới": đổi tình huống theo phản hồi "chưa đủ đời, chưa phổ thông"

R06: bạn cũ 7 năm không nói chuyện gửi thiệp cưới; My không đi, mừng 500 nghìn; bị xóa bạn; hôm nay kết bạn lại kèm thiệp đầy tháng con. Đánh mùa cưới cuối năm; câu hỏi "vẫn mừng hay seen rồi để đó". Đề xuất folder ep030-thiep-cuoi. Lưu r05 tại prep/before-r06. Chưa duyệt, chưa gen.

## 10/12/2026 — Richard duyệt r06 + lập gói bàn giao Muse

Richard duyệt kịch bản r06 "Thiệp Cưới" trong chat. Đã cập nhật `script.md` thành đã duyệt, tạo đủ bộ hồ sơ bàn giao Muse: `wardrobe.md` (đề xuất váy SANJOLI đen, chờ chốt cùng frame đầu), `input/references/` (5 file ref chuẩn), 12 prompt tại `input/prompts/` (`sh010`–`sh060`), `episode.yaml` (schema 2, revision 1, 6 shot, SHA-256 đầy đủ), `production/muse-handoff.md`. Tracker chuyển `ready_for_muse`. Chưa tạo project Flow, chưa gen frame/clip.

## 11/12/2026 — Đổi số ep030-anh-tu-nhien → ep031-thiep-cuoi

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 12/12/2026 — Review 06:30 + frame sh010 v1

Review verdict CẦN SỬA nhỏ (6 motion prompt phạm luật cấm chữ, 5/6 shot 2 câu, sh060 vượt nhịp, Báo không beat, "năm trăm" vô hình). Đã xóa câu cấm chữ khỏi 6 motion prompt, hash lại yaml (commit df0ca12). Richard chốt làm frame. Tạo project Flow "CNTM · EP031 · Thiệp Cưới" acc milo (https://flow.google.com/project/a0d8ec71-af47-44ca-9d0e-0223947d2866): tái dùng mặt/body/phòng khách/Báo qua picker, upload ref váy đen SANJOLI (acc không có project ep006). Frame sh010 v1 Nano Banana (asset c16b6f2d, 768×1376, 0 credit) tải về input/frames/sh010-frame-v1.png — My váy đen giơ điện thoại màn hình tắt trơn, Báo nằm nền trái; dấu sao AI cháy góc dưới phải trên tay trái (soi crop file thật). Chờ Richard duyệt mặt/váy/bố cục + quyết dấu sao. Thoại gộp/rút sh060/beat Báo/overlay 500k: mặc định theo đề xuất review, áp sau khi frame duyệt.

## 12/12/2026 — Frame sh010 v2 (vòng một đầy đặn hơn)

Richard xem v1: "ngực hơi bé" + hỏi tư thế giơ điện thoại có hợp lý không (chưa chốt giữ/đổi). Gen lại cùng prompt + câu "Vòng một đầy đặn, dáng người nữ tính quyến rũ tự nhiên": v2 (asset cee8050f, 768×1376) vòng một đầy đặn hơn, điện thoại chuyển tay trái My, Báo nền phải, nốt ruồi cằm trái thấy được. Dấu sao AI vẫn cháy góc dưới phải nhưng trên sàn gỗ cạnh váy (soi crop file thật) — hậu kỳ vá/crop được, không nằm trên người như v1. Chờ Richard duyệt mặt/dáng + chốt tư thế điện thoại.

## 12/12/2026 — Richard duyệt frame sh010 v2, chốt gen thử + áp mặc định review

Richard: "ok thử gen đi" — duyệt frame sh010 v2 làm gốc, giữ tư thế giơ điện thoại. Áp mặc định đề xuất review 12/12: gộp thoại sh010–sh050 thành 1 câu/shot, rút sh060 còn 13 từ ("mừng hay seen rồi để đó?"), thêm beat Báo ngẩng đầu/tai dựng/nhìn máy ở sh050 (image + motion prompt) + biểu cảm My mắt mở to/miệng hơi hé, overlay chuyển khoản 500.000đ sh030 để hậu kỳ. Đồng bộ dialogue script.md + episode.yaml + motion prompt, hash lại (yaml rev5). Gen thử clip sh010 Frames-direct Veo 3.1 Lite 10cr từ frame v2.

## 12/12/2026 — Clip sh010 take001 (gen thử)

Frames-direct từ frame v2, Veo 3.1 Lite 10cr (610→600), clip 3cf4ba59, 8.00s 720×1280. QC file thật: aHash frame đầu 7/256; thoại đủ 14/14 từ 0–5,12s (Whisper nghe nhầm tin/thiệp), nghỉ ~0,96s trước "ảnh thiệp cưới"; đuôi khuếch đại 4× không outro; màn hình điện thoại tối trơn suốt clip không chữ giả, điện thoại đứng yên 0–6s, ~7s My hạ điện thoại nhìn xuống; Báo nằm im; dấu sao AI góc dưới phải trên sàn. Chờ Richard duyệt mặt/giọng. Đoạn dùng khi dựng: 0–~6,5s.

## 12/12/2026 — Richard duyệt clip sh010 take001, giữ giọng native

Richard: "ổn giọng lấy đc luôn" — mặt + giọng native duyệt, không lồng clone. Làm tiếp 5 frame sh020–sh060 sửa Nano Banana từ frame v2 đã duyệt, trình duyệt từng frame trước khi gen clip (luật 26/11).

## 12/12/2026 — 5 frame sh020–sh060 v1

Sửa Nano Banana từ frame sh010 v2 đã duyệt (mỗi frame sửa từ bản gốc v2, 0cr, 768×1376): sh020 giơ 4 ngón ngán ngẩm; sh030 gõ chuyển khoản cười tự hài lòng; sh040 nhướng mày mím môi; sh050 giơ điện thoại đứng hình + Báo ngẩng đầu tai dựng nhìn máy; sh060 khoanh tay chờ. QC Bee soi contact sheet: cùng phòng/váy/khung, màn hình điện thoại tối trơn không chữ, dấu sao AI góc dưới phải trên sàn cả 5 (vá/crop hậu kỳ). Lưu ý: 5 frame là version xếp trong History của asset cee8050f — gen clip phải chọn đúng version từng shot, verify bằng hình. Chờ Richard duyệt 5 frame.

## 12/12/2026 — Richard duyệt 5 frame sh020–sh060, gen 5 clip còn lại

Richard: "duyệt". Gen sh020–sh060 Frames-direct Veo 3.1 Lite 10cr/clip (tổng 50cr, số dư trước gen 600). Cảnh báo picker: frame nằm trong History của asset cee8050f — verify hình từng version trước khi bấm gen.

## 12/12/2026 — 5 clip sh020–sh060 take001 + QC

Gen Frames-direct Veo Lite. Sự cố: prompt sh020 bị Enter submit 2 lần → sh020 gen trùng, tổng 60cr (600→540), clip trùng nằm trong project làm take dự phòng; dòng "Camera tĩnh. Không nhạc nền." thiếu trong prompt sh020–sh040 (máy vẫn tĩnh, không nghe nhạc nền trong khoảng lặng). QC file thật: aHash 2–9/256 cả 5; thoại đủ từ cả 5 (sh020 0,78–5,30s; sh030 0–6,42s; sh040 0,82–5,50s; sh050 0–4,72s; sh060 0–4,48s); màn hình điện thoại tối trơn không chữ giả; beat Báo ngẩng đầu sh050 đạt. Defect đuôi cắt khi dựng: sh030 ghost dissolve từ ~7,25s (cắt <6,8s), sh060 outro "để không bỏ lỡ" sau 5,3s (cắt ~5,0s + freeze), sh040 điện thoại biến mất từ ~2s (nit), sh050 dấu sao nhân đôi góc dưới phải. Chờ Richard duyệt mặt/giọng cả bộ.

## 12/12/2026 — Richard duyệt clip: sh020 native, sh030–sh060 lồng clone

Richard: "sh020 ổn giữ giọng native, những sh khác duyệt lồng giọng" (sh010 đã duyệt native trước đó). Lồng clone ThaoMyVeo 4 shot sh030/sh040/sh050/sh060 theo pipeline ep030 (VieNeu v3 Turbo Colab, mute tiếng gốc, căn cụm theo envelope, atempo ≤1,15). Xong trình từng bản lồng Richard nghe duyệt trước khi dựng master.

## 12/12/2026 — Lồng clone xong sh030–sh060, chờ Richard nghe duyệt

Clone ThaoMyVeo (Colab session ep031-dub đã stop, không orphan), mute tiếng gốc, căn cụm envelope, atempo ≤1,15, vùng lặng ngoài cụm = 0 (không lọt giọng/outro). sh030 Whisper 15/15; sh050 14/14 nguyên văn; sh060 kết 4,61s, "seen" nghe "sinh"; sh040 Whisper nghe nhầm nhiều nhất ("hôm sau"→"không sao", "danh sách bạn bè" méo) — tai Richard quyết, không rõ thì gen lại cụm B. Điểm cắt master sh040 đổi ≥6,1s (dub kết ~6,1s). QC: edit/dub-qc-ep031.md.

## 12/12/2026 — Richard nghe duyệt lồng: sh040/sh050/sh060 duyệt, sh030 gen lại cụm B

Richard duyệt bản lồng sh040, sh050, sh060. sh030 cụm B "chuyển khoản năm trăm ghi" nghe thành "500GB" — gen lại cụm B cho rõ "năm trăm" (giữ nguyên thoại, chưa thêm "nghìn"), dựng lại file lồng sh030, trình nghe lại.

## 12/12/2026 — Lồng lại cụm B sh030

Gen 8 take text gốc + 4 take variant ngắt nhịp (variant loại vì atempo vượt cap), chọn bfix8: Whisper nguyên câu nghe đủ "500 ghi", atempo 1,00 đúng cửa sổ 2,22–3,77, cụm A/C giữ nguyên. File lồng mới sha 499fbbf6, bản cũ giữ sh030-take001-dubbed-v1.mp4. Colab session đã stop. Chờ Richard nghe lại.

## 12/12/2026 — Richard duyệt lồng sh030, lệnh dựng master

Richard: "ổn, cắt 1s cuối tự nhiên chuyển qua cảnh khác" — duyệt bản lồng sh030 mới, dựng master với đuôi mỗi clip cắt gọn ~1s, chuyển cảnh hard cut tự nhiên. Lấy bản 1080p 6 clip từ Flow để dựng (bản 720p đã duyệt nội dung), mux lại audio lồng sh030–sh060.

## 12/12/2026 — Master v1 xong, chờ Richard duyệt

delivery/ep031-master-v1.mp4: 37,90s, 1080×1920/30fps, -15,68 LUFS. Cắt: sh010 0–6,50; sh020 0,45–5,75; sh030 0–6,80; sh040 0,55–6,35; sh050 0–5,50; sh060 0–5,00 + freeze 3,0s hộp câu hỏi. Title pill vàng "Thiệp Cưới" 2s đầu + bìa; Boxed captions chữ thường + số; thiệp cưới/đầy tháng dán màn hình điện thoại; overlay 500.000đ sh030; 1 laugh track sau twist sh050; dấu sao AI + chữ Veo inpaint sạch cả 6 shot. Gain cân từng shot (native to gấp đôi clone). Nit: mép thảm dưới Báo hơi mờ do vá; thẻ thiệp tĩnh điện thoại trôi nhẹ ±20px; phụ đề sh030 ghi "500 nghìn" trong khi thoại "năm trăm". Bìa delivery/ep031-cover-v1.png, SRT delivery/ep031-master-v1.srt, manifest edit/manifest.yaml.

## 12/12/2026 — Richard chê vá inpaint, dựng lại v2 bằng crop

Richard: "vá không đẹp, vẫn crop thì hơn" — master v2 bỏ inpaint, crop khung loại dấu sao AI rồi phóng lại 1080×1920 (kiểu ep028 v8), giữ nguyên cắt/phụ đề/overlay/SFX. Chưa chốt lịch đăng.

## 12/12/2026 — Master v2: crop thay vá + 2 sửa của Richard

delivery/ep031-master-v2.mp4 37,90s 1080×1920 -15,68 LUFS (audio nguyên v1). Crop chung 882×1568 tại x=92 (sao lõi x≥816/y≥1600, glow tới x771/y1583 — crop 90% vẫn dính), upscale ×1,2245, khung chặt kiểu ep028 v8; cụt mông/chân Báo + váy dưới hông, mặt Báo sh010/sh030 sát mép phải. Khung chuyển khoản lùi top=132 khỏi mặt. Thiệp cưới/đầy tháng track optical flow từng frame + warp perspective + glare/dịu sáng/bo góc, bám điện thoại. Bìa ep031-cover-v2.png, SRT v2. Chờ Richard duyệt + chốt lịch (đề xuất T2 14/12 19:00 hoặc T3 15/12 08:00).

## 12/12/2026 — Richard duyệt master v2, chốt hẹn T2 14/12 19:00

Richard duyệt master v2 (tiêu đề pill vàng 2s đầu đã có sẵn), chốt hẹn thứ Hai 14/12 19:00 cả Facebook + TikTok. Caption: "7 năm không nói chuyện, nó nhắn tôi đúng 2 lần đều là thiệp. 🐶" Bìa ep031-cover-v2.png, nhãn AI TikTok bật lúc hẹn, Facebook story ON + kiểm nhãn AI sau lên sóng ~19:20 14/12.

## 12/12/2026 — Đã hẹn ep031 T2 14/12 19:00 cả 2 bên

TikTok 7718361839624572167: caption đúng, bìa title upload, nhãn AI bật, hẹn Dec 14 7:00 PM GMT+7. Facebook Business Suite: reel hẹn 14/12 19:00 Asia/Saigon, caption đúng, bìa title upload, Share to Story ON, Public; không hiện ID bài hẹn. Kiểm lên sóng ~19:20 14/12: Facebook nhãn AI + story, TikTok live; còn tay Richard: share story + ghim TikTok.

## 14/12/2026 — Kiểm chứng lên sóng 19:21–19:27 (cron ep031-verify-1920-1412)

**ĐÃ LÊN SÓNG cả 2 bên đúng 19:00 thứ Hai 14/12.** TikTok https://www.tiktok.com/@chuyennhathaomy/video/7718361839624572167 ("22m ago" lúc 19:22, mã bài thật trùng mã hẹn, ô thứ 2 trên lưới profile): caption đúng nguyên văn "7 năm không nói chuyện, nó nhắn tôi đúng 2 lần đều là thiệp. 🐶", nhãn AI "Creator labeled as AI-generated", bìa lưới profile title pill vàng "Thiệp Cưới", 0 view/like/comment/favorite lúc kiểm (share không hiện số trên web), video 0:38. Facebook reel thật https://www.facebook.com/reel/1482205234048883 (Business Suite Insights ghi Published Mon Dec 14, 2026, 7:00pm; content_id nội bộ 1260294589663364), Public: caption đúng nguyên văn, bìa title pill vàng trên lưới Reels/feed + thumbnail chọn trong Edit reel, 1 view, 0 like/comment/share lúc kiểm, story ĐÃ SHARE (card 2/2, Public, chưa người xem), **nhãn AI ĐÃ BẬT sẵn** (switch "Add AI label" ON khóa trong Edit reel, preview badge "AI content", About AI content "Likely made with AI") — không cần bật thêm, không sửa gì cả 2 bên. Còn tay Richard: share story + ghim comment TikTok.
