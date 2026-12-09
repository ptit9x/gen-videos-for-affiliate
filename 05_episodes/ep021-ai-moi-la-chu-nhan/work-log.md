# Work log — ep020 Ai Mới Là Chủ Nhà?

## 2026-12-02 — Lập hồ sơ nháp ep020 (nối tiếp ep019)

- Richard gửi kịch bản Tập 03 mạch Golden/Báo (`Ai Mới Là Chủ Nhà?`) cho slot `ep020` (thay cho `ep020-nice-guy` đã xóa).
- Đã chuyển thể và lập hồ sơ `05_episodes/ep020-ai-moi-la-chu-nha/` theo quy chuẩn repo:
  - Đổi tên gọi chó trong thoại `sh010` và mô tả nhân vật từ `Golden` → **Báo** (`"Báo, dịch ra cho chị ngồi!"`).
  - Tách 1 người nói / 1 shot Flow: `sh010`, `sh030`, `sh050` của Báo để Veo tự sinh native voice, rồi ghép thoại off-screen My (clone `ThaoMy`) ở đầu `sh010` khi dựng (giọng cố định của Báo để Muse chốt sau nếu cần fallback).
  - Quy trình dựng chuyển sang **Remotion (`BasicCaptions`) + ffmpeg QC**.
- Còn chờ Richard chốt trước khi làm frame:
  1. Duyệt kịch bản (`script_approved`) và trang phục mặc nhà buổi tối cho Thảo My (đồ thường không affiliate hay áo thun hồng pastel `aff-0004`).
  2. Có chèn thêm tiếng TV nhỏ / nhạc nền buồn hài ở hậu kỳ hay giữ chuẩn không nhạc nền + 1 SFX cuối.

## 2026-12-02 — Chốt gen Veo native voice cho Báo

- Richard chốt (`02/12`): *"Giọng của Báo tao đang tìm, sẽ để Muse chốt cái đó, cứ gen native voice của Veo đi"*.
- Đã cập nhật `input/prompts/sh010-motion.txt`, `sh030-motion.txt`, `sh050-motion.txt` sang gen native voice tiếng Việt nam trẻ miền Bắc (bỏ `mouth closed, no speech`), cập nhật SHA-256 trong `episode.yaml`, cập nhật `script.md` và `edit/manifest.yaml`. Thoại off-screen của My ở đầu `sh010` vẫn giữ ghép hậu kỳ để đảm bảo 1 người nói / 1 shot Flow.

## 2026-12-04 — Sửa hồ sơ theo review 03/12 + quyết Richard (tái dùng frame, váy ep20, Báo lồng clone)

- Review 06:30 03/12 verdict CẦN SỬA (7 lỗi). Richard 04/12 18:41 lệnh tái dùng nguyên frame ep19/ep20 (dùng được thì không gen mới/upload lại); 18:45 chốt thêm: **Báo lồng clone**, **trang phục My lấy váy ở ep20**, **chấp nhận gen lại** frame khi cần.
- Soi 12 frame ep19/ep20 (contact sheet `~/workspace/your_files/ep21-frame-reuse-audit.jpg`): tái dùng nguyên 2 frame Báo trên sofa — sh010 ← ep019 `sh050-frame-v1.png` (sha 7d41f0bf…), sh050 ← ep020 `sh050-frame-v1.png` (sha b6e0ed10…); đã có trong Flow project ep19/ep20, lấy lại qua picker, không upload lại. KHÔNG tái dùng ep019 sh020 cho sh040 (váy đỏ Peter Pan, lệch váy ep20 đã chốt) — sh040 gen mới.
- Váy chốt: **váy len đỏ đô + cardigan** (bộ ep20/EP016, ref toàn thân `ep016-v002-copy5-mirror.png`, sha fe252126…); bỏ áo thun kem + áo hồng pastel aff-0004. Bối cảnh đổi buổi tối → **ban ngày** nối tiếp ep020 cùng ngày (frame tái dùng đều ban ngày).
- Sửa đủ 7 lỗi review: (1) ref bối cảnh aff0009 → `living-room-empty-v001.png` (sha ae3b5a34…) cả 5 shot; (2) sh030/sh050 gộp 1 câu (dấu phẩy giữ nhịp ngừng); (3) số từ sh020/sh040 9 → 8; (4) thùng carton thêm vào prompt ảnh sh040 (góc khung); (5) bổ sung câu My sh010 vào episode.yaml dạng post-dub; (6) manifest episode_id ep020 → ep021 (validator mặc định đã exit 1 vì lỗi này); (7) vụ TV: giữ điều khiển làm bằng chứng, không thêm TV vào khung (quyết giữ nguyên, ghi nhận).
- Giọng Báo: lồng clone mẫu ep019 sh050 (như ep020), mute hẳn tiếng Veo gốc. Âm thanh hậu kỳ: chuẩn series im lặng + 1 SFX cuối (Laugh Track 1, CC BY LittleRainySeasons).
- Validator sau sửa: xem kết quả chạy kèm. Còn chờ: làm 3 frame mới (sh020/sh030/sh040) → trình Richard duyệt ảnh TRƯỚC → mới gen clip.

