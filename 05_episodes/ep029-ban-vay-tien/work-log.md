# Work log — ep029-ban-vay-tien

## 13/12/2026 — LÊN SÓNG cả 2 bên, kiểm chứng 19:21–19:24 (cron ep029-verify-1920-1312)

- **TikTok ĐÃ LÊN SÓNG** đúng giờ: https://www.tiktok.com/@chuyennhathaomy/video/7718262853563616530 (mã hẹn = mã public thật), hiện "21m ago" lúc 19:21, Public. Caption đúng nguyên văn 1 dòng "Lấy được tiền, mất một đứa bạn mười năm. 🐶", không link Shopee. Nhãn AI có ("Creator labeled as AI-generated"). Bìa lưới profile: title "Bạn Vay Tiền" chữ đen trên pill vàng đúng. Video 0:37. Lúc kiểm: 1 view, 0 like/comment/favorite/share.
- **Facebook ĐÃ LÊN SÓNG** đúng giờ: reel thật https://www.facebook.com/reel/1793872689133529 (mã hẹn 1467044965610302 khác mã public, như các tập trước), hiện "21m" → "23 minutes ago" lúc kiểm, Public. Caption đúng nguyên văn 1 dòng, không link Shopee. Bìa/khung mở đầu title pill vàng đúng. Video 0:37. Lúc kiểm: 7 view, 0 share, chưa có comment.
- **Nhãn AI Facebook: ĐÃ BẬT sẵn** — Edit reel hiện switch "Add AI label" ON và khóa (không tắt được), preview có "AI content", About AI content ghi "Likely made with AI"; chỉ là badge không render trên mặt bài feed/reel viewer lúc kiểm. Không cần sửa gì, đã đóng Edit reel không lưu thay đổi.
- **Story Facebook: ĐÃ SHARE** — card 3/3 của Page, Public, ~23 phút tuổi lúc kiểm, bìa title pill vàng, chưa có người xem.
- Còn tay Richard: share story TikTok + ghim comment TikTok.
- Đã ghi publications.csv (2 dòng) + tracker ep029 → published. Chưa commit/push (chờ lệnh Richard).

## 12/12/2026 — Richard DUYỆT master v4, lệnh đăng tối chủ nhật (10:58)

Richard duyệt master v4 và lệnh đăng tối chủ nhật 13/12. Chốt hẹn **19:00 Chủ nhật 13/12/2026** cả Facebook Page + TikTok (sau ep028 08:00 cùng ngày, đúng luật 2 video/ngày). Bìa: `delivery/ep029-cover-v4.png` (khung có title). Nhãn AI cả 2 bên theo quy tắc 11/12: TikTok bật lúc hẹn; Facebook Business Suite không có chỗ bật lúc hẹn, kiểm/bật sau khi lên sóng. Story: Facebook bật share story; TikTok share tay sau lên sóng + Richard ghim comment tay. Caption chốt theo đề xuất script r09 (không hashtag — các tập gần đây không dùng hashtag, "hashtag hiện hành" trong kịch bản không có bộ nào đang dùng thật):

> Bạn thân vay tôi 5 triệu, tám tháng chưa trả, cho tới khi nó đăng bài khoe iPhone mới.
> Lấy được tiền, mất một đứa bạn mười năm. 🐶
> Bạn thân nợ mà khoe đồ mới, bạn đòi công khai như tôi, hay nhắn riêng cho êm?
> Bạn đang bị ai nợ tiền? Kể đi.

Đang hẹn qua trình duyệt. Kiểm lên sóng ~19:20 13/12.

Sửa 11:00: Richard lệnh caption NGẮN thôi (caption dài che nội dung video, nhất là phụ đề đã lùi xuống gần vùng UI). Caption chốt lại 1 dòng: "Lấy được tiền, mất một đứa bạn mười năm. 🐶" — đã gửi lệnh đổi cho cả 2 phiên hẹn đang chạy; nếu bên nào đã hẹn xong bằng caption dài thì xử lý tiếp (Facebook sửa được bài hẹn, TikTok phải xóa hẹn lại).

TikTok ĐÃ HẸN XONG 11:02: mã 7718262853563616530, 19:00 CN 13/12/2026 GMT+7, caption ngắn đúng, nhãn AI bật (preview hiện "Creator labeled as AI-generated"), bìa upload ep029-cover-v4.png (căn lại chút cho title pill hiện trọn). Facebook ĐÃ HẸN XONG 11:02: mã hẹn 1467044965610302, 19:00 CN 13/12/2026 Asia/Saigon, Public, caption ngắn đúng, share story ON (đã xác nhận trước khi gửi), bìa upload ep029-cover-v4.png; nhãn AI KHÔNG có nút trong composer/advanced settings — kiểm/bật sau lên sóng. Cả 2 bên đã hẹn xong. Kiểm lên sóng 19:20 13/12 (cron ep029-verify-1920-1312). Còn tay Richard sau lên sóng: share story TikTok + ghim comment TikTok.

## 12/12/2026 — Master v4 XONG + ảnh bìa, QC ĐẠT, chờ Richard duyệt (10:56)

