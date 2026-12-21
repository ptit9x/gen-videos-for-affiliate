# Work log — ep033-hop-lop-chia-deu

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 11 shot thoại, mục tiêu dự kiến 46s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep033-choi-tron-tim → ep032-choi-tron-tim bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep032-choi-tron-tim → ep033-choi-tron-tim

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R03: thay bằng kịch bản Talking-head "Họp Lớp Chia Đều" theo chốt của Richard

Richard chốt thay kịch bản cũ "Chơi Trốn Tìm" bằng kịch bản Talking-head 1 góc máy cố định **"Họp Lớp Chia Đều"** (r03), áp dụng luật mở thẳng xung đột mạnh nhất trong 2 giây đầu + kết bằng câu hỏi cụ thể hai vế chia phe kiểu bài ảnh nhiều comment, và dùng lại frame sh010 v2 ep031 đã duyệt (váy SANJOLI đen, My ngồi đối diện máy cầm điện thoại màn hình tắt, Báo nằm nền phải; project gốc https://flow.google.com/project/a0d8ec71-af47-44ca-9d0e-0223947d2866, asset cee8050f, acc milo.lemur@gmail.com PRO). Đã lưu toàn bộ bản cũ vào `prep/before-r03/`, lập mới `script.md`, `wardrobe.md`, `episode.yaml` (rev 3), `edit/manifest.yaml`, 5 ảnh `input/references/`, frame gốc `input/frames/sh010-frame-v2-reused-from-ep031.png`, 12 prompt `input/prompts/sh010..sh060` (1 câu ≤17 từ/shot, không từ tiếng Anh, bỏ câu cấm chữ dài) và `production/muse-handoff.md`. Giữ `approved_for_generation: false` chờ trình frame xác nhận trước khi bấm gen theo luật 26/11.

## 14/12/2026 — Richard duyệt kịch bản + chốt váy SANJOLI đen

Richard xác nhận duyệt kịch bản và chốt cả 4 tập `ep032`, `ep033`, `ep034`, `ep036` dùng váy SANJOLI đen (`ep031` v2). Trạng thái `ready_for_muse`; giữ `approved_for_generation: false` tới khi trình frame xác nhận trước lúc bấm gen clip theo luật 26/11.

## 14/12/2026 — R04: xóa kịch bản cũ + đan xen 2 cảnh nhân vật `Hùng` nói trực tiếp

Theo yêu cầu Richard: (1) xóa sạch thư mục `prep/` chứa các bản kịch bản cũ; (2) tránh để Thảo My tự nói một bối cảnh từ đầu đến cuối gây buồn tẻ — chuyển sang cấu trúc 7 shot (~37–40s sau trim): My (váy SANJOLI đen `ep031`) mở đầu 2s → cắt sang `Hùng` (`hung-front-casting-20261118-v001.png` từ `02_characters/`) nói câu châm ngòi trực tiếp (`sh020`) → cắt về My **nhếch mép cười** dẫn tiếp (`sh030`) + cảnh 2 của `Hùng` (`sh040`) → My phản đòn, twist beat Báo + SFX (`sh060`) và câu hỏi kết 2 vế (`sh070`). Đã cập nhật đủ 14 prompt, `episode.yaml` (rev 4), `wardrobe.md`, `edit/manifest.yaml` và `production/muse-handoff.md`.

## 14/12/2026 — Đổi tên thư mục `ep033-choi-tron-tim` → `ep033-hop-lop-chia-deu`

Chuẩn hóa tên thư mục tập khớp chủ đề kịch bản mới theo yêu cầu Richard; cập nhật `00_docs/production-tracker.csv` và `05_episodes/README.md`. Mọi file nguồn và SHA-256 trong tập giữ nguyên byte.

## 14/12/2026 — Richard duyệt cả 7 frame

Richard duyệt cả 7 frame (sh010 frame gốc ep031 dùng nguyên; sh020/sh040 Hùng dựng Nano Banana từ casting chuẩn; sh030/sh050/sh060/sh070 pose My edit từ frame váy đen ep031). Nit đã trình và được duyệt kèm: sh010 có dấu sparkle AI cháy sẵn từ ep031 (crop lúc dựng master theo luật, 6 frame mới sạch sparkle), sh030 nhếch mép cười khẩy hơi nhẹ, sh060 mắt mở to hơi mạnh và Báo ngẩng đầu đúng beat nhưng tai cụp tự nhiên. Đã ghi `approved_for_generation: true` + `frame_status: approved` cả 7 shot trong `episode.yaml`, `first_frame` trỏ đúng file frame đã duyệt kèm sha256. Chưa gen clip, chưa commit.

## 14/12/2026 — Gen 7 clip Veo 3.1 Lite (70cr) + QC Bee, chờ Richard duyệt mặt/giọng

Gen Frames-direct trên Flow acc milo PRO, project `CNTM · EP033 · Họp Lớp Chia Đều` (https://flow.google.com/project/d16c4efa-cd0a-4e4f-b3fb-d3c3fbfacf48), Agent TẮT, 8s 9:16 1 output/clip, motion prompt nối thành 1 dòng trước khi nhập ô Animate. Credit 440 → 370 (tiêu 70cr), không shot nào fail/bị chặn. 7 clip tải về `generated/sh010-take001.mp4` … `sh070-take001.mp4` (8.00s, 720×1280, 24fps, audio AAC 48kHz), clip ID + edit URL + frame asset ID đã ghi vào `episode.yaml` (status `pending_review`, voice `native`).

QC Bee (aHash first-frame vs frame duyệt 0–3/256 cả 7; Whisper base local + energy envelope; đuôi khuếch đại 4x kiểm outro; contact sheet 1fps + soi mép dưới/4 góc): thoại đủ đúng thứ tự cả 7 clip, không lặp câu; cửa sổ thoại sh010 ~0.6–4.7s, sh020 0–4.4s, sh030 ~0.8–5.4s, sh040 ~0.7–4.6s, sh050 ~0.1–4.4s, sh060 ~0.6–5.0s, sh070 ~0.7–5.7s — trim sát theo kết thoại ước ~34s + hộp câu hỏi kết, trong khung mục tiêu 37–40s. **Outro thì thầm "Hãy subscribe cho kênh Ghiền Mì Gõ…" có thật ở đuôi sh060 và sh070 (sh070 bắt đầu ~5.98s) — bắt buộc cắt sh060 trước ~5.3s, sh070 trước 5.9s khi dựng**; đuôi sh050 có tiếng động ~7.0–7.7s nghi outro/artifact, cắt trước 4.7s là sạch. Không chữ giả phụ đề cháy ở mép dưới/4 góc cả 7 clip, chỉ watermark Veo góc dưới phải (crop khi dựng) + sparkle AI sẵn từ frame ep031 ở ~0–1s sh010. Điện thoại đúng 1 máy màn hình tối ở 4 shot My có máy, sh070 khoanh tay không máy, không máy nào sáng giao diện/chữ. F0 trung vị: My 254/246/229/258/213Hz (sh070 thấp nhất), Hùng sh020 189Hz vs sh040 211Hz (lệch 22Hz, gần hơn nhiều so Khôi ep032 150 vs 250Hz). Beat Báo ngẩng đầu sh060 đạt cả clip; nhịp nhếch mép sh030 nhẹ, phần lớn clip cười tươi hơn cười khẩy lạnh. Chưa lồng tiếng, chưa dựng master, chưa commit — chờ Richard nghe duyệt mặt + giọng từng clip.

## 14/12/2026 — Richard duyệt sh070 giữ native

Richard nghe duyệt: chỉ sh070 giữ giọng native (chấp nhận F0 213Hz trầm hơn 4 clip My còn lại + từ đệm giữa câu). Đã ghi `status: approved`, `voice: native` cho take001 sh070 trong `episode.yaml`. Outro thì thầm đuôi sh070 vẫn cắt trước 5.9s khi dựng master. 6 clip còn lại chờ Richard chốt phương án lồng tiếng.

## 14/12/2026 — Richard chốt: chỉ lồng 2 clip Hùng, My giữ native

Richard nghe duyệt: sh010/sh030/sh050/sh060 giữ giọng native (đã ghi `status: approved`, `voice: native` trong `episode.yaml`; sh030 nhếch mép nhẹ giữ nguyên, không gen lại). Chỉ lồng clone 2 clip Hùng sh020 + sh040 cho đồng nhất một giọng. sh070 đã duyệt native trước đó.

## 14/12/2026 — ĐÍNH CHÍNH: gỡ duyệt native 4 clip My, Richard lệnh gen lại

Richard đính chính ngay sau chốt lồng Hùng: KHÔNG duyệt native 4 clip My sh010/sh030/sh050/sh060 — lệnh gen lại các clip My còn lại vì điện thoại trông thô + miệng nói không khớp thoại. Đã gỡ `status` 4 shot My về `pending_review` trong `episode.yaml` (mục ghi duyệt native phía trên bị thay thế bởi mục này). sh070 vẫn duyệt native. Phần lồng clone 2 clip Hùng sh020/sh040 giữ nguyên, làm tiếp.

## 14/12/2026 — Richard chốt lại từng shot + sh050 gen lại take002

Richard chốt lại phương án từng shot sau khi nghe 7 clip: **sh070 duyệt native** (đã ghi `approved`); **sh020/sh040 lồng clone Hùng** (cắt mẫu giọng từ clip native Hùng, đồng nhất một giọng); **sh030 lồng clone ThaoMy**; **sh050 gen lại** vì bản đầu điện thoại thô/miệng không khớp thoại; **sh010 bỏ hẳn cảnh giơ điện thoại**, dựng frame mới (kể chuyện không đạo cụ / cầm chai nước lọc) chờ Richard duyệt frame rồi mới gen; **sh060 bỏ hẳn cảnh điện thoại**, thay cảnh Báo ăn tôm ngộ nghĩnh (chắp chân cảm ơn / trái tim) chờ Richard duyệt frame rồi mới gen. Mục "My giữ native" phía trên đã bị đính chính gỡ bỏ, thực tế hiện hành là mục này.

sh050 take002 đã gen xong trên Flow cùng frame duyệt `sh050-frame-v1.png` (asset `5e440041-3f12-49d2-bce3-1562743ce42c`), clip `977d59c9-4baf-4588-b168-64156c8ac3f2` (https://flow.google.com/project/d16c4efa-cd0a-4e4f-b3fb-d3c3fbfacf48/edit/977d59c9-4baf-4588-b168-64156c8ac3f2), 10cr, credit 370 → 360. File `generated/sh050-take002.mp4` (8.00s, 720×1280, 24fps, AAC 48kHz, sha256 `c21d727d…`), đã ghi take002 vào `episode.yaml` (`pending_review`, `native`, take001 giữ nguyên).

QC take002 (Bee): aHash first-frame 0/256 khớp frame duyệt; thoại đủ 17/17 từ đúng thứ tự ~0.75–5.9s, không lặp câu (Whisper nghe "1.2"/"gõi"/"tâm hôm" là artifact ASR); F0 trung vị 227Hz (take001 229Hz); đuôi sau 5.9s im, khuếch đại 4x/8x không outro thì thầm, chỉ 1 tiếng "cạch" ngắn ~7.30s peak 0.403 — **cắt đuôi ~6.1–6.2s khi dựng là sạch**; lỗi đuôi take001 (tiếng động 7.0–7.7s + miệng chữ O ~6s) không còn, môi chụm ở t~4s là trong lúc nói; đúng 1 điện thoại màn hình tối tầm ngực, gõ chuyển khoản ~1s, không sáng giao diện/chữ, hạ máy ~7s; Báo ngẩng đầu nhìn máy từ ~5s; không chữ giả/sparkle mép dưới + 4 góc, watermark Veo góc dưới phải crop khi dựng. Lưu ý thoại take002 dài hơn take001 (~5.9s so ~4.4s kết thoại), slot trim ~6.1s. Chờ Richard duyệt mặt + giọng take002. Chưa dựng master, chưa commit.

## 14/12/2026 — Lồng clone sh020 + sh040 (Hùng) và sh030 (ThaoMy), chờ Richard nghe duyệt

Richard chốt chỉ lồng 2 clip Hùng, sau bổ sung lồng thêm sh030. Mẫu giọng Hùng cắt từ chính clip native sh040 (0.65–4.65s, nền sạch nhất), lưu `02_characters/hung/source/hung-voice-sh040-ep033.wav` (4.00s, sha `3c21b024…`) + mp3 + txt theo quy ước mẫu Báo. Clone VieNeu v3 Turbo zero-shot trên Colab T4 (session `ep033-dub`, đã tắt sau khi xong): Hùng enroll từ mẫu trên, ThaoMy enroll `ref-clip2.wav` như pipeline ep008–ep032. Chữ "bill" trong thoại sh020 clone đọc kiểu Việt "biểu/biu" tự nhiên (bản phiên âm "biu" nghe tệ hơn nên không dùng), phụ đề giữ nguyên văn "bill".

Take chọn: sh020 take i (3.52s, đặt onset 0.08s, thoại kết ~3.52s — miệng còn động tới ~4.5s, master trim sớm ~3.9s); sh040 take d (4.08s, đặt delay 0.62s khớp onset miệng 0.72s, kết ~4.70s); sh030 take c atempo 1.11x (5.20s → 4.69s, delay 0.746s khớp onset 0.80s, kết ~5.44s). Mix tắt hẳn tiếng gốc (mute toàn bộ kể cả nền nhà hàng sh020), clone dựng theo cụm câu nguyên vẹn, gain khớp RMS thoại gốc chặn peak −1dB, track WAV float32 header tag 3 đã kiểm. Xuất `generated/sh020-take001-dubbed.mp4`, `sh030-take001-dubbed.mp4`, `sh040-take001-dubbed.mp4` (8.00s, 720×1280, AAC 48kHz stereo; ep033 layout phẳng nên bản lồng nằm cạnh file gốc, khác ep032 chia thư mục từng shot). Đã ghi `voice: clone` + `dubbed_file` kèm sha256 vào `episode.yaml`, status giữ `pending_review` chờ Richard nghe duyệt.

QC bản lồng (Whisper base + đo năng lượng/tương quan): transcript đủ câu cả 3, lệch nghe đều artifact ASR (Nhi/My, ngập/gặp, biểu/bill, chí ly/chi li, lẽ/lẻ, buồn sịnh/bủn xỉn, nhất mẹ/nhếch mép, tắc riêng/tách riêng); tương quan từng kênh với tiếng gốc ≈ 0 (sh020 −0.027/−0.026, sh040 +0.005/+0.004, sh030 −0.002/−0.003 — không lọt native); đuôi sau thoại im tuyệt đối RMS 0.00000 cả 3 (nền nhà hàng + outro đều đã mute); F0 Hùng sh020 203Hz vs sh040 188Hz (lệch 15Hz, một giọng đồng nhất; native cũ 189 vs 211Hz), ThaoMy sh030 236Hz. Chưa dựng master, chưa commit.

## 14/12/2026 — Gen sh010 A+B + sh060 B ngậm tôm khoe (30cr), Richard duyệt sh010 A + hình sh060 B

Richard lệnh gen cả 2 phương án sh010 (A kể chuyện không đạo cụ + B cầm chai nước lọc, 20cr) và sh060 bản B Báo ngậm tôm khoe (10cr) trên Flow acc milo PRO, project `CNTM · EP033 · Họp Lớp Chia Đều` (https://flow.google.com/project/d16c4efa-cd0a-4e4f-b3fb-d3c3fbfacf48), Frames-direct Veo 3.1 Lite 8s 9:16 1 output/clip, motion prompt nối 1 dòng. Credit 360 → 330. Lý do đổi cảnh: sh010 bỏ cảnh giơ điện thoại (thô), sh060 bỏ cảnh điện thoại thay Báo ăn tôm ngộ nghĩnh — bản chắp chân cảm ơn + trái tim bị Richard bác vì chân Báo giống tay người, bản lăn ngửa bụng không chọn, chốt ngậm tôm khoe.

Clip về `generated/sh010-take002.mp4` (A, clip `dd3cb89b-34ce-4d9c-9370-c34c601affaa`, frame `input/frames/sh010-frame-v3a.png` asset `82bebf70-2aea-46a2-b74f-cbcad8264ae5`), `generated/sh010-take003.mp4` (B, clip `be1df6c0-8a20-45e6-98f8-54d4a67936fa`, frame `sh010-frame-v3b.png` asset `c324ee31-a332-4ba9-ac89-cc125f6245ae`), `generated/sh060-take002.mp4` (clip `9d3dcd48-c079-4c40-9150-54cc71fbb0d8`, frame `sh060-frame-v3b.png` asset `e9bee5c0-5aaf-4882-966d-171bd4aed667`), cả 3 đều 8.00s 720×1280 24fps AAC 48kHz.

**Richard duyệt sh010 phương án A 14/12, lấy native** — đã ghi take002 `status: approved`, `voice: native`, `first_frame` chính thức của sh010 đổi sang `sh010-frame-v3a.png` kèm sha256 + `flow_image_asset_id` mới; take003 (B) ghi `rejected_editorial`, không dùng khi dựng master. **Richard duyệt hình sh060 B 14/12 nhưng lệnh lồng giọng clone ThaoMy, không lấy native** — take002 ghi `status: approved`, `voice: clone` (giọng chờ lồng, chưa có file dubbed), `first_frame` sh060 đổi sang `sh060-frame-v3b.png` kèm sha256 + asset mới.

QC Bee (aHash first-frame, Whisper base + energy envelope, đuôi khuếch đại 8–12x kiểm outro, contact sheet 1fps + soi mép dưới/4 góc + crop góc phóng to): aHash sh010 A 3/256, sh010 B 3/256, sh060 B 1/256 — cả 3 khớp frame tương ứng. Thoại đủ 17/17 từ đúng thứ tự cả 3, lệch nghe đều artifact ASR (lập/lọc, chiều/triệu, hợp/họp, tơm/tôm); cửa sổ thoại sh010 A ~0.6–4.84s, sh010 B ~0.55–4.90s, sh060 ~0.1–4.92s (cụm 1 ~0.1–1.88s, ngắt ~1.88–2.24s, cụm 2 2.24–4.92s, offset ~4.95s — mốc cho bên lồng clone khớp nhịp). **Đuôi sh010 A có outro thì thầm "Để không bỏ lỡ những video hấp dẫn…" bắt đầu ~5.1s, nghe rõ khi khuếch đại 8x — bắt buộc cắt trước 5.05s khi dựng master.** Đuôi sh010 B khuếch đại 12x không outro; đuôi sh060 B sau 5.0s gần như im, 12x không outro (khác take001 có outro "Ghiền Mì Gõ"), chỉ 1 tiếng cạch ~6.1s peak 0.477, cắt trước ~5.2s là sạch. Hình: sh010 A tay cử chỉ ngón tự nhiên, không điện thoại, Báo nằm thảm phải; sh010 B chai nước trơn không nhãn/chữ, ngón tay tự nhiên; sh060 Báo ngậm tôm cả clip, chân/mõm chó thuần, đuôi vẫy, đĩa vỏ tôm bên cạnh, My đứng sau cười tự hào. Không chữ giả/sparkle ở mép dưới + 4 góc cả 3, chỉ watermark Veo góc dưới phải crop khi dựng. F0 trung vị: sh010 A 235Hz, sh010 B 254Hz, sh060 native 258Hz (sẽ thay bằng clone). Chưa lồng sh060, chưa dựng master, chưa commit.

## 14/12/2026 — Lồng clone sh060 + sh050, làm lại voice khớp miệng sh020/sh030/sh040 (bản v2)

Richard duyệt hình sh050 take002 và lệnh lồng giọng; đồng thời lệnh làm lại voice 3 clip lồng trước (sh020, sh030, sh040) vì không khớp miệng. Cả 5 shot lồng trong 1 session Colab T4 (VieNeu v3 Turbo zero-shot; ThaoMy enroll `ref-clip2.wav`, Hùng enroll `02_characters/hung/source/hung-voice-sh040-ep033.wav`), mute hẳn tiếng gốc, clone nguyên câu/theo cụm, atempo ≤1,15x, chuẩn hoá speech RMS ~-15,7dB, WAV float32 tag 3 đã kiểm. Session Colab đã tắt sau khi xong.

Mốc miệng đo từ energy envelope native: sh060 onset 0,10 offset 4,94; sh050 onset 0,83 offset 5,88 (ngắt cụm 2,35–2,80); sh020 onset 0,02 offset 4,48 (cụm 1 0–2,00, ngắt 2,00–2,60, cụm 2 2,60–4,50); sh030 onset 0,80 offset 5,46; sh040 onset 0,70 offset 4,62.

Kết quả (onset/offset đo lại trên file xuất, corr từng kênh vs gốc, đuôi im tuyệt đối RMS 0,00000 cả 5, transcript Whisper base đủ câu, lệch nghe đều artifact ASR):
- `generated/sh060-take002-dubbed.mp4` — clone ThaoMy take e, atempo 1,01, onset 0,09 offset 4,94 (lệch -0,01/0,00), corr +0,013/+0,014, F0 241Hz.
- `generated/sh050-take002-dubbed.mp4` — clone ThaoMy take b, atempo 1,02, onset 0,83 offset 5,88 (lệch 0,00/0,00), corr -0,024, F0 233Hz. Take002 ghi `status: approved`, `voice: clone`.
- `generated/sh020-take001-dubbed-v2.mp4` — clone Hùng ghép 2 cụm (clone nguyên câu chỉ dài ~3,4s, không đủ span miệng 4,46s): cụm 1 onset 0,02, cụm 2 onset 2,66 atempo 0,94; onset 0,02 offset 4,35 (lệch 0,00/-0,13; bản cũ kết ~3,52 sớm hơn miệng ~1s), corr ~0,000, F0 196Hz, "bill" đọc "biểu".
- `generated/sh030-take001-dubbed-v2.mp4` — clone ThaoMy take f, atempo 1,026 (bản cũ 1,11x), onset 0,80 offset 5,46 (lệch 0,00/0,00; bản cũ kết ~5,10), corr +0,012, F0 236Hz.
- `generated/sh040-take001-dubbed-v2.mp4` — clone Hùng take h, atempo 1,018, onset 0,70 offset 4,63 (lệch 0,00/+0,01; bản cũ offset ~4,52), corr -0,009, F0 207Hz.

`episode.yaml` đã cập nhật `dubbed_file` + sha256 cả 5 (sh020/sh030/sh040 trỏ bản v2, bản cũ giữ nguyên file trên disk và thông tin trong note). Chờ Richard nghe duyệt giọng cả 5 bản. Chưa dựng master, chưa commit.

## 15/12/2026 — Richard duyệt hết giọng lồng, dựng master v1

Richard duyệt hết 5 bản lồng (sh020/sh030/sh040 bản v2 khớp miệng + sh050 + sh060) — đã ghi `status: approved` cho take chọn cả 7 shot trong `episode.yaml` (sh010 take002 native, sh020/sh030/sh040 take001 clone v2, sh050 take002 clone, sh060 take002 clone, sh070 take001 native), parse yaml sạch.

Master v1 dựng theo pipeline ep032: trim sát kết thoại (sh010 0.30–5.00 cắt trước outro thì thầm ~5.1s; sh020 0–4.60; sh030 0.10–5.65; sh040 0.30–4.85; sh050 0.40–6.10; sh060 0–5.65 giữ pose cho laugh burst; sh070 0.30–5.85 cắt trước outro 5.98s) + freeze khung cuối sh070 3.0s hộp câu hỏi. Crop tối thiểu 696×1237@12,0 (watermark Veo đo lõi x683–702 y1255–1262 ở 720p, crop đáy 1237 sạch watermark, giữ chân Báo + đĩa tôm sh060) lanczos 1080×1920/30fps, concat filter. Audio numpy placement, gain từng shot về speech RMS 0.11, loudnorm -15.51 LUFS TP -1.01. SFX duy nhất: Laugh Track 1 burst 30.09–30.64s sau câu twist sh060 (manifest cũ ghi sfx file null — lấy theo tiền lệ ep032, không thêm laugh riêng ở cuối). Title pill vàng #FFD400 "Họp lớp chia đều" chữ đen 100px y172–341 hiện 2s đầu + bìa. Phụ đề Boxed chữ thường + số (94 từ, sh010–sh060; sh070 chỉ hộp câu hỏi trắng-đen trên freeze 3s cuối, gỡ khỏi phụ đề), thẻ chuyển khoản Remotion "1.200.000đ / họp lớp chia đều" ở sh050 từ master 20.2s tới hết shot, màn hình điện thoại trong clip vẫn tối. Remotion render 5 chunk ≤287 frame concurrency 1 muted, brightness chunk 55.7–122.0 không đen OOM. SRT 7 cue cạnh master.

Xuất `delivery/ep033-master-v1.mp4` (39.30s, 1080×1920, 30fps, H.264 yuv420p, AAC 48kHz, 21.2MB, sha256 `17b7074d…`), `delivery/ep033-cover-v1.png` (khung t=1.0 có title pill + mặt My), `delivery/ep033-master-v1.srt`. QC: transcript Whisper base đủ 7 câu đúng thứ tự (lệch nghe đều artifact ASR quen), speech RMS từng shot -17.8 đến -18.5dB đều native/clone, freeze cuối im tuyệt đối RMS 0, không outro lọt, contact sheet 1fps + grab từng shot soi title/phụ đề/thẻ chuyển khoản/hộp câu hỏi đạt, phụ đề không che mặt Báo, góc dưới phải sạch watermark/sparkle. Chưa commit, chưa hẹn đăng — chờ Richard duyệt master v1.

## 15/12/2026 — Master v2: hộp câu hỏi hiện sớm hơn

Richard duyệt gần hết master v1, chỉ chê hộp chữ trắng nền đen câu hỏi cuối hiện hơi muộn (v1 chỉ hiện trên freeze 3s sau khi thoại kết, từ master 36.30s). Sửa duy nhất điểm này: `QuestionHold` Sequence trong Remotion dời frame 1089 → 1040, hộp hiện từ master 34.67s (sh070 clip 4.22s, ngay khi My vào vế "trả hay gói đồ mang về?"), giữ liên tục qua freeze rút 3.0s → 2.0s, tổng hộp hiện 3.63s, master 38.30s (v1 39.30s). Cách làm: render lại riêng đoạn cuối Remotion frame 1030–1148 (concurrency 1, muted, crf18, brightness 91.0–96.2 không đen), ghép concat filter sau frame 0–1029 của v1, audio stream-copy từ v1 cắt 38.3s — trim/title/thẻ chuyển khoản/phụ đề Boxed/laugh burst sh060/crop watermark giữ nguyên y hệt v1. Bìa giữ nguyên `delivery/ep033-cover-v1.png` (khung t=1.0 không đổi), SRT xuất `delivery/ep033-master-v2.srt` (mốc thoại không đổi).

Xuất `delivery/ep033-master-v2.mp4` (38.30s, 1080×1920, 30fps, 1149 frame, H.264 yuv420p, AAC 48kHz, 20.4MB, sha256 `a5e2a455…`). QC: loudnorm -15.49 LUFS TP -1.01 (v1 -15.51/-1.01, không đổi), transcript Whisper base đủ 7 câu đúng thứ tự, đuôi từ 36.3s im tuyệt đối (RMS ~0, khuếch đại 8x không outro), contact sheet đoạn cuối 2fps + grab 34.17/35.17/36.00/37.30s: hộp fade-in giữa câu hỏi, không che mặt My/Báo. Script `edit/build_final_v2.py`, QC ở `edit/qc-v2/`. Chưa commit, chưa hẹn đăng — chờ Richard duyệt master v2.

## 15/12/2026 — Richard duyệt master v2, hẹn đăng 19:00 16/12 cả hai nền tảng

Richard duyệt master v2 (`delivery/ep033-master-v2.mp4`, 38.30s) và chốt hẹn 19:00 16/12/2026 cả Facebook + TikTok (15/12 đã có 2 video, từ 16/12 một ngày một video). Đã hẹn xong cả hai bên, caption ngắn 1 dòng "Họp lớp uống 1 chai nước lọc, bị bổ đều 1 triệu 2. 🐶", bìa upload `delivery/ep033-cover-v1.png` (title pill vàng + mặt My), Public, không link Shopee trong caption:

- **Facebook** Page Chuyện Nhà Thảo My qua Meta Business Suite: ID hẹn `1806572703977779`, 19:00 16/12 Asia/Ho_Chi_Minh, share story ON, nhãn AI kiểm/bật sau lên sóng (Business Suite không có nút bật lúc hẹn).
- **TikTok** @chuyennhathaomy qua Studio: ID hẹn `7719309053171666184`, 19:00 16/12 GMT+7, nhãn AI ON.

Kiểm lên sóng đã đặt 19:20 16/12 (cron `ep033-airing-check`): xác minh trạng thái public thật, caption, bìa, story, nhãn AI cả hai bên rồi mới ghi mã bài/URL thật vào `episode.yaml` + `07_analytics/publications.csv` (chưa ghi publications.csv vì chưa lên sóng). Việc tay Richard sau lên sóng: share story TikTok + ghim comment TikTok (gợi ý ghim: "Gửi ngay vào nhóm lớp trước buổi tất niên cuối năm."). Chưa commit.

## 16/12/2026 — Kiểm lên sóng 19:22–19:35: ĐÃ LÊN SÓNG đúng 19:00 cả hai nền tảng

Kiểm theo cron `ep033-airing-check`, không sửa gì hai bên:

- **TikTok** @chuyennhathaomy (kiểm 19:34–19:35, captcha slider trên profile đã gỡ được): video public thật https://www.tiktok.com/@chuyennhathaomy/video/7719309053171666184 (trùng mã hẹn), caption đúng nguyên văn 1 dòng "Họp lớp uống 1 chai nước lọc, bị bổ đều 1 triệu 2. 🐶", không link Shopee, bìa title pill vàng (lưới desktop hiện preview động nên ảnh chụp lưới có thể không thấy pill — ảnh bìa tĩnh đúng), nhãn AI có ("Creator labeled as AI-generated"), video 0:38 khớp master v2 38,3s, 3 view lúc 19:34 → 4 view 19:35, 0 like/comment/favorite/share.
- **Facebook** Page Chuyện Nhà Thảo My (kiểm 19:22–19:27): reel public thật https://www.facebook.com/reel/1516389431556036 (khác mã hẹn Business Suite `1806572703977779`), Public, caption đúng nguyên văn, bìa title pill vàng, video 0:38, 3 view lúc 19:22 và 19:26, story đã share (active, đăng 19:01, còn 23 giờ lúc 19:25), **nhãn AI đã bật sẵn** (switch Add AI label ON khóa trong Edit reel, badge AI content) — không phải bật tay, không sửa gì.

Đã ghi URL thật vào `episode.yaml` (publication status `published` cả hai) + 2 dòng `07_analytics/publications.csv`. Chưa commit (chờ Richard lệnh). Còn việc tay Richard: share story TikTok + ghim comment TikTok (gợi ý ghim: "Gửi ngay vào nhóm lớp trước buổi tất niên cuối năm.").