## 2026-12-04 18:54 — Richard duyệt kịch bản

- Richard: "duyệt kịch bản" → `editorial_status` draft → **script_approved** (episode.yaml + script.md).
- Cổng generation vẫn chờ: 3 frame mới (sh020/sh030/sh040) đang làm bằng Flow (browser task bb90bcdd, Env 1) + project Flow ep021 chưa có URL xác nhận. Frame xong → trình Richard duyệt ảnh TRƯỚC → mới gen clip.

## 2026-12-04 18:57 — 3 frame mới xong (Flow, chờ Richard duyệt ảnh)

- Browser task bb90bcdd (Env 1, 18:48–18:57, acc tinphim đã đăng nhập sẵn, không cần mật khẩu/xác nhận thiết bị). Project Flow mới: `CNTM · EP021 · Ai Moi La Chu Nha` — https://flow.google.com/project/79393fe6-ed13-42a8-8f00-3b2756b3e31e
- 3 frame Nano Banana 2.1 (0 credit, 9:16, 768x1376, mỗi frame 1 edit trực tiếp từ master, không sửa nối tiếp): sh020-frame-v1.png (sha e9cc88b3…, My đứng khoanh tay, attempt 1), sh030-frame-v1.png (sha 6d51e190…, close-up Báo trên sofa + remote, attempt 2 — attempt 1 thiếu remote nên gen lại từ đầu), sh040-frame-v1.png (sha 453a99f0…, My ngồi thảm tựa sofa + thùng, attempt 1). File đã verify trên disk bằng ffprobe + sha256 (không tin toast), copy vào `input/frames/`, ghi vào episode.yaml dạng `pending_review`.
- Frame tái dùng xác minh qua picker, không upload lại: sh050 ← ep020 sh050 (project EP020) CONFIRMED; sh010 ← ep019 sh050 — picker không có project EP019 (đổi số 3/12 chưa đổi tên project), frame tương ứng nằm trong project `CNTM · EP018 · Don Hang Bi An` (tên cũ của ep019 sau đổi số) — đã preview + verify, dùng nguyên frame đó.
- Bee soi kỹ thuật: sh020 pose khoanh tay + váy len đỏ đô đúng, cardigan nhìn không rõ lớp riêng; sh030 Báo trên sofa + remote trước mặt đúng; sh040 My ngồi thảm + thùng ở góc phải đúng, không có chó. Mặt do Richard quyết (luật 26/11).
- CHỜ Richard duyệt ảnh 3 frame → mới gen clip (5 clip Veo 3.1 Lite = 50 credit).

## 2026-12-04 20:40 — Richard duyệt frame, lệnh gen clip

- Richard xem 3 frame mới + nói "gen đi" → cả 3 frame pending_review → **approved**, approved_for_generation = true cả 5 shot.
- Gen 5 clip Veo 3.1 Lite (Frames-direct, 8s, 9:16, 1 output/clip = 50 credit) — browser task mới, sh010/sh050 dùng frame tái dùng qua picker, sh020/sh030/sh040 dùng frame mới.

## 2026-12-04 20:56 — Đủ 5/5 take (chờ Richard duyệt take)