- File: `delivery/ep029-master-v4.mp4` (sha c5e9f704…, 1080×1920, 30fps, 37.433s, 20.36 MB) + SRT v4 (5 cue, identical v3) + ảnh bìa `delivery/ep029-cover-v4.png` (sha f771298f…, 1080×1920, trích từ master v4 tại t=0.7s — title hiện rõ, My mắt mở cười nhẹ; đã so t=0.3/0.7/1.3/1.7 chọn 0.7 đẹp nhất). Build report `edit/build-v4/build-report-v4.md`. Master v1/v2/v3 giữ nguyên.
- Title pill lùi thêm đúng 80px: x60–1019, y172–375 (v3: y92–295); đáy pill cách đỉnh tóc My (y≈474) ~99px, không che tóc/mặt. Treatment/cỡ/hiện 2s giữ nguyên v3 (Richard đã duyệt treatment 10:51).
- QC pass: diff frame v4 vs v3 = 0.000 tuyệt đối ngoài vùng title; audio PCM bit-identical v3; A/V lệch 0.0003s; độ sáng 150.4–161.4/giây, không khung đen.
- Đã ghi vào episode.yaml (master v4 + cover + previous_version v3). CHƯA hẹn đăng — chờ Richard duyệt v4, duyệt xong hẹn cả 2 bên với bìa này + nhãn AI.

## 12/12/2026 — Richard xem master v3: title lùi xuống tí nữa (10:50)

Richard xem v3, chỉ yêu cầu lùi title xuống thêm một chút (v3 pill y92–295). Đang dựng master v4: pill lùi thêm ~80px, vẫn cách đỉnh tóc My (y≈474), treatment/cỡ/thời lượng giữ nguyên, mọi thứ khác identical v3, không ghi đè v1/v2/v3. Chờ Richard duyệt v4. Bổ sung 10:51: Richard duyệt title treatment ("title ổn đó") và muốn title hiện luôn ở thumbnail — bìa/cover lấy khung có title pill (`delivery/ep029-cover-v4.png`), dùng khi hẹn đăng cả 2 bên.

## 12/12/2026 — Master v3 XONG (title mới), QC ĐẠT, chờ Richard duyệt (10:47)

- File: `delivery/ep029-master-v3.mp4` (sha cb5d8f9d…, 1080×1920, 30fps, 37.433s, 20.35 MB) + SRT v3 (5 cue, identical v2, sha 05da6bd7…). Build report `edit/build-v3/build-report-v3.md`, frame tĩnh `edit/build-v3/title-frame-v3.png`. Master v1/v2 giữ nguyên.
- Title mới theo lệnh Richard: chữ đen Noto Sans Black 132px (v2: 92px, +43%) trên pill vàng bo tròn #FFD400 khớp màu highlight phụ đề Boxed, bóng đổ mềm; đã so 3 phương án trên frame thật, pill vàng nổi nhất trên nền tường kem. Vị trí pill x60–1019, y92–295 (v2: chữ y9–116 sát mép trên); đỉnh tóc My y≈474 nên đáy pill cách ~180px, mặt hở hoàn toàn. Hiện nguyên 2s đầu.
- QC pass: diff frame v3 vs v2 = 0.000 tuyệt đối ngoài vùng title (phụ đề, PostCard, hộp câu hỏi, đuôi không đổi); audio PCM bit-identical v2; A/V lệch 0.0003s; độ sáng 150.4–161.4/giây, không khung đen. Bản dựng đầu hụt 1 frame do -shortest, đã sửa đủ 1123 frames.
- Đã ghi vào episode.yaml (master v3 + previous_version v2). CHƯA hẹn đăng — chờ Richard duyệt v3.

## 12/12/2026 — Richard xem master v2: title cần to đẹp ấn tượng hơn, lùi xuống (10:39)

Richard xem v2 và chê title "Bạn Vay Tiền": cần to hơn, đẹp/ấn tượng hơn, lùi xuống dưới một chút vì đang sát mép trên quá (v2: chữ trắng 92px, bbox y9–116). Không chê phần còn lại của v2. Đang dựng master v3: chỉ sửa title (to hơn 92px, đậm/ấn tượng hơn, cách hẳn mép trên, không che mặt My, vẫn hiện 2s đầu), mọi thứ khác giữ nguyên v2, không ghi đè v1/v2. Chờ Richard duyệt v3.

## 12/12/2026 — Master v2 XONG, QC ĐẠT, chờ Richard duyệt (10:35)

- File: `delivery/ep029-master-v2.mp4` (sha 22e6f756…, 1080×1920, 30fps, 37.433s, 20.38 MB) + SRT v2 5 cue (sha 05da6bd7…) + nocap `edit/master-v2-nocap.mp4` (sha e598ec37…). Build report `edit/build-v2/build-report-v2.md`. Master v1 giữ nguyên.
- Đủ 3 lệnh của Richard: (1) phụ đề thoại lùi xuống 240px (bottom inset 384→144px; caption y1654–1779, dưới cằm Báo, mắt/mũi/mặt hở hoàn toàn mọi shot thoại — contact sheet 1fps xác nhận). ĐÁNH ĐỔI: đáy phụ đề cách đáy khung 141px, gần vùng mô tả/UI nền tảng hơn v1 — mức tối thiểu để hở mặt Báo; nếu preview TikTok/Facebook che chữ thì phải chọn lại giữa hở mặt chó và tránh UI. (2) Cue 6 câu hỏi kết đã rút khỏi cả burn-in lẫn SRT (captions 96→78 từ, SRT 6→5 cue, cue 1–5 nguyên văn); câu hỏi chỉ còn ở hộp cuối. (3) Hộp câu hỏi giữ nguyên vị trí/kiểu v1, hiện lâu hơn +1.5s (frames 1033–1122, ~3.0s); đuôi nguồn sh060 6.5–8.0s kiểm trên file gốc không sạch (ghost dissolve từ ~7.2s) nên đóng băng frame cuối +1.5s, đoạn thêm lặng tuyệt đối.
- QC pass: A/V lệch 0.0003s, audio PCM bit-identical nocap v2; độ sáng 150.4–161.4/giây, không khung đen, đuôi sạch outro; title/PostCard giữ nguyên; tiêu đề ngắn + NIT sh030 giữ nguyên theo lệnh.
- Đã ghi vào episode.yaml (master v2 + previous_version v1). CHƯA hẹn đăng — chờ Richard duyệt v2.

