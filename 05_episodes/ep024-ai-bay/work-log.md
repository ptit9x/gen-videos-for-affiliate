# Work log — ep024 Ai Bày?

## 05/12/2026

- Richard chấp nhận bản dài 30–35s và yêu cầu thêm vào ep024, đánh số lại tập khác.
- Lưu nguyên thoại đã duyệt vào script.md; 8 shot thoại, hai nhịp phản ứng cuối có thể tận dụng đuôi take. Chưa tự duyệt trang phục/frame hoặc gen media.
- Dịch các tập đang có từ ep024 lên 1, kiểm tra byte nguồn trước/sau di chuyển, cập nhật tham chiếu hiện hành. Bảng ánh xạ/hash ở 00_docs/renumber-ep024-2026-12-05.json.
- Không sửa lịch sử nguồn/nhật ký, không đổi tên project Flow trên UI. Chưa commit/push hoặc đăng bài.

- Kiểm tra hoàn tất: cả 5 hồ sơ đổi số qua validator mặc định; tracker không trùng ID, 3 nguồn nhân vật tồn tại, đủ 8 shot thoại và 2 nhịp phản ứng; git diff --check đạt. Chưa xác nhận sẵn sàng generation hoặc media QC.

## 06/12/2026

- 17:45 Review script r01 verdict CẦN SỬA (6/8 shot phạm luật 1 shot = 1 câu; giọng Báo ghi ưu tiên native là sai luật; wardrobe chưa chốt). 17:57 Richard DUYỆT các câu sửa + chốt wardrobe "váy đỏ ở ep21,22".
- Script lên r02 (06/12): gộp 6 câu thành 1 câu/shot — sh010, sh030, sh040, sh060, sh070, sh080; sh020/sh050 giữ nguyên. Số từ đếm tay: sh010 13 (thực tế 13, không phải 12 như ghi lúc đề xuất), sh020 8, sh030 5, sh040 12, sh050 7, sh060 10, sh070 10, sh080 9 — tổng 74 từ, không shot nào quá 18 từ, không còn câu ≤3 từ. Giọng Báo sửa thành lồng clone BaoClone + tắt hẳn tiếng Veo (luật hiện hành từ 04/12); My giữ native nếu nữ miền Bắc, còn lại lồng clone ThaoMy.
- Wardrobe CHỐT: váy len đỏ đô + cardigan aff-0009 (bộ ep021). Ghi rõ trong wardrobe.md: ep22 KHÔNG có váy đỏ (chốt pijama cherry trắng, váy lụa cherry trắng bị loại); váy đỏ U&M aff-0010 của ep20 là một bộ khác — nếu Richard muốn bộ đó thì đổi trước khi dựng frame. Không gắn link aff-0009 vào tập này.
- Hồ sơ generation ĐÃ LẬP (episode.yaml schema v2 rev 1, 16 prompt ảnh/motion sh010–sh080, manifest.yaml): 6 ref byte-copy nguyên file + SHA đã ghi (face v002, body v003, ghost webp, living-room-empty, ep016 mirror, aff0009 post). sh090/sh100 là nhịp dựng lấy từ đuôi take sh070/sh080, KHÔNG gen riêng, không có prompt — ghi trong manifest reaction_beats. flow_project null; approved_for_generation=false (chưa có frame duyệt).
- Validator (xem kết quả chi tiết trong lần chạy này): mặc định pass; generation gate fail đúng như dự kiến vì thiếu frame duyệt + project Flow — chưa có lỗi nào khác.
- CHƯA LÀM: frame — từng frame phải được Richard xem và duyệt TRƯỚC khi gen video (luật 26/11). Chưa tạo project Flow, chưa gen clip, chưa commit/push.

## 06/12/2026 (23:05) — 8 frame v1 XONG, chờ Richard duyệt

- Project Flow 'CNTM · EP024 · Ai Bày?' https://flow.google.com/project/78d11379-edda-42ea-8135-8df064d941ea — Nano Banana 2.1, 0 credit, 9:16, 768×1376, mỗi frame 1 attempt (chọn bản tốt hơn trong 2 output). Chỉ dùng đúng 2 ref/frame (My: mặt v002 + phòng khách; Báo: ghost ref + phòng khách).
- File đã lưu `input/frames/sh010–sh080-frame-v1.png`, SHA + asset ID đã ghi vào episode.yaml (frame_status pending_review, approved_for_generation vẫn false; flow_project đã ghi URL). Validator mặc định pass; generation gate vẫn chặn đúng như dự kiến (chờ duyệt frame).
- Continuity Bee soi được (mặt do Richard quyết): váy đỏ + cardigan khớp cả 4 shot My; phòng khách + Golden khớp. LỆCH: chổi là chổi cán dài đầu xám (push broom) ở sh010/sh020/sh060 nhưng thành chổi rơm cán tre ở sh040/sh070 — tức chổi My cầm ở sh070 không phải cây chổi dựng ở tường sh060. Thùng rác đổ cũng đổi màu/kiểu giữa các frame (trắng/xám/be/nâu). Dấu sparkle trắng nhỏ ở góc dưới phải vẫn có như ep023.
- CHỜ Richard duyệt từng frame → frame nào duyệt mới set approved_for_generation=true → chạy lại gate → gen 8 clip Lite (80cr).