- Gen 5 clip Veo 3.1 Lite Frames-direct (browser task aef61893, Env 1, 20:41–20:56): 720x1280, 24fps, 7.93s, AAC; credit 240 → 180 (60 spent, 6 gens gồm 1 retry sh040). Project EP021. File đã verify trên disk bằng ffprobe + sha256, lưu `generated/sh0X0-take001.mp4`, ghi clip ID + SHA vào episode.yaml (status needs_review).
- Chữa tên project: EP020 trong Flow tên thật là `CNTM · EP020 · Em Có Tên Rồi!` (brief ghi nhầm 'Ve Nha An Com') — frame tái dùng vẫn đúng (chỉ 1 project EP020, tên frame + hình khớp).
- QC âm thanh bằng Whisper tiny local (Bee): sh020 câu nói LẶP 2 lần [0.56–2.62] + [4.08–5.52] — cắt master 0–4s chỉ giữ lần đầu; sh040 Veo nói TIẾNG THÁI (detect th, prob 0.93, transcript Thái [1.98–4.48]) ở CẢ 2 attempt — native không dùng được làm tiếng Việt. Báo sh010/sh030/sh050 vẫn lồng clone + mute gốc nên không ảnh hưởng.
- CHỜ Richard nghe + duyệt take: đặc biệt sh040 (lồng clone ThaoMy đè lên hay gen lại lần 3), sh020 (cắt 0–4s).

## 2026-12-04 21:32–21:34 — Mặt My + chốt lồng hết

- 21:32 Richard (xem 5 take): lồng hết 3 clip Báo; còn ThaoMy "mặt ko giống" — chưa rõ shot nào/chỗ nào; Bee đưa ảnh đối chiếu mặt chuẩn v002 vs grab sh020 (1.5s) + sh040 (3.0s) để hỏi lại (`~/workspace/your_files/ep21-my-face-check.jpg`).
- 21:34 Richard: "thôi chấp nhận vậy, lồng tiếng hết nhé" → mặt CHẤP NHẬN như hiện tại, không gen lại; lồng HẾT 6 câu clone (3 Báo + 3 My gồm off-screen sh010 "Báo, dịch ra cho chị ngồi!"), tắt hẳn tiếng Veo gốc cả 5 shot. Đã mở rộng việc cho worker lồng tiếng (từ 3 câu Báo → 6 câu); manifest + script.md cập nhật theo. Lưu ý: sh020 native lặp 2 lần (lồng 1 lần), sh040 native tiếng Thái (khớp miệng lỏng, cấm atempo >1.15x).

## 2026-12-04 21:34–21:43 — Lồng HẾT 6 câu clone (3 Báo + 3 My), không dựng master

- Richard 21:32 mặt My "ko giống" (chưa rõ shot nào); 21:34 "thôi chấp nhận vậy, lồng tiếng hết nhé" → mặt CHẤP NHẬN, không gen lại; lồng hết 6 câu clone, tắt hẳn tiếng Veo gốc cả 5 shot. Mở rộng từ việc 3 câu Báo đã giao trước đó.
- Clone: VieNeu v3 Turbo, Colab T4 session `ep021-dub-bao` (không có session khác chạy; đã stop + trả slot). Preset BaoClone (mẫu ep019 sh050) + ThaoMyVeo (ref-clip2.wav). 26 take, script `~/workspace/colab-t4-test/ep021_dub_bao.py`, takes ở `~/workspace/colab-t4-test/ep021-dub-bao/`.
- Đo cửa sổ miệng gốc (envelope 48kHz + Whisper base + soi frame): sh010 Báo DỊ THƯỜNG — tiếng gốc 0,5–1,6s nhưng miệng đóng; miệng mở to 2,9–5,1s không có lời → clone Báo đặt theo miệng nhìn thấy (onset 2,90s), câu My đặt trước 0,10s. sh020 dub đọc 1 lần ở onset lần đầu 0,56s (gốc lặp 2 lần). sh040 miệng gốc nói tiếng Thái 1,98–4,48s → clone My đặt 1,98s, khớp miệng lỏng, không kéo giãn.
- Đánh đổi (tốc độ tự nhiên, 0 atempo): My sh020 tràn +0,26s; Báo sh030 p2 dứt sớm 0,71s; Báo sh010 trả lời muộn so với onset tiếng gốc (+2,4s — cố ý theo miệng). Chi tiết + số đo trong `edit/dub-qc-ep021-bao.md`.
- Verify: WAV tag 3, read-back diff 0,00000; vùng im 0,00000; corr(final, mix) từng kênh 1,0000 (sh050 0,9999); rò tiếng gốc corr 0,002–0,031 (≈0); video copy nguyên 720×1280.
- File giao: `generated/sh0{10,20,30,40,50}-take001-dubbed.mp4` (sha trong báo cáo QC). Chưa dựng master, chưa đăng. CHỜ Richard nghe duyệt 5 clip dubbed — đặc biệt: My sh010-pre "dịch ra cho chị ngồi" (Whisper nghe nhầm cả 3 take), Báo sh030 "mùi" và sh050 "đổi" (ASR nghe thành "10"/"bởi" — cần tai kiểm).

