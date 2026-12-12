# Work log — ep028-bao-cham-diem (trước là test-bao-cham-diem)

Test format mới sau scan flop 10/12 (TikTok 3 video Báo 4–6/12 chỉ 3 view/0 like;
ep023 TikTok 0 / Facebook 7 view; ep024 TikTok 0 / Facebook 7 view).
Hướng mới: 1 góc đối diện cố định, My solo, Báo làm sếp chấm điểm trai, giọng native Veo.
Kịch bản v3 duyệt 14:14 10/12, xem script.md.

## Frame (Flow, project CNTM · TEST · Bao cham diem trai)

- Project: https://flow.google.com/project/44c7d05d-1a17-447c-bf52-81ee1e496cda
- Account: milo.lemur@gmail.com (PRO). Váy SANJOLI kem (ep027), mặt ThaoMy002.
- v1 asset 665cbeef (14:21 10/12) — REJECT: My lệch trung tâm, nửa người không cố định.
- v2 asset 5f8cf692 (14:49) — khá ổn, đầu Báo bị cắt, còn đốm trắng trên váy.
- v3 asset cb887da2 (14:56) — rộng hơn, Báo đủ người, ngực chưa đủ đầy.
- v4 asset 6a103505 (16:15) — DUYỆT 16:26: My giữa khung, Báo nằm trên đùi, 2 tay trên đầu Báo.
  File: input/references/frame-v4-approved.png, SHA-256
  119b2b4fd536caffb9ab8882f4cde0f4b54028ca5b7cc8fe7ec80834b15975f3.

## Clip (Frames-direct, Agent OFF, Veo 3.1 Lite, 9:16, 8s, 10cr/clip — tổng 50cr)

| Clip | ID | 720p (gốc) | 2K (1080p upscale) |
|---|---|---|---|
| 1 | 54dcd243-6c7e-440f-a6a6-e6ae940e7166 | sess-769391215/...-1-...2cdefd3d.mp4 | sess-2581902033/...-0-...2cdefd3d_1080p.mp4 |
| 2 | 037baac2-c072-4851-bc11-2579784e01ce | sess-769391215/...-2-...f128badb.mp4 | sess-2581902033/...-1-...f128badb_1080p.mp4 |
| 3 | f2b6353f-6b68-454f-98a3-6d91849f2d1c | sess-769391215/...-3-...140fe379.mp4 | sess-2581902033/...-2-...140fe379_1080p.mp4 |
| 4 | 5fa2f0e8-34d5-4c19-a167-c69022c114a0 | sess-3297554426/...-0-...87a87289.mp4 | sess-2581902033/...-3-...87a87289_1080p.mp4 |
| 5 | 60e2a4f2-4eaa-4416-a541-05e7a9f36a16 | sess-571097446/...-0-...04d813a8.mp4 | sess-2581902033/...-4-...04d813a8_1080p.mp4 |

Clip 3/4 từng cắt đuôi (4,5s / 6,5s) theo báo lặp của Flow; Whisper trên file thật sau đó
cho thấy mỗi clip chỉ nói đúng 1 lần, đủ 95 từ, không lặp, không outro "đăng ký kênh" —
báo lặp là artefact của trình xem Flow. Clip 3 cắt 4,5s từng cắt mất "Trừ ba mươi điểm.",
đã sửa lại 0–6,5s từ master v1.
Tất cả clip: 720p 7,93s; 2K 7,85s. Upscale 1080p: mỗi clip ~11 phút, lần bấm đầu chỉ
chạy upscale (toast), phải tải lại bằng download-capture mới có file thật.

## Master

- v1 (31,53s): Boxed in hoa, crop 700:1244, dấu sao còn, clip 3 sửa 4,5s→6,5s.
- v2 (33,50s): 2K, thẻ tiêu đề 2s riêng, crop 840:1493, dấu sao còn.
- v3 (31,51s): tiêu đề đè lên video 0–2s, phụ đề số, crop cân 2 bên 600:1067:240:350.
- v4 (31,51s): crop 680:1208:200:340, giữ cả 2 khuỷu tay, dấu sao hết nhờ đáy crop.
- v5 (31,50s): My cân giữa, tiêu đề 92px, phụ đề chữ trắng viền đen hiện cả câu (chữ thường).
- v6 (31,51s): về lại Boxed (chữ thường) vì kiểu cả câu lấp con chó.
- v7 (34,27s) — DUYỆT 11/12: "0 điểm" thay "Không điểm"; đuôi clip 5 kéo 6,5s→6,9s
  cho từ "trước" trọn vẹn; tiếng cười Track 1 (2,1s) cuối video sau 0,25s lặng.
  SHA-256: 5fb75853c5694957d4d0ef70a8a4d3c40513fe74d2e03420a88d7f9084cfe2f2.
  Spec: 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz. SRT: delivery/master-v7.srt.
  Còn tồn tại: clip 5 khung My nhắm mắt cười; thân Báo chạm mép phải giữa clip.