## 07/12/2026 (07:14) — Richard DUYỆT cả 8 frame v1

- episode.yaml: 8 shot approved_for_generation=true, frame_status approved. Validator mặc định pass; generation gate PASS ("Offline generation checks passed"). Chổi rơm ở sh040/sh070 vs chổi cán dài ở sh010/sh020/sh060 — Richard duyệt nguyên như vậy, gen theo frame đã duyệt, không sửa.
- Đang gen 8 clip Veo 3.1 Lite (10cr/clip, 80cr) trong project Flow ep024, Frames trực tiếp, motion prompt nguyên văn.

## 07/12/2026 (07:15–07:37) — Gen 8 clip take001 XONG, QC xong

- Flow project ep024, Frames trực tiếp, Veo 3.1 Lite, 8s, 720×1280, 1 lần/shot, đúng frame duyệt + motion nguyên văn. Credit 140 → 50 (tổng trừ 90cr, không phải 80cr): 10cr dư khả năng cao là take004 ep023 gen song song lúc ~07:20 trên cùng acc (file lạ tải về 07:20:24 trong thư mục download chung, first frame không khớp frame ep024 nào; MEMORY ep023 ghi take004 về 07:20). Không phải lỗi trừ tiền của ep024.
- File đã lưu generated/sh0X0-take001.mp4 + ghi takes (needs_review) vào episode.yaml, validator pass.
- QC: 7/8 clip aHash first frame 1–7/256 so với frame duyệt (đạt); 7 clip có AAC mean −18,3 đến −24,1 dB, max ~0 đến −3,3 dB.
- **sh030 LỆCH FRAME: aHash 72/256, ổn định 75–77/256 cả clip — camera ở phía đối diện phòng so với frame duyệt (frame duyệt: cửa trượt trái + cửa gỗ phải; clip: sofa + rèm trái, cửa trượt phải), cùng dáng khoanh tay + váy đỏ + thùng rác. CHỜ Richard: chấp nhận hay gen lại (10cr).**
- **sh050 KHÔNG CÓ AUDIO TRACK (8,00s, chỉ có video; Flow nhãn 'Chưa tạo âm thanh nào') — nhưng miệng vẫn mở: t=3s môi mím, t=5s miệng mở + tay chỉ xuống giấy → lồng clone ThaoMy được luôn, không cần gen lại nếu Richard chấp nhận. CHỜ Richard: lồng thẳng clip câm hay gen lại có tiếng (10cr).**
- Watermark 'Veo' góc phải dưới có trên các frame (crop chuẩn lúc dựng master, như mọi tập).
- Chưa kiểm tra lời thoại bằng ASR — Richard nghe giúp từng clip khi duyệt.

## 07/12/2026 (09:12–09:13) — Richard duyệt clip: REJECT sh010 + sh030 (mặt), 6 clip còn lại DUYỆT → lồng

- sh010 take001 REJECT: 'mặt ko giống ThaoMy'. sh030 take001 REJECT: 'không giống ThaoMy' (cộng lệch góc phòng + lặp câu đã ghi). Cả 2 đã ghi rejected_editorial trong episode.yaml.
- 6 take DUYỆT (accepted_editorial): sh020, sh040, sh050, sh060, sh070, sh080 → đang lồng clone (Báo BaoClone, My ThaoMy, tắt hẳn tiếng Veo; sh050 câm nên chỉ có đường lồng).
- Mặt chuẩn của tập theo ý Richard lúc này: mặt My ở sh050 + sh070 (đã duyệt). sh010/sh030 làm lại phải khớp 2 shot này — CHỜ Richard chốt cách sửa: (a) gen lại thẳng từ frame cũ (10cr/clip, mặt Veo mỗi lần hơi khác), hay (b) làm lại frame v2 lấy mặt từ sh050/sh070 (Nano Banana 0cr) → duyệt lại frame → gen lại (10cr/clip).

## 07/12/2026 (09:19) — Richard CHỐT làm lại frame v2 rồi gen (sh010 + sh030)

