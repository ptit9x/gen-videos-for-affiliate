# Báo (trước đây gọi là Ghost) — chó Golden Retriever của Thảo My

- Giống: Golden Retriever. Tên chính thức: **Báo** (chốt 01/12/2026 tại `ep019-em-co-ten-roi`; tên cũ "Ghost" theo reel gốc `ep027` đã đổi sang "Báo"). Thư mục vẫn giữ `02_characters/ghost/` để bảo toàn đường dẫn/lịch sử tham chiếu.
- Xuất hiện lần đầu: `ep018-don-hang-bi-an` (30/11/2026 — trong `ep018` chó chưa có tên, gọi theo giống là Golden; `"Golden"` là giống chó, KHÔNG phải tên).
- Tập đặt tên: `ep019-em-co-ten-roi` (chốt 01/12/2026 — chú chó tự nhận tên **Báo** và bảo My ở nhà gọi là "sếp").
- Ở `ep027-nguoi-mot-tay`, `sh060`: My chốt `"Là Báo đó. Báo ơi, lại đây!"`, Báo chạy vào khung hình — đây là lần xuất hiện sau, không còn là debut.
- Ref mặt đã chốt: `approved/ghost-golden-front-v001.webp`
  (1600×1600, sha256 `f416ad786e81f54d813ef4294b2684f98cc1af8f299693270f5d4f1226a1e7d6`,
  copy từ `~/workspace/imagine_media/media-generation-ghost-golden-flow-reference-fr-0-17db7bdf-cf9c-4102-8877-15bd9460b990.webp`, gen 22/11/2026).
- Đã bỏ, KHÔNG backup vào repo: bản mèo cam (Richard đổi lại thành chó),
  bản Golden variant trước đó (chỉ giữ bản flow-reference-front này).
- Chưa dùng trong frame nào tính đến 26/11/2026 — khi làm frame ep027 sh060
  thì lấy file này làm ref, rồi ghi asset/project Flow mới vào đây.
- Giọng Báo (mẫu clone, 03/12/2026 — theo lệnh Richard "lấy giọng tập trước training cho Báo"):
  nguồn `05_episodes/ep019-don-hang-bi-an/generated/sh050-take001.mp4` (clip `6cdf1de2…`,
  7,93s, giọng Veo native "Chị ơi, nhà mình có Netflix không?" — Richard duyệt 02/12),
  cắt đoạn thoại 1,70–4,80s thành mẫu 3,10s: `source/bao-voice-sh050-netflix.wav`
  (sha256 `5bc6df8d4dfc94d345bd93ab1217f1bf225f82de46eedda4cc2db352eddfe7a9`,
  48kHz mono) + `.mp3` (sha256 `f0119fb50b066b0c1a4fcffa55b3f803f1e95a463027d14f5d1fa0d1214ade12`)
  + transcript `source/bao-voice-sh050-netflix.txt`. Dùng làm reference cho VieNeu v3 Turbo
  clone (zero-shot từ sample, không phải train model); chưa lock thành preset — chỉ 1 câu,
  7 từ, chưa có mẫu giọng "sếp"/trầm đanh đá. Muốn đồng nhất thật thì phải mute tiếng Veo
  native ở các shot Báo ep020 rồi lồng clone này hậu kỳ, vì Veo gen mỗi shot một giọng khác nhau.
