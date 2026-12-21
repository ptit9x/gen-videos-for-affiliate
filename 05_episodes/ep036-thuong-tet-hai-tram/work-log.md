# Work log — ep036-thuong-tet-hai-tram

## 2026-11-22 13:30 — Lưu tư liệu nguồn + draft kịch bản, chưa gen

- Richard gửi link share Facebook reel Chuyện đời daily ("Lý do vợ chọn chồng vì ngủ không ngáy", 29,95s) và dặn: kịch bản này nữa.
- Trình duyệt mở được reel (id 1687774499562746, caption + counts đầy đủ) nhưng không phát được video và không tải được file (Getfvid không vào được, FDOWN bị chặn, trình duyệt báo không hỗ trợ download). Bee tải trực tiếp bằng yt-dlp từ link reel Facebook, về đủ file 1440×2560/29,95s/6,99MB, sha256 `fc5caa7b…18dfe`; đối chiếu với bản repost YouTube Shorts https://www.youtube.com/watch?v=43cT_NWE90E (cùng 29,98s). Transcript bằng faster-whisper base local (model tại `~/MoneyPrinterTurbo/models/whisper-base`, đọc audio bằng numpy vì PyAV lỗi `metadata_errors`); đã sửa các lỗi nghe có hệ thống theo ngữ cảnh + chữ phụ đề cháy sẵn trong video + transcript indexed của trình duyệt — cả 3 nguồn khớp từng câu. Soi frame tại 1s/16s/19s/21s/24s/27s để xác nhận người nói từng câu, bối cảnh phòng khách/sofa, váy lụa kem + áo thun be, outro biển hiệu.
- Lưu ý file: bản lưu trong repo là bản hệ thống re-encode (12.890.778 byte, sha256 `a5c04b23…cc16`) — đã kiểm chứng lại bằng Whisper: transcript khớp từng câu với bản gốc, nội dung không đổi. `/tmp` đã bị wipe giữa chừng nên file `/tmp/chuyendoidaily-ngay-fb.mp4` mất; bản repo lấy lại bằng `cp -L` từ symlink `your_files/` → goals dir.
- **15:23 Richard lệnh đổi chiều:** "Đổi thành sao anh lại chọn em" → draft đổi toàn bộ: My hỏi Nam (thay vì chồng hỏi vợ), My nằm gối đầu lên đùi Nam (thay vì chồng nằm lên đùi vợ), "mấy ông kia" → "mấy cô kia".
- **15:23 Richard lệnh kết "Cút.":** "xong đoạn cuối là ThaoMy nói cút" → sh070 My bật dậy, hất đầu anh ra khỏi đùi, nói "Cút.", thay cho reaction câm sốc của reel gốc.
- Viết `script.md` draft: phỏng theo reel gốc, viết lại giọng Bắc, đổi chiều + kết "Cút." theo lệnh, 7 shot × 8s = 56s (bằng ep021 rev2; phương án cắt sh030 → 48s đã ghi trong script). Reel gốc là vợ chồng → draft CHUYỂN thành bạn trai/bạn gái cho khớp chặng 1 hẹn hò của series.
- `episode.yaml` draft: 7 shot, chưa prompt, chưa frame, `approved_for_generation: false` tất cả.
- Số tập: ep001–023 đều đã có tên nên tập mới là ep024 — slot trống tiếp theo.
- Chưa làm gì thêm: chưa duyệt kịch bản, chưa làm frame, chưa gen clip. Bước tiếp theo chờ Richard duyệt kịch bản (và chốt: chàng trai là ai — Nam ep008 (đề xuất) / Thảo ep021 / người mới; giữ đồ theo reel gốc hay đổi đồ; bối cảnh phòng khách lấy location nào).

## 2026-11-22 15:25 — Richard DUYỆT kịch bản, CHỐT Nam ep008

- Richard gật widget "Duyệt, dùng Nam ep008".
- Cập nhật hồ sơ: `script.md` trạng thái → kịch bản đã duyệt 22/11, chàng trai chốt Nam ep008 (mặt `nam-front-v002.jpg`, sha `340a246d…d1f`, nhân vật Flow "Nam" đã tạo ở project ep008, reusable); `episode.yaml` editorial_status `draft` → `script_approved`; `wardrobe.md` cập nhật theo.
- Trang phục My (váy lụa hai dây kem) + bối cảnh phòng khách lấy theo đề xuất trong draft đã duyệt — đổi được trước khi làm frame nếu Richard nói.
- Validator mặc định đạt (exit 0, chỉ thiếu frame/giọng như mọi draft). Commit riêng scope ep024 sau khi validator đạt, không gom file ep009/ep008 đang dở trong repo; push bằng GIT_SSH_COMMAND đã ghi ở AGENTS.md (lỗi host key 22/11).
- Bước tiếp theo: làm 7 frame (project Flow riêng `CNTM · EP024 · Ngủ Không Ngáy`, 0 credit) — chờ Richard gật làm frame, hoặc đổi đồ/location trước.