## 12/12/2026 — Richard xem master v1: phụ đề che mặt chó, lùi xuống chút (10:20)

Richard xem master v1 và chỉ chê 1 điểm: chữ phụ đề che mặt Báo, yêu cầu lùi xuống chút. Không chê tiêu đề ngắn "Bạn Vay Tiền" và không chê NIT sh030 (điện thoại biến mất) — giữ nguyên cả hai. Đang dựng master v2: lùi vị trí dọc phụ đề Boxed xuống vừa đủ hở mặt chó (vẫn trong vùng an toàn đáy), render lại lớp phụ đề composite lên bản nocap, không ghi đè v1. Chờ Richard duyệt v2.

Bổ sung 10:21: Richard bảo hộp câu hỏi kết (chữ trắng nền đen) khá ổn, GIỮ NGUYÊN như v1 — hủy ý định lùi hộp này; đồng thời rút câu hỏi kết khỏi phụ đề để tránh trùng lặp: xóa cue 6 khỏi lớp burn-in và khỏi SRT (câu hỏi chỉ còn xuất hiện một lần ở hộp trắng nền đen cuối video). Bổ sung 10:23: hộp câu hỏi hiện lâu hơn, thêm 1–2s ở cuối (kéo dài đoạn giữ hộp lên ~3s, master dài ra tương ứng; ưu tiên kéo trim nguồn sh060 nếu đuôi sạch, không thì đóng băng frame cuối).

## 11/12/2026 — Master v1 XONG, QC ĐẠT, chờ Richard duyệt (22:45)

- File: `delivery/ep029-master-v1.mp4` (sha 1cfb7bdf…, 1080×1920, 30fps, 35.93s, 20.5 MB) + `delivery/ep029-master-v1.srt` (sha 9d35697e…, 6 cue) + nocap `edit/master-v1-nocap.mp4` (sha 3280eae5…). Manifest `edit/manifest.yaml`, build report `edit/build-v1/build-report-v1.md`, script `edit/build_ep029_master_v1.py` + `edit/build_captions_v1.py`, Remotion `edit/remotion/`.
- Trim thực tế: sh010 0–6.3, sh020 1.9–7.0 (đầu cắt theo lệnh Richard, dub onset 2.08s còn 0.18s lead), sh030 0.4–6.9, sh040 0–6.0, sh050 0–5.5, sh060 take002 0–6.5. Crop 598:1064:56:0 cả 6 shot (sparkle lõi + chữ Veo đã đo trên disk, crop đáy xóa hết).
- Laugh Track 1 slice 0.30–0.85s, stem 28.95s (cuối câu sh050 + 0.05s), kết 29.50s, tắt hẳn trước sh060 (29.72s). Không nhạc nền. Loudness I=-16.01, TP=-1.34.
- QC pass: A/V lệch 0.0003s; độ sáng 149.1–161.2/giây, không khung đen; title "Bạn Vay Tiền" 92px đúng 60 frames; contact sheet 1fps caption Boxed đủ 6/6, chữ thường + số ("10 năm", "5 triệu", "8 tháng", "iPhone" giữ nguyên, KHÔNG dùng "ai phôn"); PostCard sh020 không chữ; hộp câu hỏi giữ 1.5s cuối; Whisper không prompt đủ 6 câu đúng thứ tự, không outro; SRT 6 cue không chồng.
- Lệch/quyết định ghi lại: (1) Title lấy tên tập "Bạn Vay Tiền" — câu đề xuất dài trong script không vừa 1 dòng 92px theo mẫu test ep028; nếu Richard muốn câu dài thì phải hạ cỡ/chia dòng. (2) Hộp câu hỏi kết là hộp đen 3 dòng giữ 1.5s cuối, che đầu Báo trong 1.5s cuối (như caption vẫn che trán/tai Báo mọi tập). (3) Build đầu fail assert E3b vì tiếng môi đầu sh060, đã chứng minh laugh không lọt và đổi assert thành so sánh với bản dialogue-only. (4) NIT sh030 (điện thoại biến mất ~3–4s, master ~14.7–15.7s) vẫn trong master — Richard quyết ở bước duyệt master này.
- Đã ghi vào episode.yaml (editorial_status → master_built + block master v1). CHƯA hẹn đăng — chờ Richard duyệt master.

## 11/12/2026 — Richard duyệt sh020 v2 + lệnh dựng master; QUY TẮC MỚI: gắn nhãn AI lúc đăng (22:10)