- Cách sửa: làm lại frame v2 lấy mặt từ sh050/sh070 (mặt chuẩn đã duyệt), Nano Banana 0cr, giữ nguyên mọi thứ khác trong frame v1 (dáng, váy, phòng, thùng rác, góc máy — góc sh030 v1 là đúng, lệch góc nằm ở clip gen chứ không phải frame). Prompt v2 đã viết: input/prompts/sh010-image-v2.txt, sh030-image-v2.txt.
- Đang dựng 2 frame v2 trong project Flow ep024 (tối đa 2 attempt/frame). Xong sẽ trình ảnh frame v2 cho Richard duyệt TRƯỚC rồi mới gen lại clip (10cr/clip).
- Song song: đang lồng 6 shot đã duyệt (subagent dub).

## 07/12/2026 (09:16–09:35) — LỒNG XONG 6 shot đã duyệt (sh020/sh040/sh050/sh060/sh070/sh080)

- Richard 09:13 DUYỆT 6 take + lệnh lồng tiếng; sh010/sh030 REJECT (mặt) — KHÔNG động vào 2 shot đó.
- Colab T4 session ep024-dub, VieNeu v3 Turbo, script ~/workspace/colab-t4-test/ep024_dub.py (refs BaoClone sha 5bc6df8d + ThaoMyVeo sha 3c3b8566, như ep023). 18 take (6 câu × t0.6/t0.8/t1.0) → ~/workspace/colab-t4-test/ep024-dub/. Session đã stop + trả slot.
- Take chọn: bao-sh020-t1.0 (F0 188Hz), bao-sh040-t0.8 (F0 200Hz), thaomy-sh050-t0.8 (F0 253Hz), bao-sh060-t0.6 (F0 187Hz), thaomy-sh070-t0.6 (F0 227Hz), bao-sh080-t1.0 (F0 202Hz). Onset đo bằng energy envelope 48kHz (không tin Whisper timestamps). Đặt theo đoạn (2–3 đoạn/câu, cắt ở env minima), 0 atempo, native tắt hẳn.
- sh050 clip câm: cửa miệng đo từ frame (mở ~2.0–3.3s + ~4.8–5.8s), đặt A onset 2.00, B onset 4.80.
- File: generated/sh0{20,40,50,60,70,80}-take001-dubbed.mp4 (video copy, AAC 192k). QC: corr(final,mix) 0.9999–1.0000, per-channel L/R 1.0, silence 0.0, ch_diff <0.001, WAV mix tag 3 read-back diff 0. Whisper base: đủ từ cả 6 câu (8/8, 12/12, 7/7, 10/10, 10/10, 9/9), 1 lần nói, không lặp.
- Lệch từ lớn nhất: sh060 "nên" sớm ~0.30s, sh040 đuôi sớm ~0.28s, sh070 ~0.18s, sh080 ~0.10s, sh020 ~0.16s — đều chấp nhận loose theo luật (không kéo quá 1.15x).
- Chi tiết: edit/dub-qc-ep024.md + edit/build_ep024_dub.py + build-log.json. Note từng take đã ghi vào episode.yaml; validator mặc định pass.
- Bài học ghi lại: Whisper trên take clone 48kHz đưa thẳng vào model cho transcript rác + timestamp vượt độ dài file (model tưởng input 16kHz) — phải resample về 16kHz trước.

## 07/12/2026 (09:16–09:35) — LỒNG XONG 6 shot đã duyệt (Colab ep024-dub, VieNeu v3 Turbo)

- 18 take clone (6 câu × t0.6/t0.8/t1.0), refs BaoClone sha 5bc6df8d + ThaoMyVeo sha 3c3b8566 (y hệt ep023). 0 atempo mọi câu; cắt theo đoạn ở energy minima; mix numpy 2 kênh giống hệt, WAV float32 header tag 3, read-back diff 0.00000.
- QC pass cả 6: corr(final,mix) 0.9999–1.0000, per-channel L/R 1.0, silence ngoài đoạn lồng 0.0; Whisper đủ từ 8/8, 12/12, 7/7, 10/10, 10/10, 9/9, mỗi câu 1 lần nói. Lệch từ lớn nhất: sh060 'nên' sớm ~0.30s, đuôi sh040 sớm ~0.28s — clone nhanh hơn miệng, chấp nhận loose thay vì kéo giãn. sh050 (clip câm): miệng mở ~2.0–3.3s và ~4.8–5.8s, đặt A onset 2.00, B onset 4.80. Chi tiết: edit/dub-qc-ep024.md.
- Lưu ý kỹ thuật: Whisper trên take clone 48kHz phải resample về 16kHz trước khi transcribe (không thì transcript rác + timestamp vượt file).
- Đính chính: sh010/sh030 trong episode.yaml vẫn là rejected_editorial (đúng như Bee ghi 09:13), không phải needs_review như báo cáo dub ghi nhầm.

