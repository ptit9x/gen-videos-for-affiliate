# Work log — ep032-rua-bat-ra-mat

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 44s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep032-ai-goi → ep031-ai-goi bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep031-ai-goi → ep032-ai-goi

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R03: thay bằng kịch bản Talking-head "Ra Mắt Rửa Bốn Mâm" theo chốt của Richard

Richard chốt thay kịch bản cũ "Ai Gọi?" bằng kịch bản Talking-head 1 góc máy cố định **"Ra Mắt Rửa Bốn Mâm"** (r03), áp dụng luật mở thẳng xung đột mạnh nhất trong 2 giây đầu + kết bằng câu hỏi cụ thể hai vế chia phe kiểu bài ảnh nhiều comment, và dùng lại frame v4 ep028 đã duyệt (váy kem, My ngồi đối diện máy, Báo nằm trên đùi; project gốc https://flow.google.com/project/44c7d05d-1a17-447c-bf52-81ee1e496cda, asset 6a103505-6e06-451b-b7bb-e6e0322e71be, acc milo.lemur@gmail.com PRO). Đã lưu toàn bộ bản cũ vào `prep/before-r03/`, lập mới `script.md`, `wardrobe.md`, `episode.yaml` (rev 3), `edit/manifest.yaml`, 5 ảnh `input/references/`, frame gốc `input/frames/sh010-frame-v4-reused-from-ep028.png`, 12 prompt `input/prompts/sh010..sh060` (1 câu ≤17 từ/shot, không từ tiếng Anh, bỏ câu cấm chữ dài) và `production/muse-handoff.md`. Giữ `approved_for_generation: false` chờ trình frame xác nhận trước khi bấm gen theo luật 26/11.

## 14/12/2026 — R04: chốt đồng phục váy SANJOLI đen (frame ep031) theo lệnh Richard

Richard chốt: "32, 33, 34, 36 dùng váy đen hết". Đã xóa frame váy kem `ep028` khỏi `input/frames/`, thay bằng `input/frames/sh010-frame-v2-reused-from-ep031.png` (sha `8f25cd94…`, project `ep031` asset `cee8050f`), đồng bộ toàn bộ 12 prompt, `script.md`, `wardrobe.md`, `episode.yaml` (rev 4), `edit/manifest.yaml` và `production/muse-handoff.md` sang váy SANJOLI đen + Báo nằm thảm nền phải (kèm gợi ý tái dùng thẳng 5 tư thế có sẵn của asset `cee8050f` và crop chuẩn `ep031` v2).

## 14/12/2026 — Richard duyệt kịch bản + chốt váy SANJOLI đen

Richard xác nhận duyệt kịch bản và chốt cả 4 tập `ep032`, `ep033`, `ep034`, `ep036` dùng váy SANJOLI đen (`ep031` v2). Trạng thái `ready_for_muse`; giữ `approved_for_generation: false` tới khi trình frame xác nhận trước lúc bấm gen clip theo luật 26/11.

## 14/12/2026 — R05: xóa kịch bản cũ + đan xen 2 cảnh nhân vật `Khôi` nói trực tiếp

Theo yêu cầu Richard: (1) xóa sạch thư mục `prep/` chứa các bản kịch bản cũ; (2) tránh để Thảo My tự nói một bối cảnh từ đầu đến cuối gây buồn tẻ — chuyển sang cấu trúc 7 shot (~37–40s sau trim): My (váy SANJOLI đen `ep031`) mở đầu 2s → cắt sang `Khôi` (`khoi-front-casting-20261118-v001.png` từ `02_characters/`) nói câu châm ngòi trực tiếp (`sh020`) → cắt về My **nhếch mép cười** dẫn tiếp (`sh030`) + cảnh 2 của `Khôi` (`sh040`) → My phản đòn, twist beat Báo + SFX (`sh060`) và câu hỏi kết 2 vế (`sh070`). Đã cập nhật đủ 14 prompt, `episode.yaml` (rev 5), `wardrobe.md`, `edit/manifest.yaml` và `production/muse-handoff.md`.

## 14/12/2026 — Đổi tên thư mục `ep032-ai-goi` → `ep032-rua-bat-ra-mat`

Chuẩn hóa tên thư mục tập khớp chủ đề kịch bản mới theo yêu cầu Richard; cập nhật `00_docs/production-tracker.csv` và `05_episodes/README.md`. Mọi file nguồn và SHA-256 trong tập giữ nguyên byte.

## 14/12/2026 — Dựng 6 frame v1, chờ Richard duyệt

Theo lệnh Richard "dựng 2 frame Khôi + trình đủ 7 frame duyệt": đã dựng 6 frame mới bằng media.generate_image, mỗi frame 1 lần edit trực tiếp từ ảnh gốc (không sửa nối tiếp): sh020 + sh040 Khôi edit từ `input/references/khoi-front-casting-20261118-v001.png` (cùng bối cảnh ghế gỗ đệm xanh, bàn gỗ đĩa táo, phòng khách truyền thống; sh020 cười xuề xòa cầm miếng táo, sh040 trợn mắt hốt hoảng); sh010 (giơ bốn ngón), sh030 (nhếch mép cười, điện thoại tầm ngực), sh050 (hạ điện thoại, nhướng mày cười mỉm), sh070 (khoanh tay) edit từ frame gốc ep031 `input/frames/sh010-frame-v2-reused-from-ep031.png`. sh060 dùng nguyên frame gốc ep031. Đã cập nhật `episode.yaml` first_frame + sha256 + frame_status pending_review cho 6 shot mới, giữ nguyên sh060 và `approved_for_generation: false` cả 7 shot; yaml parse kiểm tra đạt. QC trên disk: mặt/váy đen/son đỏ/nốt ruồi cằm trái/Báo thảm nền phải/phòng khách nhất quán 5 shot My; Khôi 2 shot cùng mặt, cùng áo polo, cùng bộ bối cảnh (góc máy hai cảnh hơi đối xứng, họa tiết đệm ghế lệch nhẹ); điện thoại màn hình tối, không chữ giả; dấu sparkle AI cháy trong file ở sh010 và sh060 (frame gốc ep031), các frame còn lại sạch. Chưa gen clip, chưa commit — chờ Richard duyệt đủ 7 frame theo luật 26/11.

## 14/12/2026 — Richard duyệt cả 7 frame, gen 7 clip

Richard duyệt tất cả 7 frame lúc 18:58 (kể cả lệch nhẹ bối cảnh 2 cảnh Khôi và sh050 nhướng mày hiền). Chuyển gen 7 clip Veo 3.1 Lite Frames-direct, 70cr dự kiến, acc milo PRO. Chưa commit.

## 14/12/2026 — Gen xong 7 clip (70cr, 520→450), QC trên disk

Gen 7 clip Veo 3.1 Lite Frames-direct trên Flow project https://flow.google.com/project/f5925088-d221-4289-943e-ac6fa57027f3 (acc milo PRO), tải 720p gốc về `generated/sh0X0/sh0X0-take001.mp4`, ghi takes `pending_review` vào episode.yaml. QC Bee: cả 7 clip 8.00s 720x1280 24fps có audio AAC, aHash frame đầu vs frame duyệt 0–5/256 (đúng frame), thoại đủ từ cả 7 câu (Whisper base, lỗi nghe nhầm dấu thanh là artifact ASR), onset 0–0.84s, thoại kết thúc 4.40–6.14s. Cờ đỏ: sh040 outro thì thầm thật từ ~5.5s (khuếch đại 4x nghe rõ câu "subscribe kênh") — cắt trước 5.5s khi dựng; giọng Khôi lệch hẳn giữa 2 clip (F0 sh020 150Hz vs sh040 250Hz) chờ Richard nghe quyết; sh030 màn hình điện thoại sáng lên giao diện app từ ~4s trái spec màn hình tối. Giọng My F0 229–267Hz (lệch 38Hz giữa 5 clip). Watermark "Veo" góc dưới phải cả 7 clip + sparkle AI sh060 — crop khi dựng master. Chưa dựng master, chưa commit — chờ Richard duyệt mặt + giọng từng clip.

## 14/12/2026 — Lồng clone ThaoMy sh010 theo lệnh Richard

Richard lệnh "lồng giọng tại sh010" 20:02, giọng native Veo shot này bị loại. Clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4 session ep032-dub, đã stop sau khi xong): gen 3 cụm x2-3 take + 2 take nguyên câu, chọn take nguyên câu full2 (span thoại 5,36s) atempo 1,09 đặt onset 0,15s khớp energy onset native, thoại clone 0,15–5,10s so cửa sổ native 0,15–5,05s. Tiếng gốc tắt hẳn, track dựng numpy 2 kênh. File: generated/sh010/sh010-take001-dubbed.mp4. QC: tương quan từng kênh với tiếng gốc -0,002 (không lọt), transcript Whisper base đủ 17 từ đúng thứ tự (nghe nhầm dấu thanh: mầm/bắt/xa/mồi/dừa), mean -21,2dB, đầu/đuôi im sạch. Chờ Richard nghe duyệt, chưa commit.

