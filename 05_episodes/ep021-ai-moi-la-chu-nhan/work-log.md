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