## 07/12/2026 (09:20–09:30) — Frame v2 sh010 + sh030 XONG (Nano Banana, 1 attempt mỗi frame, 0cr)

- Đổi mặt theo mặt chuẩn sh050, giữ nguyên mọi thứ khác trong frame v1. sh010 v2 asset 4e37f8b9-6889-43ce-b5b9-48cce32ff09d (sha 3a3e3a46...), sh030 v2 asset 169b81ff-5d72-4559-a247-847e56164c0c (sha a66df70b...), 768×1376. File đã vào input/frames/ + ghi episode.yaml (first_frame v2, frame_status pending_review, approved_for_generation false, prompt v2).
- Kiểm tra bằng mắt của Bee: sh030 v2 giữ đúng góc (cửa trượt TRÁI + cửa gỗ PHẢI, không lật); sh010 v2 chổi push broom đúng vị trí; cả 2 không có chữ/chó/watermark. Dấu sparkle trắng góc dưới phải vẫn còn ở sh010 v2. Mặt do Richard quyết — CHỜ duyệt 2 frame v2 rồi mới gen lại take002 (10cr/clip).

## 07/12/2026 (09:35) — Richard REJECT frame v2 sh010 + sh030: 'không giống'

- Frame v2 (đổi mặt theo sh050) vẫn không giống ThaoMy theo mắt Richard. Frame v2 vẫn pending_review trong episode.yaml, chưa gen clip.
- CHỜ Richard chốt nguồn mặt cho lần sửa tiếp: (a) mặt chuẩn v002 selfie trực tiếp, (b) frame cắt từ clip sh050/sh070 đã duyệt, hay (c) Richard gửi ảnh chuẩn khác.
- 6 bản lồng vẫn chờ Richard nghe thử (chưa có ý kiến).

## 07/12/2026 (11:19) — Richard CHỐT nguồn mặt v002 cho frame v3

- Làm lại frame v3 sh010 + sh030, mặt lấy TRỰC TIẾP từ ảnh selfie chuẩn thao-my-face-front-v002 (không qua sh050 nữa), base vẫn là frame v1 (giữ nguyên dáng/váy/phòng/góc máy). Prompt v3: input/prompts/sh010-image-v3.txt, sh030-image-v3.txt.
- Đang dựng 2 frame v3 trong project Flow ep024 (tối đa 2 attempt/frame, 0cr). Xong sẽ trình ảnh frame v3 cho Richard duyệt TRƯỚC rồi mới gen lại take002.

## 07/12/2026 (11:20–11:29) — Frame v3 sh010 + sh030 XONG (Nano Banana, 2 attempt mỗi frame, 0cr)

- Mặt lấy trực tiếp từ selfie chuẩn v002 (base vẫn frame v1). sh010 v3 asset 138e2372-c20e-4ccc-9d29-11eccb5ccecc (sha cee55a38...), sh030 v3 asset f0dde78b-11cc-476a-85bf-9e2bdb646053 (sha b7e824d9...), 768×1376. Attempt 1 mỗi shot cũng còn trong project (sh010 4329c27a..., sh030 7edbc247...) — không dùng.
- LƯU Ý (browser báo + Bee xác nhận bằng mắt): attempt 1 và 2 ra mặt gần như giống hệt nhau — mặt thon + lý tưởng hóa hơn selfie v002 (mặt selfie tròn/đầy hơn); retry không kéo gần lại được. 2 frame v3 nhất quán mặt với nhau, nhưng mặt có phải ThaoMy không thì Richard quyết.
- Kiểm tra kỹ thuật: sh030 v3 giữ đúng góc (cửa trượt TRÁI + cửa gỗ PHẢI, không lật); sh010 v3 chổi/thùng/giấy giữ nguyên; sparkle góc dưới phải vẫn còn ở sh010 v3. sh030 v3 có nhãn 'AI' nhỏ góc dưới phải trên ảnh frame.
- Đã ghi episode.yaml (first_frame v3, prompt v3, frame_status pending_review, approved_for_generation false). CHỜ Richard duyệt 2 frame v3 rồi mới gen lại take002.
Đính chính: lần ghi yaml v3 đầu tiên fail (assert do chuỗi v2 xuất hiện 2 lần — trong path + trong note take001), file chưa đổi; đã ghi lại đúng ở lần 2, validator pass.

## 07/12/2026 (12:14) — Richard DUYỆT 2 frame v3 → đang gen take002 sh010 + sh030