- sh020 lồng v2 ĐƯỢC DUYỆT bằng tai (Richard "ok dựng đi"). Cả 2 bản lồng (sh020 v2, sh050) đã duyệt — đủ điều kiện dựng master.
- Lệnh thêm lúc dựng: cắt một chút đoạn đầu sh020 cho đỡ trống — trim đầu đổi ~1.7s → ~1.9s (dub onset 2.08s, miệng mở 2.50s, không cắt quá 1.9s). Các trim khác giữ nguyên: sh010 0–6.3, sh030 ~0.4–6.9, sh040 0–6.0, sh050 0–5.5, sh060 take002 0–6.5.
- QUY TẮC MỚI (Richard 22:10): mọi nội dung đăng PHẢI gắn nhãn AI lúc đăng. Áp cho ep029 khi hẹn đăng cả 2 bên. Lưu ý thực tế: TikTok bật được nhãn AI lúc hẹn; Facebook Business Suite KHÔNG có chỗ bật lúc hẹn — phải kiểm/bật sau khi lên sóng (ep025/026/027 nhãn AI Facebook đều thiếu sau khi lên sóng). Đã ghi vào MEMORY.md làm luật chung.
- Đang dựng master v1 (SFX: Laugh Track 1 sau twist sh050, fade trước sh060 — tiền lệ ep027; không ghi nguồn công khai theo lệnh 11/12). Chưa hẹn đăng — chờ Richard duyệt master rồi mới hẹn.

## 11/12/2026 — sh020 lồng v2 XONG, QC ĐẠT, chờ Richard duyệt bằng tai (21:44)

Chỉ gen lại cụm A với phiên âm "ai phôn" thay cho "iPhone" (tiền lệ ep014 "Pa-ra-sai" cho "Parasite"); cụm B/C tái dùng nguyên file v1. Gen 3 take A, chọn a1 nhanh nhất (2.66s). File v2: `generated/sh020/sh020-take001-dubbed-v2.mp4` (sha be4be256…, 8.00s, 720×1280, mono 48kHz). Whisper KHÔNG prompt trên bản v2 hoàn chỉnh nghe đúng "ai phôn" ở đúng vị trí (3.54/3.74s), đủ 14/14 từ, không còn "phong". Native tắt hẳn (corr L/R -0.0016/-0.0004, tốt hơn v1); corr dubbed-vs-aligned 0.999996. Tràn đuôi A +0.08s (v1 +0.01s, do take phiên âm đọc chậm hơn), B 0.00s, C +0.12s; trim ~1.7–7.0s không đổi. Lưu ý: Whisper không prompt trên từng take A riêng lẻ nghe "ai phùn/phân" (artifact thiếu ngữ cảnh câu) — thước đo chính là bản lồng hoàn chỉnh, ở đó nghe đúng. Biên bản: `edit/dub-qc-ep029-sh020-v2.md`. File v1 giữ nguyên. Colab session đã stop. Đã ghi vào episode.yaml. Chờ Richard duyệt v2 bằng tai rồi dựng master.

## 11/12/2026 — Richard: sh050 ok; sh020 lồng v1 lỗi chữ "iPhone" (21:35)

- sh050: Richard "ok" với bản preview đã cắt đuôi 5.5s. Trim 0–5.5s giữ nguyên cho master.
- sh020: bản lồng v1 BỊ LOẠI bằng tai — từ "iPhone" đọc không chính xác. Bee kiểm chứng: Whisper không prompt trên bản lồng v1 nghe thành "...quay phong mới" (iPhone → "phong"), trong khi bản gốc nghe "ai phụn" — giọng Veo gốc nói đúng, clone đọc sai. Nguyên nhân: TTS đọc từ tiếng Anh "iPhone" sai. Đang lồng lại v2, chỉ đổi đầu vào TTS ở đúng từ đó thành phiên âm "ai phôn"; phụ đề lúc dựng master vẫn giữ chữ "iPhone". File v1 giữ nguyên làm bằng chứng, v2 ghi file riêng.
- SỰ CỐ GHI CHÉP: lúc ghi 2 dòng này vào episode.yaml, dấu nháy đơn trong note ('phong', 'ai phun', 'ai phôn', 'iPhone', 'ok') làm vỡ parse YAML 3 lần — đã sửa hết thành ngoặc kép + khôi phục dấu đóng chuỗi bị rơi ở note sh050; yaml parse lại OK. BÀI HỌC: trong note YAML nháy đơn thì trích dẫn PHẢI dùng ngoặc kép, và luôn chạy yaml.safe_load sau mỗi lần sửa (đã có lesson 06/12 nhưng vẫn mắc lại vì viết tay chuỗi dài).

## 11/12/2026 — Richard: cắt bớt đoạn cuối sh050 (21:34)

Richard lệnh cắt bớt đoạn cuối sh050 (bản lồng 8.00s có 3.03s lặng đuôi sau khi thoại dứt 4.97s). Trim dựng master đổi 0–6.0s → **0–5.5s** (giữ hình đứng ~0.5s sau "tôi", SFX twist lọt trong khoảng đó). File lồng gốc giữ nguyên; bản preview đã cắt: `generated/sh050/preview-sh050-dubbed-trim55.mp4` (5.58s, sha 08e92801…) để Richard kiểm tra lại đoạn kết. Đã ghi trim mới vào episode.yaml.

## 11/12/2026 — sh050 lồng clone XONG, QC ĐẠT, chờ Richard duyệt bằng tai (20:47)

Clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4, session ep029-dub-sh050 — đã stop, không orphan) từ ref-clip2.wav. Lần tạo session đầu bị "Allocation refused" do session sh020 đang chiếm slot; chờ ~6 phút, slot trống thì tạo được ngay (đúng bài học Colab free 1 VM). File dubbed: `generated/sh050/sh050-take001-dubbed.mp4` (sha 40359d6d…, 8.00s, 720×1280, mono 48kHz). Native tắt hẳn (corr dubbed-vs-native L/R 0.0086/0.0088; năng lượng ngoài cửa sổ bucket max 0.000012). Whisper đủ 16/16 từ đúng thứ tự; corr dubbed-vs-aligned 0.999994; onset lồng 0.10s. 4 cụm theo nhịp nghỉ native (A 0.10–1.18, B 1.44–2.18, C 2.54–3.60, D 3.94–4.78); tràn đuôi A +0.14s, B +0.01s, C +0.42s (cụm dài nhất), D +0.19s bắt đầu muộn 0.08s do C tràn sang; dub kết thúc 4.97s, còn 3.03s lặng đuôi. Tràn lớn nhất vẫn nhỏ hơn ep027 sh060 (+0.52s) Richard đã duyệt. Biên bản: `edit/dub-qc-ep029-sh050.md`. Đã ghi `voice: dubbed` vào episode.yaml. Cả 2 bản lồng đã xong — chờ Richard duyệt bằng tai rồi dựng master.

## 11/12/2026 — sh020 lồng clone XONG, QC ĐẠT, chờ Richard duyệt bằng tai (20:40)

Clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4, session ep029-dub-sh020 — đã stop, không orphan) từ ref-clip2.wav. File dubbed: `generated/sh020/sh020-take001-dubbed.mp4` (sha d2cb2295…, 8.00s, 720×1280, mono 48kHz). Native tắt hẳn (corr dubbed-vs-native L/R 0.0047/0.0034; năng lượng ngoài cửa sổ ~0). Whisper đủ 14/14 từ đúng thứ tự; corr dubbed-vs-aligned 0.999995; onset lồng 2.08s; atempo A 1.10x, B 1.00x, C 1.15x; tràn đuôi C +0.12s (nhỏ hơn nhiều so với ep027 sh060 +0.52s đã duyệt). Biên bản: `edit/dub-qc-ep029-sh020.md`.
LƯU Ý: cụm B ("ghi:", 0.36s) xác minh gián tiếp — Whisper base không đọc được audio độc lập 0.36s; tai Richard quyết định cuối. Đã ghi `voice: dubbed` vào episode.yaml. Colab slot đã trống → sh050 lồng tiếp.

## 11/12/2026 — Richard chốt giọng từng shot (20:31–20:32)

Giọng CHỐT: native sh010, sh030, sh040, sh060 (take002); lồng clone sh020, sh050.
- sh020 đang lồng (VieNeu v3 Turbo, Colab T4, ThaoMyVeo từ ref-clip2.wav như ep027; mute hẳn tiếng gốc, atempo ≤1.15x) — trình riêng bản lồng cho Richard duyệt bằng tai trước khi dựng master.
- sh050 lồng sau sh020 (Colab free chỉ 1 VM — chờ slot trống, không đụng session sh020).
- Đã ghi `voice: native` vào episode.yaml cho sh010/sh030/sh040/sh060. sh020/sh050 ghi `voice: dubbed` sau khi bản lồng xong + Richard duyệt.

## 11/12/2026 — sh060 take002: PASS — đủ 6 clip, chờ dựng master (20:05–20:08)

sh060 take002 (clip d6f4ae5e, 10cr): QC PASS, dùng 0–6.5s. aHash frame đầu vs v4 5/256; thoại đủ 18/18 từ, 0–4.92s, chỗ nghỉ sau dấu phẩy sạch (không còn âm tiết lạ); mean -19.2dB. Mặt/áo/góc khớp v4; khoanh tay giữ đến hết clip đúng prompt; không chữ giả, không dấu AI cháy, không outro (đuôi 5.0–8.0s khuếch đại 6x không có tiếng nói). Dấu phẩy thay gạch ngang đã chữa được lỗi chèn âm tiết của take001. File `generated/sh060/sh060-take002.mp4` (SHA 38804302…).

TỔNG KẾT CLIP ep029 (7 lần gen, 70cr, 740 → 670; thêm 1 lần sh020 bị từ chối được hoàn):
- sh010 take001 PASS, dùng 0–6.3s (outro + ghost từ 6.5s)
- sh020 take001 PASS, dùng ~1.7–7.0s (onset 1.82s; lần gen đầu bị từ chối, hoàn credit)
- sh030 take001 PASS, dùng ~0.4–6.9s (NIT: điện thoại biến mất ~3–4s — Richard quyết ở master)
- sh040 take001 PASS, dùng 0–6.0s (outro "Ghiền Mì Gõ" + ghost từ 6.0s)
- sh050 take001 PASS, dùng 0–6.0s (sạch nhất, không outro)
- sh060 take001 REJECT (âm tiết lạ "phát thảy" ở 1.58–1.86s) → take002 PASS, dùng 0–6.5s
Chờ Richard chốt giọng (giữ Veo gốc hay lồng clone) rồi dựng master: crop watermark → cắt theo trim trên → SFX sh050 → graphic iPhone sh020 → Boxed lowercase + SRT → banner vàng + câu hỏi kết giữ 1.5s → 1080x1920/30fps.