## 2026-12-01 — Đánh giá kịch bản: ĐỀ XUẤT BỎ

- Đánh giá lại dãy ep19–ep31: tập này nhạt và loãng nhất (56s = 7 shot chỉ cho joke ngủ ngáy cũ, lặp cú chốt "Cút." của ep001, rủi ro Veo không sinh được tiếng ngáy).
- Tạm chuyển `editorial_status: draft` trong `episode.yaml` và gắn ghi chú `[ĐỀ XUẤT BỎ]` đầu `script.md`; giữ nguyên tài nguyên gốc chờ Richard gật xóa hẳn.

## 05/12/2026 — đổi số theo yêu cầu Richard

- Chèn “Phí Giữ Bí Mật” vào ep023: `ep024-ngu-khong-ngay` → `ep025-ngu-khong-ngay`. Nội dung, revision, trạng thái duyệt, take và URL Flow giữ nguyên.
- Các mục nhật ký/nguồn và tên project Flow cũ giữ số tại thời điểm ghi; chưa đổi tên project trên UI.

## 05/12/2026 — chèn Ai Bày vào ep024

- Richard duyệt bản dài “Ai Bày?” và chỉ định ep024; `ep025-ngu-khong-ngay` → `ep026-ngu-khong-ngay`.
- Đã kiểm tra SHA-256 toàn bộ file trước/sau di chuyển, nguyên byte trước khi cập nhật ID/đường dẫn hồ sơ chữ. Giữ media, revision, trạng thái duyệt và Flow URL. Nhật ký cũ và tên project thực tế giữ nguyên.


## 05/12/2026 — Ưu tiên loạt Báo

Richard yêu cầu lùi các tập với các anh trai. Đổi slot ep026-ngu-khong-ngay → ep036-ngu-khong-ngay; giữ thoại, revision, trạng thái duyệt, nguồn và project Flow thực tế. Không gen hoặc đăng bài.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep036-ngu-khong-ngay → ep035-ngu-khong-ngay bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep035-ngu-khong-ngay → ep036-ngu-khong-ngay

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R02: thay bằng kịch bản Talking-head "Thưởng Tết Hai Trăm Nghìn" theo chốt của Richard