## 2026-12-05 06:50–08:29 — sh040 đổi frame sang C + duyệt các shot còn lại + lệnh cắt sát

- 06:50 Richard: sh040 dùng frame "My ngồi đối diện ở tập trc" — Bee trình 3 ứng viên (A ep019 sh020 My ngồi cạnh thùng, B ep020 sh010 My ngồi sofa, C ep020 sh030 My ngồi sofa nhìn Báo); 08:29 Richard chọn C.
- Hồ sơ sh040 cập nhật: first_frame → input/frames/sh040-frame-reuse-ep020-sh030.png (copy byte-identical từ ep020 sh030-frame-ep016-copy3.png, sha a13194b9…), motion prompt viết lại (My ngồi sofa nhìn Báo ngoài khung, nói câu sh040), take001 đánh dấu SUPERSEDED (tiếng Thái, frame cũ bỏ). Gen take002 từ frame C qua picker project EP020, KHÔNG upload lại. Lưu ý: frame C không có thùng trong khung — Richard đã biết khi chọn (đã báo trước B/C không có thùng).
- 08:29 Richard DUYỆT các clip dubbed còn lại (sh010/sh020/sh030/sh050 — cả tiếng lồng, chấp nhận các đánh đổi QC: sh010 Báo trả lời muộn theo miệng mở, F0 My dao động, sh030 'mùi'/sh050 'đổi' nghi nhầm ASR) + lệnh dựng master: CẮT SÁT đầu/cuối theo tiếng nói, bỏ khoảng thừa sau khi thoại dứt (đặc biệt câu My), không giữ nguyên slot 4–6s nếu thừa. Ghi vào manifest làm luật dựng master.
- Thứ tự tiếp theo: gen xong take002 → lồng lại My sh040 theo khẩu hình take mới (dùng lại take clone thaomy-sh040-t0.8, chỉ đặt lại vị trí) → trình take002 dubbed cho Richard duyệt → dựng master (cắt sát + phụ đề + SFX) → trình master.

## 2026-12-05 08:30–08:35 — sh040 take002 SAI FRAME → rejected, gen lại take003

- Browser task 14303904 gen xong take002 (clip 250035a4-02d3-4ff0-a290-54e70229e4fa, 720×1280, 7.93s, 24fps, sha b92fd37f…, file generated/sh040-take002.mp4). Credit 230 → 220 (sáng 5/12 balance 230 = 180 hôm qua + refresh 50/ngày).
- VẤN ĐỀ: frame sai. Browser chọn nhầm 1 frame sofa khác trong picker EP020 (có nhiều frame gần giống): take002 là My váy ĐỎ cổ trắng Peter Pan, góc rộng, tường có tranh — không phải frame C (váy len đỏ đô + cardigan, cận vừa, rèm voan). Bee xác minh: first-frame aHash distance 80/256 so với frame C + ảnh đối chiếu (your_files/ep21-sh040-take002-framecheck.jpg). Audio lại tiếng Thái (lặp 2 lần) — không quan trọng vì take đã loại vì hình.
- take002 ghi rejected_editorial trong episode.yaml, KHÔNG dùng. Gen lại take003: kèm ảnh frame C làm đối chiếu trực quan (chỉ để so sánh, KHÔNG upload), dặn chỉ chọn đúng frame váy len đỏ đô + cardigan, cận vừa, KHÔNG cổ trắng, KHÔNG tranh tường; nếu picker có nhiều ứng viên mà không chắc chắn thì DỪNG và báo lại thay vì đốt 10cr.
- Chưa lồng lại sh040 (chờ take đúng frame). Các clip dubbed đã duyệt (sh010/sh020/sh030/sh050) không ảnh hưởng.

