# Work log — ep028-nghe-chon-loc

## 09/12/2026 — R04: viết lại lần 2 sau phản hồi "r03 không hay"

Richard nhận xét r03 không hay. Chẩn đoán: twist "bánh tên đi tắm" lỏng logic (chó vẫn muốn bánh, việc lùi lại vì cái tên không thuyết phục); trò tai chọn lọc lặp một note, không ai thua; My bình luận thay vì hành động. R04 đổi thành đàm phán bánh–lông đảo ngược leverage: dọa cất bánh → chó ngồi dậy; đòi đổi chải lông → chó lùi khuyểu; đếm đến ba → chó nằm lại nhắm mắt (lá bài đếm thất bại); My đầu hàng "bánh trước, lông để mai" → chó bật dậy vẫy đuôi tức thì. Mọi beat là động tác đơn gen được (nằm nhắm/hít mũi/ngồi dậy/lùi/bật dậy vẫy đuôi); sh010 và sh050 dùng chung frame nằm mắt nhắm. Câu hỏi hai vế "giả điếc chuyên nghiệp hay nghe một chữ là dậy". Lưu r03 tại prep/before-r04/script.md. Chưa tạo frame/media; r04 chờ duyệt.

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 41s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep029-nghe-chon-loc → ep028-nghe-chon-loc bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 09/12/2026 — R03: viết lại theo chiến lược sau scan 08/12

Richard yêu cầu review ep028 mới (sau đổi số 09/12, trước là ep029-nghe-chon-loc). R02 có cùng lỗi các r02 ngày 05/12: Báo thoại 5/10 shot, hook yếu ("Báo, ra đây chị chải lông"), không câu hỏi kết, 41s/10 clip. R03: My solo 7 shot ~33s; giữ premise tai chọn lọc và hai câu đắt r02 ("tin nhắn tự động" — chuyển thành My dịch cái nhắm mắt; "thuê bao vừa tắt máy" — My kết khi Báo úp cằm); twist mới: gài "bánh này tên là đi tắm", Báo chồm dậy khựng rồi tự ngắt kết nối; chốt câu hỏi hai vế "gọi tên hay nhắc đồ ăn". Ghi ràng buộc đạo cụ: bao bánh nhãn trơn không chữ (chống lỗi chữ giả). Lập wardrobe.md đề xuất (áo thun nâu sữa + quần âu đen) chờ duyệt. Lưu r02 tại prep/before-r03/script.md. Chưa tạo frame/media; r03 + trang phục chờ duyệt.

## 09/12/2026 — Richard duyệt r04 + lập gói bàn giao Muse

Richard duyệt kịch bản r04 trong chat. Script header ghi ĐÃ DUYỆT (trang phục đề xuất và frame/gen chưa duyệt). Đã lập: episode.yaml (schema 2, 7 shot, approved_for_generation=false); 14 prompt input/prompts/ (7 image + 7 motion, tiếng Việt); 4 references copy từ ep026 (hash khớp; không có ref trang phục vì set đang đề xuất thuần); production/muse-handoff.md (gate trang phục trước khi dựng frame, kế hoạch frame A–D có dùng lại frame nằm mắt nhắm cho sh010/sh020/sh050); tracker ep028 → ready_for_muse. Chưa tạo frame/media; chờ Richard duyệt trang phục và phân công Muse.

## 09/12/2026 — Richard chỉ định trang phục: váy SANJOLI đen

Richard chỉ định giữ nguyên váy tập trước nhưng màu đen → đầm maxi lụa hai dây SANJOLI màu đen (bộ đen đã dùng ep006, ref `02_characters/thao-my/wardrobe/sanjoli-maxi-dress-black-reference.png`, hash `c65c647d…`, copy nguyên byte vào input/references). wardrobe.md chuyển ĐỀ XUẤT → ĐÃ CHỈ ĐỊNH. 7 image prompt đổi khối trang phục + re-hash; episode.yaml thêm wardrobe source cho cả 7 shot + cập nhật hash; muse-handoff cập nhật: bỏ gate trang phục, gốc dựng frame = 5 frame ep026 duyệt 08/12 đổi màu trắng→đen bằng Nano Banana. Tracker cập nhật ghi chú. Chưa tạo frame/media.
