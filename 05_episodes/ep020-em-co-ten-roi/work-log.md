# Work log — ep019 Em Có Tên Rồi!

## 2026-12-01 — Tạo hồ sơ tập ep019 (chốt tên Báo)

- Richard xóa `ep019-chup-anh` và `ep020-nice-guy` cũ, gửi kịch bản Tập 02 trong mạch Golden để nối tiếp `ep018-don-hang-bi-an` tại slot `ep019`.
- Richard duyệt 3 đề xuất kỹ thuật/hậu kỳ (continuity váy đỏ `aff-0010` từ `ep018`, tách 1 người nói / 1 shot Flow + voice-over cho chó ở hậu kỳ, dựng bằng Remotion + quy chuẩn âm thanh repo) và chốt tên chính thức cho chú chó Golden Retriever là **Báo** (thay cho tên `Ghost` trước đây).
- Đã khởi tạo `05_episodes/ep019-em-co-ten-roi/` (`script.md`, `wardrobe.md`, `episode.yaml`, `edit/manifest.yaml`, `input/references/`, `input/prompts/`), đồng bộ tên **Báo** sang `02_characters/ghost/README.md`, `05_episodes/ep018-don-hang-bi-an/script.md`, `05_episodes/ep025-nguoi-mot-tay/` và `05_episodes/README.md`.
- Còn chờ trước khi sản xuất:
  1. Xác nhận có giữ nguyên chuẩn không nhạc nền + 1 SFX cuối hay chèn nhạc nền vui ngắt nhịp ở `sh010` lúc hậu kỳ.
  2. Tạo project Flow `CNTM · EP019 · Em Có Tên Rồi!` và dựng/duyệt 5 frame cảnh đầu (`input/frames/`).

## 2026-12-02 — Chốt gen Veo native voice cho Báo

- Richard chốt (`02/12`): *"Giọng của Báo tao đang tìm, sẽ để Muse chốt cái đó, cứ gen native voice của Veo đi"*.
- Đã cập nhật `input/prompts/sh020-motion.txt`, `sh040-motion.txt`, `sh050-motion.txt` sang gen native voice tiếng Việt nam trẻ miền Bắc (bỏ `mouth closed, no speech`), cập nhật SHA-256 trong `episode.yaml`, cập nhật `script.md` và `edit/manifest.yaml`. Câu tail `sh010` (`"Em phản đối."`) giữ tách hậu kỳ để đảm bảo 1 người nói / 1 shot Flow.
- Ghi chú: `ep019` không còn bị chặn bởi việc tìm giọng Báo trước khi gen; nguồn giọng cố định của Báo sẽ do Muse chốt sau nếu cần lồng fallback/hậu kỳ.
