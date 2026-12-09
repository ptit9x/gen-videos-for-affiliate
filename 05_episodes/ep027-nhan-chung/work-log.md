# Work log — ep027-nhan-chung

## 09/12/2026 — Chuẩn bị gói bàn giao Muse

Theo yêu cầu Richard: không điều khiển Flow trực tiếp, chuẩn bị prompt + tài liệu để Muse làm. Đã lập: `episode.yaml` (schema 2, 6 shot, approved_for_generation=false, frame_status=pending_review, flow_project=null); 12 prompt `input/prompts/` (6 image + 6 motion, tiếng Việt, theo template ep026); references copy từ ep026 — 5 hash khớp 100% manifest ep026 (đối soát bằng shasum); `production/muse-handoff.md` (thứ tự dựng frame từ 5 frame ep026 đã duyệt 23:54 08/12, cổng duyệt luật 26/11, giới hạn sửa ảnh ~3 lượt); tracker thêm dòng ep027 `ready_for_muse`, chưa phân công Muse. LƯU Ý: validator `06_automation/validate_episode.py` chưa chạy được trên máy này (thiếu jsonschema/pyyaml, venv tạo không thành công) — cấu trúc mirror ep026 nhưng CHƯA qua validator. Chưa tạo frame/media.

## 09/12/2026 — Richard duyệt r04

Richard duyệt trong chat sau khi xem cấu trúc r04 + hook siết. Trạng thái: thoại/premise đã duyệt; frame, trang phục-frame và gen chưa duyệt — bước tiếp theo tra sổ `00_docs/flow-frame-locations.csv` + `REGISTRY.md`, dựng/trình từng frame trước gen (luật 26/11). Chiến lược `00_docs/content-strategy-2026-12-09.md` vẫn ghi đề xuất (chưa có câu duyệt riêng cho tài liệu này).

## 09/12/2026 — R04: sửa nhịp sau phản hồi Richard "r03 nhạt"

Richard nhận xét r03 chưa thấy hay, nghi nhạt. Chẩn đoán: bí ẩn chết từ giây đầu (thấy dép dưới cằm ngay khi đọc hình), sh020–030 nhại lại một lời đòi đồ, My thắng quá dễ, không có beat để share. R04 đổi cấu trúc: bắt quả tang ngay giây đầu (Báo nằm trên kho đồ của My ở cửa), escalation 3 phản đòn của Báo (từ chối hối lộ gân bò → ôm cả kho khi bị đếm → giữ chặt nhất chiếc dép rách My định vứt), twist đổi màu sang cú ấm, My đầu hàng ("Kho này phê duyệt") rồi chốt câu hỏi hai vế "lấy lại hay cho hẳn". Lưu r03 tại `prep/before-r04/script.md`. Siết hook cùng ngày theo phản hồi Richard "cần hook 2 giây đầu đủ mạnh": sh010 đổi thành "Bị mất đồ bốn lần trong tháng. Trộm là người trong nhà." — giây 0–2 là số liệu + bị phạm tội, nửa cú cười (thủ phạm là chó) do hình trong cùng frame giơ, kèm ràng buộc trim đầu dựng thẳng vào khung mở màn. Chưa tạo frame/media; r04 chờ duyệt.

## 09/12/2026 — Viết lại r03 theo chiến lược sau scan 08/12

Richard báo videos flop, yêu cầu chiến lược cho các tập tiếp theo, viết lại ep027, trang phục giữ nguyên ep026. Đã lập `00_docs/content-strategy-2026-12-09.md` (đề xuất chờ duyệt) và viết lại script thành r03: bỏ toàn bộ thoại Báo (r02 lồng clone 5 shot — đúng dạng scan 08/12 chấm 1–3 views TikTok), chuyển My solo 6 shot ~33s, hook số tiền 189 nghìn trong 2 giây đầu, twist chuyển sang diễn xuất của Báo (ôm dép ở sh040), kết bằng câu hỏi hai vế cho người xem. Lưu r02 tại `prep/before-r03/script.md`. Lập `wardrobe.md`: váy SANJOLI trắng giữ nguyên ep026 theo chỉ định Richard. Chưa tạo frame/prompt/media; kịch bản r03 và chiến lược chờ duyệt.

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 42s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Trang phục chốt kem + sửa wardrobe theo r04 (Bee)

Richard chốt kem 15:32 09/12 (thay chỉ định trắng trong r04). Đã sửa: wardrobe.md (váy SANJOLI kem, ref ep002-sanjoli-kem sha 214c8c45…, đạo cụ đống 4 món theo r04 thay mô tả đôi dép cũ), script.md (3 chỗ trắng → kem), 6 image prompt (trắng → kem, ref kem), episode.yaml (script_note + image_sources kem + sha image_prompt tính lại, verify PASS), muse-handoff.md (váy kem), tracker (váy kem). Ref trắng đã xóa khỏi input/references của ep027. Thoại r04 không đổi. Tiếp theo: làm 6 frame theo handoff, gốc 5 frame ep026 đã duyệt, trình Richard duyệt từng frame trước khi gen clip.
