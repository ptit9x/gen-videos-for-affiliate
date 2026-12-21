# wedding-hall — Giao việc Muse: sinh ứng viên location sảnh tiệc cưới

Ngày lập: 2026-12-21. Phạm vi: **chỉ tạo ứng viên ảnh location trống** phục vụ ep044 (kịch bản r01 đang chờ Richard duyệt — Muse KHÔNG đụng vào kịch bản, không dựng frame nhân vật, không gen video). Cơ sở ủy quyền: flow-generation.md mục "Tự bổ sung bối cảnh" (tạo location trống vào `review/`, chờ duyệt) + yêu cầu của Richard 19/12 trong chat.

## Việc phải làm

1. Đọc `AGENTS.md`, `00_docs/production-workflow.md`, `00_docs/agents/flow-generation.md` trước.
2. Dùng project **`CNTM · LAB · Thảo My`** (project thử nghiệm bối cảnh — ep044 chưa được tạo project riêng vì kịch bản chưa duyệt). Ưu tiên kiểm tra ảnh sẵn có trong Flow qua picker "Chọn dự án" trước; chưa có sảnh tiệc cưới nào trong sổ thì mới tạo mới.
3. Gen ảnh bằng **Nano Banana text-to-image (0 credit)** với prompt nguyên văn trong [README.md](README.md). Không dùng Agent/Ingredients. Nếu UI đòi phí > 0 credit: dừng, báo Richard, không tự chấp nhận.
4. Gen **1–2 ứng viên** là đủ (góc chính + có thể 1 biến thể góc/nhịp đèn). Không sinh hàng loạt.
5. Tải bản tốt về `03_locations/wedding-hall/review/wedding-hall-v001.png` (bản 2 là `-v002.png`), tính SHA-256 byte thật.
6. Cập nhật bảng trạng thái trong `README.md` (file, nguồn, project, asset ID Flow, credit thực tế) và `location.json` (mục `candidates`: file, width, height, sha256, tool "Flow Nano Banana", created_date). Không tự ghi approved/master.
7. Commit mô tả rõ `wedding-hall: ung vien location v01 cho ep044` (hoặc nhánh riêng `codex/muse-<mã>-wedding-hall` nếu chưa có quyền push main), ghi handoff vào `00_docs/production-tracker.csv` dòng ep044 hoặc work-log khi được gán mã tài khoản.

## Cổng duyệt

- Ảnh xong là **trình Richard duyệt** (kèm ghi chú kiểm tra: không người, không chữ, đèn đủ sáng cho cận mặt, sàn không loang lỗi).
- Richard duyệt mới copy vào `approved/` + cập nhật `master_reference`. Chưa duyệt thì không dùng vào frame ep044 và không coi là bối cảnh khóa.

## KHÔNG làm

- Không gen video, không dựng frame có Thảo My, không sửa kịch bản/wardrobe ep044.
- Không tạo project Flow mới cho ep044; không di chuyển/xóa tài sản LAB cũ.
- Không tự tạo link affiliate hay gán váy SANJOLI màu nào (việc đó là của Richard khi duyệt).
- Tài khoản Muse: **chưa phân công** — chờ Richard gán mã (ví dụ `muse-01`); chưa có mã thì chỉ chuẩn bị đọc hồ sơ.