## 2026-12-05 08:37–08:41 — sh040 take003 ĐÚNG FRAME

- Browser task 14303904 gen take003 (clip 4ca8e2fd-61b7-4058-ad7d-a7a10df974cb, 720×1280, 7.93s, 24fps, sha 12dfd556…, file generated/sh040-take003.mp4). Credit 220 → 210. Frame chọn: 'Woman looking bewildered on sofa' (picker EP020, đã soi preview phóng to 2x; loại 2 biến thể cười + toàn bộ váy đỏ cổ trắng). Reference PNG không bị upload.
- Bee xác minh first-frame: ĐÚNG frame C — váy len đỏ đô + cardigan, sofa be, rèm voan, không cổ trắng, không tranh tường; aHash distance 52/256 (lệch do góc rộng hơn frame C, không phải sai đồ: thấy cả người ngồi + bàn gỗ/gương tay tiền cảnh, tay trái giơ lòng bàn tay lên hướng về Báo ngoài khung — khớp diễn xuất 'helpless, resigned'). Watermark AI Veo góc phải dưới thấy rõ — crop lúc dựng master theo manifest.
- Audio lại tiếng Thái/garbled — tắt hẳn + lồng lại clone My sh040 theo khẩu hình take003 (dùng lại take clone thaomy-sh040-t0.8, chỉ đặt lại vị trí; KHÔNG gen clone mới trừ khi không khớp). Chờ Richard duyệt take003 (visual) + bản dubbed → dựng master (cắt sát đầu/cuối theo lệnh 05/12).

## 2026-12-05 08:42–08:50 — Lồng lại sh040 trên take003 (take clone t0.8 cũ)

- Đo cửa sổ miệng mới take003: energy 48kHz + Whisper base + soi frame.
  Tiếng lớn 0,5–2,2s; Whisper base detect vi 0,924 (KHÔNG phải tiếng Thái
  như take001/002), transcript [0,42–2,18s] "Mịa thê không chứ không mở cái
  thùng" — nửa đầu ngọng, đuôi rõ; vẫn tắt hẳn + lồng clone. Miệng mở
  0,45s, khép 2,25s → cửa sổ ≈ 0,42–2,2s (1,76s), ngắn hẳn so với take001
  (2,50s).
- Dùng lại take clone thaomy-sh040-t0.8 (speech 2,44s, F0 251 Hz), KHÔNG gen
  mới: t0.6 chỉ ngắn hơn 0,09s (2,35s), t1.0 dài hơn (2,73s); không take
  nào vừa cửa sổ 1,76s ở tốc độ tự nhiên — gen mới cũng ra ~2,3–2,7s.
  Onset 0,42s (miệng hé mở), placed 0,41–2,89s, 0 atempo, WAV tag 3.
- Giao generated/sh040-take003-dubbed.mp4 (sha d56fd996…, video copy,
  720×1280, 7,92s). QC: tag 3, read-back diff 0,00000, vùng im mix 0,00000,
  corr(final,mix) 1,0000/1,0000, rò native 0,0009, L–R diff 0,0004,
  F0 254 Hz, Whisper base nghe đủ câu (vi 1,00).
- Đánh đổi chính (so với take001 dứt sớm 0,06s): tràn +0,61s — đuôi "cái
  thùng" (~2,3–2,86s) chạy trên miệng đang khép; khớp miệng lỏng theo
  bản chất (miệng gốc nói nhanh + ngọng). Ghi chú master: lấy ~0–3,2s của
  clip này, bỏ đuôi chết (luật cắt sát 05/12).
- QC chi tiết: edit/dub-qc-ep021-bao.md (mục sh040-take003) + log
  edit/dub-qc-ep021/build-log-sh040-take003.json. Chờ Richard duyệt
  take003 dubbed → dựng master.