## 11/12/2026 — Gen sh060 take001: REJECT, gen lại take002 (20:02–20:04)

sh060 take001 (clip 1b4848cd, 10cr): REJECT. aHash frame đầu vs v4 5/256; mặt/áo/góc khớp v4; khoanh tay giữ đến hết clip đúng prompt; không chữ giả, không dấu AI cháy, không outro (đuôi 5.2–8.0s khuếch đại 6x không có tiếng nói); mean -18.1dB. LỖI: Veo chèn 2 âm tiết lạ "phát thảy/khảy" ở 1.58–1.86s trong chỗ nghỉ của dấu gạch ngang — Whisper 2 lần đều nghe thấy, năng lượng ở mức thoại (0.15), không phải tiếng thở. Câu hỏi kết bị ngáp giữa chừng nên không dùng được. File giữ nguyên `generated/sh060/sh060-take001.mp4` (SHA bb69345b…), không ghi đè.

Gen lại take002 với 1 thay đổi duy nhất: dấu "—" trong thoại thành dấu phẩy, từ nguyên vẹn ("Bạn thân nợ mà khoe đồ mới, bạn đòi công khai như tôi, hay nhắn riêng cho êm?"). Credit còn 680 trước take002.

## 11/12/2026 — Gen sh040 + sh050 (19:56–20:00)

Cả 2 gen ngay lần đầu, không bị từ chối. Credit 710 → 690.

sh040 take001 (clip 9e714ded, 10cr): QC PASS, dùng 0–6.0s. aHash frame đầu vs v4 5/256; thoại đủ 17/17 từ, 0–6.00s; mean -17.2dB. Mặt/áo/góc khớp v4; điện thoại trong tay lúc nói, màn hình không chữ. Lỗi: outro Veo "Hãy subscribe cho kênh Ghiền Mì Gõ..." từ ~6.0s + ghost dissolve 6–8s (frame lúc 6s vẫn sạch, điện thoại đã đặt xuống sofa — nối sang sh050 hạ điện thoại lại hợp). Cắt 0–6.0s lúc dựng. File `generated/sh040/sh040-take001.mp4` (SHA 40be5740…).

sh050 take001 (clip c8b78f4e, 10cr): QC PASS, dùng 0–6.0s. aHash frame đầu vs v4 5/256; thoại đủ 16/16 từ, 0–4.72s; mean -18.6dB. Mặt/áo/góc khớp v4; đứng hình sau câu đúng như prompt (điện thoại hạ xuống là đúng ý); đuôi 5–8s khuếch đại 6x không có tiếng nói (không outro). File `generated/sh050/sh050-take001.mp4` (SHA ccbd2175…).

Đang gen nốt sh060.

## 11/12/2026 — Gen sh020 + sh030 (19:48–19:55)

sh020 take001 (clip dc20445a, 10cr): lần gen đầu bị Flow từ chối "unusual activity", HOÀN credit (730 trước/sau như nhau, không mất), gen lại giống hệt thì được. QC PASS, dùng ~1.7–7.0s. aHash frame đầu vs v4 4/256; thoại đủ 14/14 từ, 1.82–6.74s (onset 1.82s hơi chậm, cắt đầu lúc dựng); mean -18.2dB. Điện thoại Veo tự đưa vào tay, màn hình quay ra sau không chữ; mặt/áo/góc khớp v4; không chữ giả, không dấu AI cháy, không outro (đuôi 7–8s im). File `generated/sh020/sh020-take001.mp4` (SHA 5f896f25…).

sh030 take001 (clip f83558ff, 10cr): QC PASS, dùng ~0.4–6.9s. aHash frame đầu vs v4 5/256; thoại đủ 14/14 từ, 0–6.54s; mean -19.7dB. Mặt/áo/góc khớp v4; không chữ giả, không dấu AI cháy, không outro. NIT: điện thoại có ở 0–3s rồi biến mất lúc My ngước lên (~3–4s, tay phải nhòe chuyển động), tay kết thúc đặt trên chó — để Richard quyết ở master có chấp nhận không, không gen lại (xổ số continuity đạo cụ). File `generated/sh030/sh030-take001.mp4` (SHA ad6133a9…).

Credit còn 710. Đang gen tiếp sh040 + sh050.

## 11/12/2026 — Gen clip (lệnh Richard 19:40: dùng lại frame ep028, không gen frame mới)

Richard lệnh 19:40: ep029 lấy frame ep028 (frame v4 đã duyệt) dùng lại, không gen frame mới, gen video luôn. Project Flow mới `CNTM · EP029 · Bạn Vay Tiền` https://flow.google.com/project/b393981b-9c5b-429d-8ead-1567fe5f5f73 (milo PRO, credit 740 trước gen). Frame v4 asset 6a103505-6e06-451b-b7bb-e6e0322e71be lấy qua picker từ project test, không upload. Lưu copy frame vào `input/frames/sh010-frame-v4-reused-from-ep028.png` (SHA 119b2b4f…, khớp bản ep028). Lưu ý: váy trong frame v4 là kem, KHÔNG phải đen SANJOLI như wardrobe đề xuất — lệnh dùng lại frame thắng đề xuất.