## 14/12/2026 — Richard duyệt sh020

Richard duyệt sh020 (Khôi native) lúc 20:27. Còn chờ chốt: bản lồng sh010, màn hình app sh030, giọng Khôi + outro sh040, giọng My sh050/sh060/sh070.

## 14/12/2026 — Richard duyệt sh030 giữ native

Richard chốt sh030 ổn, giữ giọng native lúc 20:33 (màn hình app sáng từ ~4s giữ nguyên). Còn chờ: bản lồng sh010, sh040 giọng Khôi + outro, giọng My sh050/sh060/sh070.

## 14/12/2026 — Richard duyệt sh040 native

Richard duyệt sh040 giữ giọng native lúc 20:33, chấp nhận giọng lệch sh020. Outro thì thầm từ ~5.5s vẫn bắt buộc cắt khi dựng master (trim ~5.3s). Còn chờ: bản lồng sh010, giọng My sh050/sh060/sh070.

## 14/12/2026 — Richard duyệt sh060 + sh070

Richard duyệt sh060 và sh070 lúc 20:34, giữ native. Còn chờ: bản lồng sh010, sh050 gen lại (lỗi 2 điện thoại).

## 14/12/2026 — Gen lại sh050 take002

Richard bắt lỗi sh050 take001 cầm 2 điện thoại giữa clip, lệnh gen lại. Take002 gen xong 10cr (450→440), file generated/sh050/sh050-take002.mp4 sha 63813d78. Bee soi frame 0.5/2/3.5/5/6.5s: không còn 2 điện thoại, điện thoại hạ khỏi khung sớm, tay trống. Chờ Richard duyệt take002 + bản lồng sh010.