Richard chốt thay kịch bản cũ "Ngủ Không Ngáy" bằng kịch bản Talking-head 1 góc máy cố định **"Thưởng Tết Hai Trăm Nghìn"** (r02), áp dụng luật mở thẳng xung đột mạnh nhất trong 2 giây đầu + kết bằng câu hỏi cụ thể hai vế chia phe kiểu bài ảnh nhiều comment, và dùng lại frame sh010 v2 ep031 đã duyệt (váy SANJOLI đen, My ngồi đối diện máy cầm điện thoại màn hình tắt, Báo nằm nền phải; project gốc https://flow.google.com/project/a0d8ec71-af47-44ca-9d0e-0223947d2866, asset cee8050f, acc milo.lemur@gmail.com PRO). Đã lưu toàn bộ bản cũ vào `prep/before-r02/`, lập mới `script.md`, `wardrobe.md`, `episode.yaml` (rev 2), `edit/manifest.yaml`, 5 ảnh `input/references/`, frame gốc `input/frames/sh010-frame-v2-reused-from-ep031.png`, 12 prompt `input/prompts/sh010..sh060` (1 câu ≤17 từ/shot, không từ tiếng Anh, bỏ câu cấm chữ dài) và `production/muse-handoff.md`. Giữ `approved_for_generation: false` chờ trình frame xác nhận trước khi bấm gen theo luật 26/11.

## 14/12/2026 — Richard duyệt kịch bản + chốt váy SANJOLI đen

Richard xác nhận duyệt kịch bản và chốt cả 4 tập `ep032`, `ep033`, `ep034`, `ep036` dùng váy SANJOLI đen (`ep031` v2). Trạng thái `ready_for_muse`; giữ `approved_for_generation: false` tới khi trình frame xác nhận trước lúc bấm gen clip theo luật 26/11.

## 14/12/2026 — R03: xóa kịch bản cũ + đan xen 2 cảnh nhân vật `Phúc` nói trực tiếp

Theo yêu cầu Richard: (1) xóa sạch thư mục `prep/` chứa các bản kịch bản cũ; (2) tránh để Thảo My tự nói một bối cảnh từ đầu đến cuối gây buồn tẻ — chuyển sang cấu trúc 7 shot (~37–40s sau trim): My (váy SANJOLI đen `ep031`) mở đầu 2s → cắt sang `Phúc` (`phuc-front-casting-20261118-v001.png` từ `02_characters/`) nói câu châm ngòi trực tiếp (`sh020`) → cắt về My **nhếch mép cười** dẫn tiếp (`sh030`) + cảnh 2 của `Phúc` (`sh050`) → My phản đòn, twist beat Báo + SFX (`sh060`) và câu hỏi kết 2 vế (`sh070`). Đã cập nhật đủ 14 prompt, `episode.yaml` (rev 3), `wardrobe.md`, `edit/manifest.yaml` và `production/muse-handoff.md`.

## 14/12/2026 — Đổi tên thư mục `ep036-ngu-khong-ngay` → `ep036-thuong-tet-hai-tram`

Chuẩn hóa tên thư mục tập khớp chủ đề kịch bản mới theo yêu cầu Richard; cập nhật `00_docs/production-tracker.csv` và `05_episodes/README.md`. Mọi file nguồn và SHA-256 trong tập giữ nguyên byte.

## 17/12/2026 — R04: chỉnh nhịp theo số liệu kênh 17/12

Phân tích board sức khoẻ kênh 17/12 (`07_analytics/channel-health-board-2026-12-17.json`) cho thấy retention là nút thắt (xem TB TikTok 1,58–4,54s, completion 0–6,3%). Theo lệnh Richard "update kịch bản": (1) rút mục tiêu dựng về ~28–35s (ep036: 37–40s → 33–35s; ep037: 34–38s → 32–34s; ep043: 34–38s → 32–35s), cập nhật nhịp từng shot trong storyboard; (2) thêm yêu cầu chữ lớn trên màn hình từ frame đầu — title pill hiện ngay giây 0 làm payoff teaser ≤5s; (3) chuyển mồi comment chính sang comment ghim đặt NGAY KHI ĐĂNG (câu hỏi chọn phe) + trả lời mọi comment trong giờ đầu, vì đa số người xem không tới hộp chữ cuối. Thoại và shot giữ nguyên bản duyệt r03 14/12; `episode.yaml` + `edit/manifest.yaml` lên rev 4 (r04). Frame chưa gen, chưa duyệt frame mới.

Richard DUYỆT r04 trong chat 17/12/2026 ("duyệt"). Kịch bản chốt, chuyển sang bước dựng/trình frame (luật 26/11: trình frame duyệt trước khi gen clip). ep037 + ep043: editorial_status draft → script_approved trong episode.yaml và production-tracker.csv; ep036 đã là script_approved từ trước.

## 17/12/2026 — R05: nâng độ "bậy" thoại theo lệnh Richard

Richard chốt hướng content bậy/gây tranh cãi hơn ("có" trong chat 17/12, sau khi duyệt r04). Thay đổi: xem script.md revision note của r05 (ep036: sh060 mỉa xoáy ngược 'người một nhà'; ep037: sh040 đỉnh ghen vô lý đòi 'gặp phụ huynh'; ep043: CHỐT twist phũ sh060 đã ghi sẵn từ r03 — 22 từ, ngoại lệ có kiểm; frame sh060 v1 chìa tay trống không còn khớp, buộc dựng lại Nano Banana kèm đợt sửa continuity). episode.yaml + manifest lên rev 5; prompt sh040/sh060-motion tương ứng cập nhật + SHA-256. editorial_status giữ script_approved.

## 18/12/2026 — Dựng master v1 (Richard duyệt 7 clip + giọng lồng sh010/sh030)

- Clip: sh010/sh030 clone ThaoMy (dub), sh020/sh040/sh050/sh060/sh070 native. Onset verify energy 48kHz bucket 0.1s.
- Trim (in–out, thoại): sh010 0.30–5.95 (0.76–5.42), sh020 0.30–5.65 (0.70–5.20), sh030 0.35–6.55 (0.80–6.10), sh040 1.50–6.95 (gõ điện thoại ~1.1s, thoại 2.60–6.50), sh050 0.30–4.75 (0.70–4.30, cắt outro thì thầm đuôi), sh060 0.30–4.25 (0.70–3.80), sh070 0.15–5.45 (0.60–5.00) + freeze 2.0s. Hard cut, concat filter.
- Crop 612×1088 x=54 (loại sao AI + chữ Veo góc dưới phải, không vá), scale lanczos 1080×1920/30fps. Master 38.40s, 1152 frame, A/V lệch 0.05s.
- Title pill vàng #FFD400 "Thưởng Tết / 200 nghìn" 132px 2 dòng (1 dòng bị ép 76px), hiện 2s đầu, không che mặt. Bìa delivery/ep036-cover-v1.png lấy khung t=1.0 có title.
- Overlay sh040: thẻ bài đăng xe (Remotion CarPostCard, xe sedan đỏ generic không logo + nơ, comment của My bên dưới) frame 525–680, góc phải trên, không che mặt/phụ đề.
- Phụ đề Boxed Remotion từ thoại script, 105 từ, render 5 chunk ≤231 frame concurrency 1, brightness 98–125 không frame đen. SRT delivery/ep036-master-v1.srt 7 cue khớp script.
- Hộp câu hỏi: onset frame 945 = 31.50s, đúng onset từ đầu sh070 (31.50s), giữ qua freeze tới hết; grab tại từ đầu/mid/freeze xác nhận.
- Laugh Track 1 burst 30.68–31.23s ngay sau câu chốt sh060 (thoại dứt 30.60), kết trước thoại sh070 31.50, mix numpy, L/R corr 1.000, không đè thoại.
- Loudnorm I=-15.50 LUFS TP=-1.12. Master delivery/ep036-master-v1.mp4 sha a389c3aa…, 20.5MB. Chưa hẹn đăng — chờ Richard duyệt master, slot 19:00 19/12, caption chốt: "Tăng ca cả năm thưởng Tết 200 nghìn, chiều vợ sếp khoe xe 2 tỷ. 🐶"

## 19/12/2026 — Master v2: lùi overlay thẻ xe sh040 lên (Richard chê v1 che mặt)

- Richard xem v1: overlay thẻ bài đăng xe che mất mặt My, lệnh lùi lên. Đo mặt sh040 (visual grounding frame nocap t=19.5/21.0): mặt x421–745, y547–983; thẻ v1 x608–1076, y236–~776 đè mắt/má phải.
- Sửa CarPostCard.tsx: left 608→628, top 236→36, width 424→380, ảnh xe height 252→188, chữ comment 31→28px. Thẻ mới x628–1052, đáy ~514 (gồm bob/rotate) — trên trán mặt ~33px, không chạm mặt, không che phụ đề. Nội dung thẻ + frame hiện/ẩn 525–680 giữ nguyên.
- Chỉ render lại chunk-2 (frame 462–692, concurrency 1, muted, brightness 104–108 không frame đen); chunk 0/1/3/4 + audio nocap + title overlay dùng lại nguyên byte v1. Build edit/build_final_v2.py.
- Master v2 delivery/ep036-master-v2.mp4: 38.40s (video 38.40 / audio 38.35, lệch 0.05s như v1), 1080×1920/30fps, loudnorm I=-15.50 LUFS TP=-1.12 y hệt v1, sha 39e6e410…. SRT copy delivery/ep036-master-v2.srt, bìa giữ ep036-cover-v1.png (khung t=1.0 không đổi).
- QC grab sh040 t=18.0/19.2/21.0/22.3 (edit/qc-v2/): mặt My lộ trọn cả đoạn overlay, chữ comment đọc rõ 3 dòng, phụ đề/hộp câu hỏi (onset 31.50s)/laugh (30.68–31.23s) không đổi. Chưa hẹn đăng — chờ Richard duyệt v2, slot 19:00 19/12.

## 19/12/2026 — Chốt đường hẹn Facebook: Affiliate Partnerships gắn aff-0001

- Richard chốt 11:03: hẹn ep036 qua Affiliate Partnerships gắn váy đen SANJOLI aff-0001 (https://s.shopee.vn/5LDVnTeC4f) để có nhãn Commission eligible + thẻ sản phẩm, chấp nhận không upload cover (bìa frame đầu có mặt My + title pill).
- Bài hẹn Business Suite cũ (ID 1713299793803184, 19:00 19/12, bìa chưa gắn) chỉ xóa sau khi gắn sản phẩm thành công, tránh 2 bài cùng lên sóng. TikTok giữ nguyên bài hẹn cũ.

## 19/12/2026 — Đã thay hẹn Facebook ep036 qua Affiliate Partnerships

- Gắn sản phẩm aff-0001 thành công ngay lần tạo đầu: preview váy SANJOLI, Shop now, "This product link is eligible for commission", toast xác nhận bài sẽ hiện nhãn commission eligible.
- Nhãn AI bật trong composer, bìa giữ frame đầu (mặt My + title pill), share story trong composer để Off (kiểm/share lúc lên sóng 19:20).
- Bài hẹn Business Suite cũ 1713299793803184 đã xóa sau khi gắn sản phẩm xong, xác minh không còn trong Scheduled. Bài mới ID 3176659412666502 hẹn 19:00 19/12, đang Processing lúc kiểm. TikTok giữ nguyên.