- episode.yaml: sh010/sh030 frame_status approved, approved_for_generation true. Generation gate PASS.
- Đang gen 2 clip Veo 3.1 Lite (10cr/clip, 20cr; số dư lần cuối 50cr) từ đúng asset v3 (sh010 138e2372..., sh030 f0dde78b... — đã dặn verify bằng asset ID, không dùng attempt 1 hay v1/v2). Xong sẽ QC (aHash vs frame v3, audio, thoại, góc sh030) rồi trình duyệt take TRƯỚC khi lồng.

## 07/12/2026 (12:14–12:22) — Gen take002 sh010 + sh030 XONG, QC PASS cả 2

- Veo 3.1 Lite, Frames trực tiếp, đúng asset v3 (verify bằng asset ID). Credit 100 → 80 (20cr; số dư 100 là đã nạp lại 50cr/ngày từ 50cr sau đợt gen đầu).
- sh010 take002 (clip 41c3dff5, sha de528e89...): aHash first frame 3/256 vs v3; Whisper 13/13 từ, 1 lần nói 0–4.42s; năng lượng: nói 1.0–4.5s, im sau 5.0s — KHÔNG lặp (browser báo lặp là sai).
- sh030 take002 (clip d28f6046, sha cdb2464a...): aHash first frame 1/256 vs v3; góc PASS (cửa trượt TRÁI + cửa gỗ PHẢI, đúng frame v3 — take001 bị lật đã hết); Whisper 5/5 từ 'Rồi, lý do là gì?' 1 lần 0.74–2.00s; năng lượng im sau 2.5s — KHÔNG lặp, KHÔNG thừa 'Rồi' (browser nghe 'Rồi, lia là gì? Rồi.' là sai).
- Đã ghi take002 (needs_review) vào episode.yaml. CHỜ Richard duyệt 2 take002 rồi mới lồng.

## 07/12/2026 (12:47) — Richard REJECT take002 sh010 + sh030: 'không giống :('

- Lần thứ 3 mặt trượt: take001 (từ frame v1) → frame v2 → take002 (từ frame v3 đã duyệt). Mẫu hình: frame tĩnh mày duyệt được, nhưng mặt trong clip động Veo render lại vẫn trượt khỏi ThaoMy. Không gen lại mù nữa.
- CHỜ Richard chốt hướng: (a) gen lại take003 từ đúng frame v3 (10cr/clip, đánh cược Veo lần này giống hơn), hay (b) tạo nhân vật Flow mới từ mặt v002 rồi gen lại bằng character entity (khóa mặt chặt hơn theo skill cross-frame continuity), hay (c) mày mô tả chỗ lệch nhất (mắt/mũi/mặt dài-hẹp...) để sửa đúng chỗ.
- 6 shot đã lồng vẫn giữ nguyên, chờ 2 shot này xong mới dựng master.

## 07/12/2026 (12:48) — Richard CHỐT tạo nhân vật Flow từ mặt v002

- Hướng: tạo/dùng nhân vật ThaoMy002 từ đúng file v002 (theo runbook 02_characters/thao-my/RECREATE-FLOW-CHARACTER.md — mặt AI đã gen, qua được bộ lọc Flow; TUYỆT ĐỐI không dùng ảnh người thật trong source/). Nhân vật ThaoMy002 đã có trong acc Flow (project EP003) — kiểm tra trước, có rồi thì dùng lại, chưa có mới tạo (tên ThaoMy002, không đụng @ThaoMy mặt cũ).
- Cách làm theo runbook: gen thử 1 clip rẻ trước (sh010 take003, 10cr) với frame v3 đã duyệt + nhân vật làm ref mặt; mặt ổn mới gen sh030. Không làm hàng loạt trước khi clip thử qua.

## 07/12/2026 (12:48–13:01) — Nhân vật ThaoMy002 TẠO XONG + clip thử sh010 take003 QC PASS

- Character: ThaoMy002 KHÔNG có sẵn trong acc (EP003 chỉ có 'ThaoMyRef', không phải ThaoMy002) → tạo mới trong project ep024 từ đúng file v002 (SHA đã verify 8793c0ce...), 0cr. ID fa848d9d-4eac-478b-9f2b-b74d861a4581, URL https://flow.google.com/project/78d11379-edda-42ea-8135-8df064d941ea/character/fa848d9d-4eac-478b-9f2b-b74d861a4581. Không dùng ảnh nào khác, không tạo trùng.
- Clip thử sh010 take003 (clip 940ccac7, sha 6cc282ef...): Frames trực tiếp, Agent OFF, first frame v3 (verify asset ID), nhân vật @ThaoMy002 làm ref mặt, prompt nguyên văn. Credit 80 → 70. QC: aHash 3/256 vs v3; Whisper 13/13 từ, 1 lần nói 0.68–4.46s; năng lượng im sau 5.0s — KHÔNG lặp. Browser báo mặt giữ nét v002, gần selfie hơn các take trước — mặt do Richard quyết.
- Lưu ý: setting 'Return video without audio' của acc đang ON lúc bắt đầu, browser đã tắt OFF trước khi gen. Agent bị bật nhầm 1 nhịp lúc setup nhưng đã tắt lại và verify OFF trước khi submit.
- Đã ghi take003 (needs_review) vào episode.yaml. CHỜ Richard duyệt mặt take003 → nếu ổn mới gen sh030 take003 kiểu này.