sh010 take001 (clip ccfa3ae4…, 10cr, 740→730): QC PASS, dùng 0–6.3s. aHash frame đầu vs v4 5/256; thoại đủ 17/17 từ (Whisper 15/17 rõ + "tám tháng" có, Whisper nghe nhầm thanh điệu); thoại 0–6.14s; mean -17.3dB. Mặt/áo/góc khớp v4; tay 5 ngón đúng; không chữ giả, không dấu AI cháy (chỉ watermark Veo góc dưới phải, crop lúc dựng master). Lỗi: outro Veo "Để không bỏ lỡ..." + ghost dissolve từ 6.5s — cắt 0–6.3s lúc dựng master. File `generated/sh010/sh010-take001.mp4` (SHA 8ef0d00e…).


## 09/12/2026 — R04: viết lại lần 2 sau phản hồi "r03 không hay"

Richard nhận xét r03 không hay. Chẩn đoán: twist "bánh tên đi tắm" lỏng logic (chó vẫn muốn bánh, việc lùi lại vì cái tên không thuyết phục); trò tai chọn lọc lặp một note, không ai thua; My bình luận thay vì hành động. R04 đổi thành đàm phán bánh–lông đảo ngược leverage: dọa cất bánh → chó ngồi dậy; đòi đổi chải lông → chó lùi khuyểu; đếm đến ba → chó nằm lại nhắm mắt (lá bài đếm thất bại); My đầu hàng "bánh trước, lông để mai" → chó bật dậy vẫy đuôi tức thì. Mọi beat là động tác đơn gen được (nằm nhắm/hít mũi/ngồi dậy/lùi/bật dậy vẫy đuôi); sh010 và sh050 dùng chung frame nằm mắt nhắm. Câu hỏi hai vế "giả điếc chuyên nghiệp hay nghe một chữ là dậy". Lưu r03 tại prep/before-r04/script.md. Chưa tạo frame/media; r04 chờ duyệt.

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 41s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep029-nghe-chon-loc → ep028-nghe-chon-loc bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 09/12/2026 — R03: viết lại theo chiến lược sau scan 08/12

Richard yêu cầu review ep028 mới (sau đổi số 09/12, trước là ep029-nghe-chon-loc). R02 có cùng lỗi các r02 ngày 05/12: Báo thoại 5/10 shot, hook yếu ("Báo, ra đây chị chải lông"), không câu hỏi kết, 41s/10 clip. R03: My solo 7 shot ~33s; giữ premise tai chọn lọc và hai câu đắt r02 ("tin nhắn tự động" — chuyển thành My dịch cái nhắm mắt; "thuê bao vừa tắt máy" — My kết khi Báo úp cằm); twist mới: gài "bánh này tên là đi tắm", Báo chồm dậy khựng rồi tự ngắt kết nối; chốt câu hỏi hai vế "gọi tên hay nhắc đồ ăn". Ghi ràng buộc đạo cụ: bao bánh nhãn trơn không chữ (chống lỗi chữ giả). Lập wardrobe.md đề xuất (áo thun nâu sữa + quần âu đen) chờ duyệt. Lưu r02 tại prep/before-r03/script.md. Chưa tạo frame/media; r03 + trang phục chờ duyệt.

## 09/12/2026 — Richard duyệt r04 + lập gói bàn giao Muse

Richard duyệt kịch bản r04 trong chat. Script header ghi ĐÃ DUYỆT (trang phục đề xuất và frame/gen chưa duyệt). Đã lập: episode.yaml (schema 2, 7 shot, approved_for_generation=false); 14 prompt input/prompts/ (7 image + 7 motion, tiếng Việt); 4 references copy từ ep026 (hash khớp; không có ref trang phục vì set đang đề xuất thuần); production/muse-handoff.md (gate trang phục trước khi dựng frame, kế hoạch frame A–D có dùng lại frame nằm mắt nhắm cho sh010/sh020/sh050); tracker ep028 → ready_for_muse. Chưa tạo frame/media; chờ Richard duyệt trang phục và phân công Muse.

## 09/12/2026 — Richard chỉ định trang phục: váy SANJOLI đen

Richard chỉ định giữ nguyên váy tập trước nhưng màu đen → đầm maxi lụa hai dây SANJOLI màu đen (bộ đen đã dùng ep006, ref `02_characters/thao-my/wardrobe/sanjoli-maxi-dress-black-reference.png`, hash `c65c647d…`, copy nguyên byte vào input/references). wardrobe.md chuyển ĐỀ XUẤT → ĐÃ CHỈ ĐỊNH. 7 image prompt đổi khối trang phục + re-hash; episode.yaml thêm wardrobe source cho cả 7 shot + cập nhật hash; muse-handoff cập nhật: bỏ gate trang phục, gốc dựng frame = 5 frame ep026 duyệt 08/12 đổi màu trắng→đen bằng Nano Banana. Tracker cập nhật ghi chú. Chưa tạo frame/media.

## 09/12/2026 — R05: viết lại thành talking-head một góc máy (chuyển đổi format mới)