## 2026-12-05 — Master v1 dung xong (cat sat 19.00s)

- Richard duyet het 5 clip dubbed (sh040-take003 "tam dc" 08:53) -> dung master v1
  (script edit/build_ep021_master_v1.py, log edit/build1080p/build-run-v1.log).
- Cat sat theo luat 05/12: sh010 0.00-4.50, sh020 0.40-3.20, sh030 1.05-4.40,
  sh040 0.25-3.20, sh050 0.55-3.40 => video 16.45s + Laugh Track 1 (nghe 16.48-18.31s)
  + cat den = 19.00s. Hard cut. take001/take002 sh040 khong dung.
- Crop Veo crop=608:1080:40:0 (x 40..648, y 0..1080), clear sparkle + AI pill +
  Veo text >=12px; mat/tay giu nguyen.
- Phu de Remotion BasicCaptions boxed (#F59E0B) + delivery/ep021-subtitles-v1.srt
  (6 cue); word timings Whisper base map theo thu tu tu (49 tu, 0 even-split).
- File: delivery/ep021-master-1080p-v1.mp4 (sha 3a5d5924be396281b962a436cb099c247b374db421b45e064850fb60c8bf186b, 19.00s, 1080x1920,
  30fps, loudness -14.84 LUFS, TP -1.00). QC E1-E8 PASS (validator 2 stage exit 0).
  Su co: STEP B chet 2 lan vi nguong silence (da sua sang 50ms RMS bucket);
  STEP F chet vi YAML single-quote trong entry (da sua sang block scalar).
  CHO Richard duyet master -> moi hen dang.

## 2026-12-05 09:23 — Master v1 DUYỆT, đăng tối mai

- Richard DUYỆT master v1 (19.00s, sha 3a5d5924…), đăng TỐI MAI CN 6/12 19:00 (tối nay 5/12 19:00 đã có ep020 lên sóng — không đụng slot).
- Caption đề xuất (CHƯA chốt): "Mua chó về, nó chiếm luôn sofa 😂 / Nhà của chị, nhưng sofa có mùi của em rồi." Bìa đề xuất: sh030 (Báo close-up trên sofa). Chờ Richard chốt caption + bìa → hẹn TikTok + Facebook 19:00 6/12 (nhãn AI bật, share story bật, KHÔNG link Shopee trong caption theo luật 30/11).
- Sau khi lên sóng ~19:30 6/12: Richard tự ghim ep021 bằng app TikTok (slot ghim thứ 3, còn trống 1 sau ep019 + ep020); nhắc lại lúc đó.

## 2026-12-05 09:27 — Caption chốt, đang hẹn đăng 19:00 CN 6/12

- Richard chốt caption: "Mua chó về, nó chiếm luôn sofa 😂 / Nhà của chị, nhưng sofa có mùi của em rồi." Bìa: sh030 (Báo close-up trên sofa, ~8.5s trong master).
- Đang hẹn đăng cả 2 bên lúc 19:00 CN 6/12 (TikTok Studio + Meta Business Suite, 2 browser task riêng): nhãn AI bật, share story bật (TikTok Studio không có nút share story cho bài hẹn — share tay sau khi lên sóng), KHÔNG link Shopee trong caption.
- Sau khi lên sóng ~19:30 6/12: Richard tự ghim ep021 bằng app TikTok (slot thứ 3); nhắc lại lúc đó.

## 2026-12-05 09:33 — TikTok ĐÃ HẸN 19:00 CN 6/12

- TikTok Studio: video ID 7715642149651434770, hẹn 19:00 CN 6/12 (GMT+7, đã kiểm tra trong scheduled list + trang video), caption đúng 2 dòng đã chốt, nhãn AI bật ("Creator labeled as AI-generated"), bìa frame 00:08 (Báo close-up trên sofa — scrubber chỉ cho chọn từng giây nguyên nên lấy 00:08 thay vì 8.5s), privacy Everyone, không share đi đâu khác. Không cần xác minh email lần này (acc đã đăng nhập sẵn).
- Lưu ý: studio.tiktok.com không resolve (DNS) nên dùng www.tiktok.com/tiktokstudio (cùng Studio). Có 1 bản nháp ep020 chưa lưu từ phiên trước trên trang upload — browser đã hủy bản nháp đó để làm sạch (chưa từng lưu/đăng, không ảnh hưởng bài ep020 đã hẹn ID 7715408493536349447).
- Facebook (Business Suite) đang hẹn ở task riêng — báo sau.

## 2026-12-05 09:39 — Facebook ĐÃ HẸN 19:00 CN 6/12 — cả 2 bên xong

- Facebook Business Suite: post ID 1153966377510637, hẹn CN 6/12 19:00 (Planner tuần Sun 6–Sat 12 hiện đúng 7:00 PM, edit dialog hiện 07:00 PM Asia/Jakarta UTC+7 — không gặp lỗi lệch giờ EST lần này), caption đúng 2 dòng đã chốt, bìa frame picker 00:00:08 (Báo close-up, Planner card hiện đúng bìa), video 0:19 1080×1920, không link/hashtag thêm.
- 2 điểm chưa xác minh được, báo rõ:
  1. Share to Facebook Story: đã bật ON 3 lần (composer + 2 lần trong edit dialog, mỗi lần bấm Schedule lưu khi toggle đang ON) nhưng mở lại dialog vẫn hiện OFF, Planner không hiện mục "Your story" kèm theo — KHÔNG xác nhận được story sẽ share. Kiểm tra lại sau khi lên sóng (như các tập trước); KHÔNG tick "Always share stories".
  2. Nhãn AI: không có nút bật ở bất cứ bước nào (Create/Edit/Share Advanced) — Meta có thể tự gắn sau khi đăng; kiểm tra lại sau lên sóng.
- TikTok đã hẹn trước đó (09:33, ID 7715642149651434770). Sau lên sóng ~19:30 6/12: kiểm tra live cả 2 bên + story, nhắc Richard tự ghim ep021 bằng app TikTok + share story TikTok tay.

## 2026-12-05 09:50 — ĐỔI BÌA sang My ngồi sofa (sh040)

- Lý do: bìa Báo close-up phạm luật khóa 19/11 (thumbnail mọi bài LUÔN là mặt Thảo My). Richard chọn đổi sang bìa My ngồi sofa (sh040, frame ~11.8s trong master — My ngồi sofa đang nói, nhìn sang trái về phía Báo).
- TikTok: không sửa được bài đã hẹn → XÓA video 7715642149651434770 + hẹn lại từ đầu (cùng file master, cùng giờ 19:00 CN 6/12, cùng caption, nhãn AI bật, bìa frame ~11.8s → mã video MỚI). Xong sẽ cập nhật mã mới vào cron ep021-verify-1935-0612.
- Facebook: sửa thumbnail qua mục sửa bài đã hẹn (post 1153966377510637, giữ nguyên mã + giờ + caption), bìa ~11.8s. Chỉ đổi thumbnail, không động caption/giờ/cài đặt khác.
- Vụ dời aff-0009 sang T2 7/12 20:00: Richard chưa trả lời — chưa động vào (cả bản hẹn sẵn lẫn bản nháp Business Suite).

## 2026-12-05 09:58 — Facebook đổi bìa THẤT BẠI (không sửa được tại chỗ)

- Mục sửa bài đã hẹn trong Business Suite KHÔNG có chỗ chọn frame/thumbnail: Media section chỉ có "Edit video" (chỉ Crop + Trim, không có frame picker), "Remove video", "Add photo/video"; hover thumbnail không hiện control nào. Đã thử cả từ Planner lẫn Content > Scheduled > Manage post > Edit post.
- Reels composer có slider "Choose frame" nhưng không mở được bài đã hẹn (mở bằng business_content_id 2 kiểu đều ra composer trống, tạo trùng thì không làm).
- Bài Facebook giữ NGUYÊN, không đổi gì: post 1153966377510637, 19:00 CN 6/12, bìa Báo ~8.5s, caption không đổi, story toggle OFF.
- Cách duy nhất để có bìa My trên Facebook: XÓA bài đã hẹn + hẹn lại từ đầu (mã bài mới, cùng file master, cùng giờ/caption, bìa ~11.8s). ĐANG CHỜ Richard quyết: xóa+hẹn lại hay giữ bìa Báo trên Facebook.
- TikTok đổi bìa (xóa + hẹn lại) vẫn đang chạy, chưa có kết quả.

## 2026-12-05 10:00 — TikTok đổi bìa XONG (mã video mới)

- Xóa bài đã hẹn 7715642149651434770 (toast "Post deleted", đã xác nhận biến mất khỏi danh sách), hẹn lại cùng file master: mã MỚI 7715648974639746311, 19:00 CN 6/12, caption đúng 2 dòng, nhãn AI bật, Everyone.
- Bìa: đặt scrubber 00:12 (gần 11.8s nhất) — preview của cover editor trong phiên này không đáng tin (hiện cùng 1 frame Báo ở mọi vị trí, filmstrip trắng); đã đối chiếu bằng canvas video editor của Studio ở 00:12:07 = My váy đỏ đô ngồi sofa đang nói; poster trang video xác nhận bìa đã lưu là My (chữ trên màn hình "CÁI THÙNG."), KHÔNG phải Báo.
- Lưu ý: thumbnail trong danh sách scheduled của Studio vẫn hiện ảnh Báo (cache cũ của poster mặc định) — poster trang video mới là bìa người xem thấy; có thể tự refresh sau.
- Cron ep021-verify-1935-0612 đã cập nhật sang mã TikTok mới 7715648974639746311.
- Facebook đổi bìa: vẫn chờ Richard quyết (xóa+hẹn lại vs giữ bìa Báo).

## 2026-12-05 10:01 — Richard CHỐT giữ bìa Báo trên Facebook

- "kệ đi ko xoá cũng đc" + "đăng bất chấp đi" → không xóa + hẹn lại Facebook. Bài Facebook giữ nguyên: post 1153966377510637, 19:00 CN 6/12, bìa Báo, caption không đổi. Lên sóng theo lịch đã hẹn.
- TikTok đã đổi bìa My (mã mới 7715648974639746311). Cron kiểm tra 19:35 6/12 đã cập nhật: TikTok bìa My, Facebook bìa Báo.

## 2026-12-06 19:35–19:42 — Kiểm chứng lên sóng (cron ep021-verify-1935-0612)

- TikTok 7715648974639746311: LIVE, xem được, 0 view, nhãn AI 'Creator labeled as AI-generated', caption đúng chữ (hiển thị gộp 1 dòng, không ngắt dòng). **BÌA VẪN LÀ BÁO, không phải My** — bìa đổi 5/12 không lưu được (lúc hẹn lại poster trang video hiện My, nhưng live lại hiện Báo; cả thumbnail danh sách Studio hôm 5/12 cũng hiện Báo — dấu hiệu bìa chưa bao giờ đổi thật).
- Facebook: bài live lúc 19:00, caption đúng 2 dòng, 2–6 view, không badge AI nhưng có dialog 'Likely made with AI'. **Story Facebook ĐÃ SHARE kèm (0 view, thumbnail Báo)** — lần này nút story chạy, khác các lần trước hiện OFF. Bìa Báo đúng chốt.
- LƯU Ý ID: mã Facebook đã hẹn 1153966377510637 KHÔNG resolve (3 URL lỗi); reel live thực tế là 1811764536544796 — chưa xác minh 2 ID có phải cùng bài (có thể mã lúc hẹn khác mã lúc đăng).
- Nhắc Richard: ghim ep021 bằng app TikTok (slot thứ 3) + share story TikTok bằng tay. Đang chờ Richard quyết có xóa + đăng lại TikTok để sửa bìa không (0 view nên chi phí thấp).

## 2026-12-06 21:26 — Richard CHỐT để nguyên bìa Báo trên TikTok

- Không xóa + đăng lại để sửa bìa. ep021 chốt xong: TikTok bìa Báo (mã 7715648974639746311), Facebook bìa Báo (post 1153966377510637 / reel live 1811764536544796), cả 2 đã live 19:00 6/12.
- Bài học: đổi bìa TikTok qua web cover picker không đáng tin — preview hiện cùng 1 frame ở mọi vị trí, poster trang video hiện My nhưng live lại hiện Báo. Lần sau đổi bìa thì kiểm chứng bằng cách mở trang video công khai (không phải Studio) trước khi kết luận đã đổi được.