## 07/12/2026 (13:02) — Richard DUYỆT sh010 take003 ('đỡ hơn') + lệnh CẮT 2s cuối

- Mặt nhân vật ThaoMy002 chấp nhận được → hướng character entity ĐÃ CỨU được mặt. take003 accepted_editorial.
- LỆNH DỰNG (ghi cho master): cắt 2s cuối của sh010 take003 (clip 7.93s, thoại dứt ~4.46s, sau 5.0s im — cắt còn ~5.9s).
- Đang gen sh030 take003 kiểu này (nhân vật + frame v3, 10cr).

## 07/12/2026 (13:03–13:12) — Gen sh030 take003 XONG, QC PASS

- Frames trực tiếp + nhân vật ThaoMy002, first frame v3 (verify asset ID — browser bắt được 2 asset tên giống 'Woman standing with arms crossed' khác, đã chọn đúng asset f0dde78b...), prompt nguyên văn. Credit 70 → 60.
- QC: aHash first frame 1/256 vs v3; góc PASS (cửa trượt TRÁI + cửa gỗ PHẢI); Whisper 5/5 từ 'Rồi, lý do là gì?' 1 lần 1.12–2.72s; năng lượng im sau 3.0s — KHÔNG lặp (take001 lặp 4.0–4.7s đã hết).
- Đã ghi take003 (needs_review) vào episode.yaml. CHỜ Richard duyệt mặt take003 → lồng 2 shot → dựng master (nhớ cắt 2s cuối sh010 take003).

## 07/12/2026 (13:13) — Richard DUYỆT sh030 take003, lệnh LỒNG GIỌNG

- Cả 8 shot giờ đã có take duyệt: sh010/sh030 take003 (nhân vật ThaoMy002), sh020/sh040/sh050/sh060/sh070/sh080 take001.
- Đang lồng sh010 + sh030 take003 bằng pipeline Colab/VieNeu như 6 shot sáng nay (giọng My clone ThaoMy, tắt hẳn tiếng Veo, 0 atempo). Xong mới dựng master (nhớ cắt 2s cuối sh010 take003).

## 07/12/2026 (13:13–13:26) — Lồng xong sh010 + sh030 take003, QC PASS

- Colab session mới ep024-dub2 (slot trống, session sáng đã hết), script ep024_dub_sh010_sh030.py, ref ThaoMyVeo. File: generated/sh010-take003-dubbed.mp4 (sha 98a982a6…), generated/sh030-take003-dubbed.mp4 (sha 3fc490db…), đều 7.92s, 720×1280, AAC. Native tắt hẳn cả 2.
- QC: corr(final,mix)=1.0000, L/R 1.0, im ngoài đoạn lồng 0.0; Whisper 13/13 và 5/5 từ, 1 lần nói. Lệch miệng lớn nhất: sh010 ~0.12s, sh030 ~0.08s.
- LƯU Ý cần nói với Richard: sh010 dùng atempo 1.15 ở đoạn B+C (đúng trần cho phép) — câu native nhanh bất thường (13 từ/3.78s), tốc độ tự nhiên để đuôi lệch +0.42s (vượt mức loose 0.30s đã chấp nhận sáng nay); đoạn A vẫn tự nhiên, sh030 hoàn toàn tự nhiên. Tai Richard quyết có chấp nhận không.
- Đã ghi dub vào episode.yaml. CHỜ Richard nghe thử 2 bản lồng → dựng master.

## 07/12/2026 (13:54) — Richard DUYỆT 2 bản lồng ('duyệt, lồng giọng cho khớp')

- Cả 8 bản lồng đều đã duyệt. Đang dựng master v1 từ 8 file đã lồng (sh010 take003 cắt 2s cuối theo lệnh 13:02; sh090/sh100 lấy đuôi sh070/sh080 nếu dùng được, không gen thêm; crop watermark Veo; laugh track cuối; SFX cú chốt sh080 chọn Freesound lúc dựng).
- CHƯA hẹn đăng — master xong trình Richard duyệt trước.

## 07/12/2026 (13:55–14:09) — Master v1 XONG, QC PASS (chờ Richard duyệt)

