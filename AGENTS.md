# Hướng dẫn làm việc trong dự án

Workspace sản xuất video sitcom AI ngắn hướng tới affiliate cho Page **Chuyện Nhà Thảo My** (giai đoạn thử nghiệm). Quy trình Flow qua UI đã chạy thành công; chưa có runner tự động. File này chỉ giữ quy tắc luôn áp dụng — **chi tiết theo chủ đề ở [00_docs/agents/](00_docs/agents/README.md); đọc file liên quan trước khi làm việc đó.**

## Giao tiếp

- Trao đổi, viết kịch bản, báo cáo bằng tiếng Việt. Prompt tạo hình/video có thể tiếng Anh; lời thoại giữ tiếng Việt có dấu.
- Ưu tiên hoàn thành đầu việc được yêu cầu; chỉ hỏi điểm thực sự chặn, tiếp tục phần độc lập.
- Phân biệt rõ **đề xuất / đã chốt / đã kiểm chứng**. Không biến gợi ý trong tài liệu thành quyết định của chủ dự án; không ghi mục tiêu thành kết quả; không báo đã chạy/đạt nếu chưa làm.
- Khi viết nội dung mới, ghi rõ tên đang dùng, phiên bản và các điểm cần chốt.

## Luôn cấm

- **Không tự đăng/xuất bản.** Chỉ đăng khi người dùng yêu cầu rõ cho bài cụ thể; tạo xong clip ≠ được đăng.
- **Không gen video khi chưa trình frame cho Richard duyệt** (luật 2026-11-26, mọi clip, kể cả frame cũ). Mặt do người dùng quyết.
- Không tự tạo link affiliate; chỉ dùng link người dùng cung cấp.
- Không ghi đè nguồn, frame đã dùng, master tốt duy nhất; render ra file tạm, đạt QC mới thay.
- Không lưu secret, cookie, mật khẩu, session. Không force-push, tự merge, viết lại lịch sử Git.
- Không sửa bản lưu nghiên cứu trong `00_docs/research/` (viết bản mới thành file riêng), trừ khi được yêu cầu.
- Không dùng gflow CLI/công cụ reverse-engineered; không dùng chế độ Ingredients hoặc Agent của Flow để gen video người thật.

## Kênh và nhân vật

- Facebook: https://www.facebook.com/chuyennhathaomy · TikTok: https://www.tiktok.com/@chuyennhathaomy (tạo 2026-11-14).
- Video công bố Thảo My là AI đã có: https://www.facebook.com/share/r/18EVd1BLCM/ — không đề xuất làm lại. Giữ công bố nội dung AI khi đăng.
- Nhân vật duy nhất: **Thảo My** (Vy/Minh/Quân trong research không phải dàn đã triển khai). Mặt/tóc chuẩn `thao-my-face-front-v002.png`, body v003 trong `02_characters/thao-my/approved/`. Không tạo lại nhận diện bằng chữ thuần. Chi tiết: [identity-wardrobe.md](00_docs/agents/identity-wardrobe.md).
- Giọng chính thức: clone **ThaoMy**; giữ tiếng Veo chỉ khi là nữ miền Bắc.

## Workspace

Thứ tự: `00_docs` → `01_brand` → `02_characters` → `03_locations` → `04_products` → `05_episodes` → `07_analytics` (`06_automation` bỏ 2026-12-09, giữ số). Kịch bản, clip, bản giao nằm trong từng tập; không tách kho chung. Đường dẫn cũ chưa đánh số trong research là lịch sử.

- `00_docs/`: [README](00_docs/README.md), [production-workflow.md](00_docs/production-workflow.md) (giao việc Muse), `production-tracker.csv`, `production-plan.md` (đề xuất, chưa duyệt toàn bộ), `research/`.
- `01_brand/`: avatar/banner kênh, không phải master nhân vật.
- `02_characters/thao-my/`: `approved/`, `review/`, `source/`, `wardrobe/` (+ `REGISTRY.md`), `references.json`, `character.yaml`.
- `03_locations/`: ba bối cảnh đang chờ duyệt.
- `04_products/`: hồ sơ sản phẩm, `affiliate-links.csv`, `affiliate-suggestions.csv`, `affiliate-placements.csv`.
- `05_episodes/`: mỗi tập có script, `episode.yaml` (hồ sơ sản xuất duy nhất; validator offline đã bỏ 2026-12-09), `input/frames/`, `generated/`, `edit/manifest.yaml`, `delivery/`, `work-log.md`.
- `07_analytics/`: `publications.csv`, `weekly-review-instructions.md`; chỉ ghi số liệu thật.
- Skill: `$thao-my-episode` (tạo kịch bản/hồ sơ tập, `/Users/richard/.codex/skills/thao-my-episode/SKILL.md`), `$sitcom-flow-assembly` (hậu kỳ, QC), `remotion-best-practices`.

## Nội dung video

- Người thật điện ảnh, hài đời sống/cà khịa bằng thoại và diễn xuất; 25–40 giây, dọc 9:16.
- **Hook (2026-12-07):** mở thẳng bằng câu thoại/xung đột mạnh nhất; kết bằng một câu hỏi cụ thể gắn tình huống. Áp dụng cho bản mới, không sửa bài đã đăng.
- **Caption đăng bài ngắn (2026-12-12):** caption Facebook/TikTok chỉ 1 dòng ngắn (hook/outcome + 🐶). Caption dài phủ lên đáy video, che nội dung và phụ đề. Câu hỏi kết để trong video, không lặp dài ở caption.
- Mỗi clip ~8 giây là đơn vị độc lập: một người nói, một câu trọn ý (12–18 từ), một hành động chính. Quá dài thì tách clip. Cấu trúc tham khảo Hook → Tình huống → Cà khịa → Chốt hài; cho phép clip phản ứng không thoại.
- Mỗi clip ghi người nói, thoại, hành động, góc máy, ảnh tham chiếu, thời lượng. Ưu tiên góc đơn, cắt qua lại; chữ trên điện thoại/đồ họa thêm ở hậu kỳ. Video chỉ nhận một frame cảnh đầu đã duyệt.

## Quy trình tóm tắt

1. Nhận tập: đọc/cập nhật `production-tracker.csv`, không nhận tập của người khác → [operations.md](00_docs/agents/operations.md).
2. Kịch bản + hồ sơ: `$thao-my-episode`; đọc `wardrobe.md` của tập → [identity-wardrobe.md](00_docs/agents/identity-wardrobe.md).
3. Frame: dùng lại frame có sẵn trong Flow trước; dựng mới bằng Nano Banana (0 credit); **trình frame duyệt** → [flow-generation.md](00_docs/agents/flow-generation.md).
4. Clip: Frames trực tiếp, tắt Agent, Veo 3.1 Lite, prompt ngắn → [flow-generation.md](00_docs/agents/flow-generation.md).
5. Hậu kỳ: crop icon Veo → ghép → giọng clone → phụ đề BasicCaptions → 1 SFX ở twist cuối; xuất 1080×1920/30fps → [post-production.md](00_docs/agents/post-production.md).
6. QC và bàn giao → [qc-delivery.md](00_docs/agents/qc-delivery.md).
7. Ghi `work-log.md`, `publications.csv`; dọn backup theo chính sách → [operations.md](00_docs/agents/operations.md).

Lịch sử ep000–ep004: [episode-history.md](00_docs/agents/episode-history.md). Bản `AGENTS.md` đầy đủ trước khi rút gọn: [archive](00_docs/agents/archive/AGENTS-full-2026-12-10.md).