## 14/12/2026 — Dựng master v1 (39,70s), chờ Richard duyệt

Richard duyệt đủ 7 shot 20:38 (sh010 bản lồng clone, sh050 take002). Dựng master v1 theo convention ep031: trim sh010 0–5.40, sh020 0.45–4.75, sh030 0.10–5.00, sh040 0–5.30 (cắt trước outro 5.5s), sh050 take002 0.25–6.45 (thoại đo thật 0.58–6.10), sh060 0.40–6.30, sh070 0–5.00 + freeze 2.7s hộp câu hỏi; tổng 39,70s/1191 frames. Crop đều 582x1036@x69 từ 720p (đáy 1036 trên sparkle sh060 đo y1112–1223 + watermark Veo), lanczos upscale 1080x1920, concat FILTER, không vá patch. Audio mix numpy cân gain thoại rms 0.11, Laugh Track 1 burst 31.39–31.94s sau câu twist sh060, loudnorm -15.51 LUFS TP -2.50. Title pill vàng "Ra mắt rửa 4 mâm" 2s đầu (font 92px vì 132px tràn khung, pill y172–315). Phụ đề Boxed 3 từ/trang chữ thường + số (104 từ sh010–sh060, sh070 chỉ hộp câu hỏi freeze), thẻ hóa đơn 250.000đ sh030 (từ clip 2.6s) + sh040 (từ +0.3s) góc trái trên. Remotion 5 chunk ≤287 frames concurrency 1 muted, brightness 92–111 không chunk đen. Master delivery/ep032-master-v1.mp4 (39,700s, 1080x1920 30fps H.264 yuv420p AAC 48kHz, 22,3MB, sha 453cddc6), bìa delivery/ep032-cover-v1.png (khung t=1.0 có title), SRT delivery/ep032-master-v1.srt 7 cue. QC: transcript master đủ 7 câu đúng thứ tự (nhầm dấu thanh là artifact ASR), đuôi freeze im rms ~0, vùng outro sh040 khuếch đại 4x không còn câu subscribe, corner 7 shot sạch sparkle/watermark, phụ đề không che mặt Báo, thẻ hóa đơn không che mặt. Nit: Báo bị crop cụt phần dưới ở shot My nằm thảm (mặt còn rõ ở sh060), title font nhỏ hơn mẫu 132px. Chưa commit, chưa đăng — chờ Richard duyệt master.