- Build: edit/build_ep024_master_v1.py (template ep023 v3). 8 take dubbed đã SHA-verify. Cắt sát: sh010 0.00-5.92 (đúng lệnh cắt 2s cuối), sh020 0.15-2.15, sh030 0.95-3.30, sh040 1.15-5.00, sh050 1.85-6.00, sh060 1.15-4.20, sh070 1.25-5.05, sh080 1.55-4.75, sh090 đuôi sh070 5.05-6.55, sh100 đuôi sh080 4.75-6.25. Video 31.32s, hard cut. Crop watermark chuẩn crop=608:1080:40:0 mọi shot, scale 720x1280, fps 30.
- Audio: mix từ đúng mix WAV đã lồng (không trích lại từ clip); sad trombone Benboncan 73581 CC BY 4.0 nghe 28.12-31.87s sau câu chốt sh080; Laugh Track 1 nghe 30.55-32.65s. Loudnorm I=-15.5:TP=-1.0:LRA=11 (đo thực I=-14.71, TP=-0.95 — xem QC).
- File: edit/ep024-master-v1.mp4 — sha a3d70b729045c074523aad205de410ec732b7a2b4d4d4363e05736e8df6655f6, 32.66s, 720x1280, 30fps, AAC 48kHz, 8.6 MB. Video 31.32s + black tail 1.34s.
- QC (edit/master-qc-ep024.md + edit/build-v1/build-report-v1.md): ffprobe PASS; silence giữa câu sạch; corr(final,mix) 0.972-1.000; Whisper 74/74 từ thoại đủ (thêm 4 từ 'Báo' do Whisper nghe nhầm nốt trombone — artifact ASR, không phải thoại thừa); contact sheet 1fps SẠCH chữ giả + watermark; sh010 cắt đúng 2s; trombone + laugh có mặt.
- CHƯA có phụ đề burn-in / SRT trong v1 (task không yêu cầu; nếu Richard muốn thì làm v1.1 từ cut.mp4 đã có). Không hẹn đăng — chờ Richard duyệt master.

## 07/12/2026 (14:30) — Richard DUYỆT master v1 ('ổn')

- Master v1 (sha a3d70b72…, 32.66s) DUYỆT nguyên trạng: không cần phụ đề burn-in, giữ sh100 (mắt Báo lim dim). CHƯA hẹn đăng — cần chốt ngày giờ + caption.
- Đề xuất: 19:00 T3 9/12 (slot 19:00 đầu tiên còn trống sau ep023 8/12, đúng luật 1 video/ngày; 9/12 chỉ có bộ ảnh bơi 09:00, không đụng video).

## 07/12/2026 (14:48) — Richard hỏi sub Remotion

- Master v1 DUYỆT nội dung nhưng CHƯA có sub — lỗi ở lệnh dựng v1 của tao (không ghi bước hoàn thiện Remotion theo production-workflow.md bước 7). Đang làm v1.1: gắn sub Remotion (BasicCaptions) + file .srt riêng, từ edit/build-v1/cut.mp4, không dựng lại từ đầu. Xong trình Richard duyệt lại v1.1 rồi mới hẹn đăng 19:00 9/12 (caption chưa chốt).

## 07/12/2026 (14:49–15:05) — Master v1.1 (Remotion subtitles) XONG, QC PASS

- Richard hỏi 'không lồng sub remotion ak?' sau khi duyệt v1 → làm v1.1 theo workflow bước 7: composition Remotion Boxed lưu ở edit/remotion/ (Remotion 4.0.543, Chrome headless shell 131, crf 18, concurrency 2), preview stills trước, render muted rồi mux lại đúng audio v1 bằng -c:a copy.
- File: edit/ep024-master-v1.1.mp4 (sha 21ad1e77…, 32.66s, 720×1280, 13.1 MB) + edit/ep024-master-v1.1.srt (13 cue, UTF-8). Captions 74 từ, timing theo Whisper trên master + neo onset năng lượng (đã sửa 6 chỗ Whisper sai: 'sao' sh050 16.28→17.12 do Whisper nén khoảng lặng 1.4s, 'em' sh070 22.12→22.40, 'vì' sh080 26.26→26.10, + smear từ đầu 3 câu).
- QC: audio MD5 trùng v1 (d8ecbb68…), loudness I=-14.71/TP=-0.95 y hệt v1; Whisper 78 từ = v1 (74 thoại + 4 artifact trombone); cửa sổ caption 19/19 điểm kiểm (có chữ trong lúc nói, không chữ lúc im/nhịp phản ứng/đuôi đen); contact sheet 31 frame sạch watermark + chữ giả, không caption nào che mặt/miệng.
- CHỜ Richard duyệt v1.1 → hẹn đăng (đã đề xuất 19:00 T3 9/12, caption đang chờ chọn).