Richard duyệt hướng chuyển đổi format talking-head (học model kênh "Đào Dũng | Hanoi") trong chat 09/12 và yêu cầu 3 kịch bản viral thay ep028–ep030. R05 "Nhầm Lương": My kể chuyện vào máy, 1 góc cố định máy tĩnh, 5 clip ~38s cùng 1 frame nền (chỉ đổi tư thế tay), Báo nằm nền im không thoại, trụ tiền/công việc, hook số tiền 33 triệu rưỡi, twist mail thưởng nằm spam, câu hỏi hai vế bật/tắt thông báo ngân hàng. Tiêu đề theo công thức lặp lại mới: "Công ty chuyển nhầm 25 triệu cho tôi, chỉ vì một email." Trang phục đề xuất dùng lại váy SANJOLI đen làm "đồng phục" kênh cho ep028–030. Đề xuất đổi tên folder → ep028-nham-luong, chờ duyệt. Lưu r04 tại prep/before-r05/script.md. Handoff Muse r04 tại production/muse-handoff.md BẤT HOẠT khi r05 được duyệt — cần handoff mới. R05 nháp chờ duyệt; chưa tạo prompt/frame/media.

## 09/12/2026 — R06: viết lại sau phản hồi "không hay, làm sao lấy được comment"

Richard chê r05: kể chuyện khép kín, khán giả không có phe để chọn, không có gì để sửa, câu hỏi kết quá dễ trả lời. R06 gắn 3 cơ chế lấy comment: (1) My làm điều 50% khán giả sẽ chê — tuyên bố "người lớn phải trả lại" nhưng thực đợi 4 ngày xem có ai đòi (tự vạch mặt, điểm khán giả muốn sửa); (2) câu hỏi kết chuyển sang hỏi chuyện người xem "đợi người đòi hay tiêu luôn cho khỏi đấu tư tưởng" — hai vế đều phải bảo vệ bản chất; (3) caption mời kể chuyện tiền lạ. Thêm punch tự giễu "căng thẳng bốn ngày vì tiền của chính mình". Giữ format talking-head 1 frame nền, tiêu đề công thức, spec gen/giọng/hậu kỳ như r05. Lưu r05 tại prep/before-r06/script.md. Chưa duyệt, chưa gen.

## 10/12/2026 — R07 "Lương Nhầm": viết lại sau phản hồi "quá nhạt, cần viral"

Richard chê r06 nhạt. Chẩn đoán: twist "tiền là thưởng của mình" xả hết căng thẳng, câu hỏi có đáp án đúng giáo trình. R07: tiền chuyển nhầm là lương đồng nghiệp cùng vị trí (33,5tr vs 8,5tr); My trả lại trong 7 phút, 6 phút đầu chụp màn hình; đồng nghiệp tiết lộ "đòi gấp đôi, họ đồng ý luôn"; câu hỏi "mang ảnh lên sếp hay xóa đi nộp CV chỗ khác". 4 điểm cãi + đề xuất open loop phần 2 (chờ Richard chốt). Lưu r06 tại prep/before-r07/script.md. Chưa duyệt, chưa gen.

## 10/12/2026 — R08 "Bạn Vay Tiền": đổi tình huống theo phản hồi "chưa đủ đời, chưa phổ thông"

Richard: r07 tốt hơn nhưng chưa chạm số đông. R08 đổi sang chuyện bạn thân vay 5 triệu tám tháng không trả, đăng story iPhone mới; My comment đòi công khai; bạn trả kèm "Trả cho đứa tính toán" rồi chặn. Câu hỏi "đòi thẳng hay bỏ tiền giữ bạn". Đề xuất folder ep028-ban-vay-tien. Lưu r07 tại prep/before-r08. Chưa duyệt, chưa gen.

## 10/12/2026 — Richard duyệt r08 + lập gói bàn giao Muse

Richard duyệt kịch bản r08 "Bạn Vay Tiền" trong chat. Đã cất hồ sơ cũ r04 vào `prep/before-r05/production/` và lập hồ sơ mới cho r08: `script.md` đánh dấu đã duyệt, `wardrobe.md` (đề xuất váy SANJOLI đen, chờ chốt cùng frame đầu), 12 prompt tại `input/prompts/` (`sh010`–`sh060`), `episode.yaml` (schema 2, revision 2, 6 shot, SHA-256 đầy đủ), `production/muse-handoff.md`. Tracker chuyển `ready_for_muse`. Chưa tạo project Flow, chưa gen frame/clip.


## 10/12/2026 — R09: cập nhật sau review kịch bản

Lưu bản r08 tại `prep/before-r09/script.md`. Sau review và xác nhận từ Richard ("đăng bài nhé"), cập nhật đồng bộ r09 (`script.md`, `episode.yaml` rev3, 5 prompt `sh020-image`, `sh020/sh040/sh050/sh060-motion`, `wardrobe.md`, `production/muse-handoff.md`, `production-tracker.csv`): (1) đổi "đăng story / comment story" sang "đăng bài / bình luận thẳng dưới bài" (chặt logic đòi công khai, giảm từ tiếng Anh cho Veo/TTS); (2) đổi câu hỏi kết `sh060` sang "bạn đòi công khai như tôi, hay nhắn riêng cho êm?" (chia phe 50/50); (3) đổi tư thế `sh020` sang cầm điện thoại lướt rồi ngẩng lên nhướng mày, đồ họa bài đăng chèn nổi Remotion; (4) rút gọn nhịp `sh050` còn 16 từ để chừa khoảng đứng hình + SFX cuối. Chưa tạo project Flow, chưa gen frame/clip.

## 11/12/2026 — Đổi số ep028-nghe-chon-loc → ep029-ban-vay-tien

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.