## 14/12/2026 — Hẹn đăng 19:00 15/12 cả 2 bên

Master v1 Richard duyệt. Facebook scheduled ID 2220551322189825 (bìa upload + story ON lúc hẹn, Planner không hiện preview kiểm lại), TikTok 7719161399854894354 (nhãn AI ON lúc hẹn). Caption 1 dòng đúng chốt. Kiểm lên sóng 19:20 15/12 đã đặt lịch. Richard đổi luật 1 video/ngày từ 16/12, 15/12 giữ 2 video.

## 15/12/2026 — Kiểm lên sóng 19:21–19:30: ĐÃ LÊN SÓNG đúng 19:00 cả 2 bên

Kiểm trạng thái công khai thật qua trình duyệt (cron ep032-airing-check). TikTok 7719161399854894354 mở/phát được, caption đúng nguyên văn "Về ra mắt bị đẩy 4 mâm bát, tôi thuê thợ đến rửa luôn. 🐶", bìa lưới mặt My giơ 4 ngón + title pill vàng "Ra mắt rửa 4 mâm" (mép trên pill hơi crop trên lưới, khung mở đầu hiện đủ), nhãn AI có ("Creator labeled as AI-generated"), 3 view lúc 19:23 → 4 view lúc 19:30, không gặp captcha. Facebook reel thật 1073138855813157 (khác scheduled ID 2220551322189825; Business Suite content_id 1261356959557127), Published "Tue Dec 15, 7:00pm", Public, caption đúng nguyên văn, bìa lưới + thumbnail Edit reel đúng khung title pill vàng + mặt My, story đã lên Public (card 2/2, ~19:27 hiện 26m, chưa người xem), NHÃN AI ĐÃ BẬT sẵn (switch "Add AI label" ON khóa trong Edit reel, preview "AI content", About AI content "Likely made with AI") — không phải bật bổ sung; badge AI không render cạnh tên Page trên feed nhưng cài đặt xác nhận đã bật. View Facebook 4 lúc 19:24 → 8 lúc ~19:30. Không sửa gì cả 2 bên. Còn tay Richard: share story TikTok + ghim comment TikTok "Tag đứa sắp về ra mắt nhà người yêu vào xem trước.". Đã ghi publications.csv, chưa commit/push.
