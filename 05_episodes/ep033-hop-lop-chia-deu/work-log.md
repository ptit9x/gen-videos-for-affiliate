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