## 07/12/2026 (15:04) — Richard DUYỆT master v1.1 ('duyệt')

- Master v1.1 (sha 21ad1e77…, 32.66s, sub Remotion Boxed + .srt riêng) DUYỆT. Chờ chốt caption rồi hẹn đăng 19:00 T3 9/12 cả TikTok + Facebook (nhãn AI bật, bìa mặt My, share story ON).

## 07/12/2026 (15:06) — Caption CHỐT + đang hẹn đăng 19:00 T3 9/12

- Caption CHỐT (Richard chọn): 'Chị đi 5 phút thôi mà. Ai bày ra đây? 🐶' — không affiliate, không link Shopee.
- Đang hẹn đăng 19:00 T3 9/12 cả TikTok + Facebook: nhãn AI bật, bìa mặt My, share story ON.

## 07/12/2026 (15:06–15:23) — HẸN ĐĂNG: Facebook XONG, TikTok KẸT xác minh

- FACEBOOK ĐÃ HẸN 19:00 T3 9/12 — post ID 2411302389609366, Page Chuyện Nhà Thảo My, đăng nhập Business Suite (mã 2FA 123247 ăn ngay; mã 901319 gửi sau không cần dùng). Xác minh 3 chỗ: dialog 'Reel scheduled', toast hẹn thành công, Planner cột T4 9/12 19:00 đúng caption. Caption đúng từng chữ, không link. Bìa thumbnail 2 = mặt My váy đỏ (bản chọn đầu hiện chó đã đổi). Story sharing ON cho riêng reel này (không bật 'Always share stories'). LƯU Ý: composer Business Suite KHÔNG có nút bật nhãn AI — không phải bỏ sót; nhãn AI các tập trước hiện qua tín hiệu Meta tự gắn, kiểm chứng sau lên sóng.
- TIKTOK CHƯA HẸN — TikTok Studio/upload trả 403 khi chưa đăng nhập; đăng nhập @chuyennhathaomy qua được user/pass nhưng bước 'Verify it's really you' chỉ có Email h***r@gmail.com, bấm không ăn + widget xác minh hiện hình chữ nhật đen đặc không load — không gửi được mã, không hiện ô nhập mã. Cần Richard take over trình duyệt (tab t3) bấm Email + nhập mã, rồi kiểm tra lại Studio có vào được không mới hẹn được 19:00 9/12. Chưa upload/chưa hẹn gì bên TikTok.

## 07/12/2026 (15:23–16:13) — ĐÃ HẸN CẢ 2 BÊN 19:00 T3 9/12

- TikTok ĐÃ HẸN: post 7716487484854570258 (https://www.tiktok.com/@chuyennhathaomy/video/7716487484854570258), 19:00 9/12 (GMT+7), caption đúng, nhãn AI BẬT (video page hiện 'Creator labeled as AI-generated'), bìa mặt My váy đỏ, video 00:32, check nhạc 'No issues found'. Richard tự take over đăng nhập xong (xác minh email), sau đó Studio vào bình thường — lỗi 403 chỉ xảy ra khi chưa đăng nhập. Lúc submit TikTok hỏi 'Continue to post?' vì check nội dung chưa xong — đã xác nhận, lịch lưu thật (Posts list 32 bài, bài này lên đầu).
- Facebook ĐÃ HẸN (từ trước): post 2411302389609366, 19:00 9/12, caption đúng, bìa mặt My, story ON; composer không có nút nhãn AI (kiểm sau lên sóng).
- Kiểm chứng lên sóng đã đặt 19:20 9/12 (cron ep024-verify-1920-0912). Sau lên sóng: Richard tự ghim TikTok + share story TikTok tay (theo luật).

## 09/12/2026 (19:20–19:25) — KIỂM CHỨNG LÊN SÓNG: CẢ 2 BÊN LIVE

- Facebook: live 19:01, caption đúng, bìa mặt My váy đỏ, story đã share, 7 views/0 tương tác lúc 19:21. KHÔNG có nhãn AI do Facebook tự gắn (composer Business Suite vốn không có nút bật).
- TikTok: live đúng 19:00, nhãn 'Creator labeled as AI-generated' CÓ, 0 like/comment/view lúc 19:24.
- LỆCH ID: post ID hẹn Facebook 2411302389609366 không resolve ra bài public (content_id thật 1254814530211370, reel ID 1498005665861871) — ID hẹn là ID nội bộ, không phải ID public. Bài học: lần sau đối chiếu bằng content_id/reel ID thật, đừng chỉ tin ID hẹn.
- Log đầy đủ: ~/workspace/goals/chuy-n-nh-vy-ai-series/hidden_files/verify-ep024-2026-12-09.md