## Đăng

- Hẹn 08:00 CN 13/12 cả 2 bên (đổi từ 19:00 sang 8h sáng theo yêu cầu 10:41 11/12).
  TikTok ĐÃ HẸN: mã 7717887377145974023, nhãn AI bật, bìa 00:03, caption đúng.
  Facebook ĐÃ HẸN: mã 1859658715250834, story bật, caption đúng.
  Lưu ý Facebook: nhãn AI không có chỗ bật lúc hẹn (kiểm sau lên sóng);
  bìa không chọn được khung 00:03 (thumbnail không tải) nhưng preview hiện mặt My + tiêu đề.
  Kiểm lên sóng ~08:20 13/12 cả 2 bên; đối soát publications.csv sau lên sóng.
- Caption chốt: "Báo là con chó nhà tôi. Nó chấm bạn trai tôi trượt vì 4 lý do này 🐶 Ai cãi thì nuôi nó đi"
- Luật mới 11/12 10:41: 1 ngày 2 videos để đo lường, thay ảnh/post text — luật 1 video/ngày (5/12) bỏ.
- Tiếng cười Track 1: ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3, CC BY LittleRainySeasons.
  Richard lệnh 11/12 BỎ ghi nguồn (giấy phép bắt buộc ghi nguồn; Bee đã báo 1 câu, Richard vẫn quyết bỏ).

## Lưu trữ

- mp4 KHÔNG đưa vào git theo quy tắc 2026-12-08 (delivery/generated *.mp4 trong .gitignore);
  hash + clip ID ở trên là bằng chứng. Master/clip gốc giữ local tại
  ~/workspace/test-bao-cham-diem/ và ~/workspace/browser_downloads/.
- Commit này chỉ gồm hồ sơ chữ + frame v4 + SRT + manifest. Không động vào file
  ep024/ep025 work-log và publications.csv đang sửa dở (không phải việc của commit này).

## 11/12/2026 — Đánh số chính thức ep028-bao-cham-diem

Đổi thư mục `test-bao-cham-diem` → `ep028-bao-cham-diem` bằng `git mv` theo lịch đăng 08:00 CN 13/12 (ngay sau `ep027-nhan-chung`); các tập sau dịch lùi 1 số. Giữ nguyên manifest/master/SRT và tên project Flow thực tế.

## 12/12/2026 — Master v8 (crop rộng hơn + title pill vàng), hẹn lại

- 10:44 Richard chê master v7 mờ. Nguồn không phải vấn đề (5 clip đã tải bản 2K
  upscale 1080×1920 trước khi dựng, chỉ v1 dùng 720p); mờ do crop 680×1208
  phóng ~1,59× lên 1080×1920.
- Master v8 xong 13:06: crop **712:1266:226:170**, phóng **1,517×**. Rộng 800+
  không làm được mà vẫn sạch dấu sao + cân mặt: 3 dấu sao cố định phía phải
  (trên-phải x966–1075/y518–673, quầng từ x941; giữa-phải x970–1074/y1460–1660;
  dưới x846–937/y1680–1860) và tâm mặt thật x≈592 (số 560 cũ đo sai, v7 mặt
  lệch phải ~54px). Trần rộng ~712–720; chọn 712 (mép phải 938, đáy 1436,
  mặt ra x≈555, 2 khuỷu tay trong khung). Nét hơn khiêm tốn (~4,5% ít phóng).
- Title kiểu ep029: chữ đen Noto Sans Display Black 100px trên pill vàng
  #FFD400 bo góc, pill 1027×176 y145–321 (cách mép trên 145px, không chạm tóc),
  hiện 2s đầu. Bìa delivery/ep028-cover-v8.png (t=0,2s, title hiện ở thumbnail).
- Còn lại identical v7 (trim, giọng native, Boxed chữ thường + số, laugh Track 1
  cuối). Quét dấu sao sạch cả 34 khung 1fps, không delogo. SHA master-v8
  c652be72… (1080×1920, 30fps, 34,30s, 67,4MB — encode ultrafast CRF19 vì
  encode medium bị tranh CPU; mp4 vẫn không vào git theo quy tắc 2026-12-08).
- Richard DUYỆT v8 13:18. Bài hẹn v7 cũ: Richard tự xóa (TikTok xóa thật;
  Facebook 1859658715250834 vẫn còn trong Planner lúc kiểm 13:20, Bee cho xóa).
- Caption rút ngắn theo luật caption ngắn 12/12: "Báo chấm bạn trai tôi trượt
  vì 4 lý do này 🐶" (thay caption chốt 11/12).
- **Hẹn lại 08:00 CN 13/12 cả 2 bên**: TikTok 7718300441972329736 (nhãn AI bật,
  bìa title upload); Facebook 1023627763540278 (story ON, bìa title upload;
  nhãn AI không có nút lúc hẹn — kiểm/bật sau lên sóng). Kiểm lên sóng 08:20 13/12.
