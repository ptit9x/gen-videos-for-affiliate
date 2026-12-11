# Work log — ep029-ban-vay-tien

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

## 09/12/2026 — R05: viết lại thành talking-head một góc máy (chuyển đổi format mới)

Richard duyệt hướng chuyển đổi format talking-head (học model kênh "Đào Dũng | Hanoi") trong chat 09/12 và yêu cầu 3 kịch bản viral thay ep028–ep030. R05 "Nhầm Lương": My kể chuyện vào máy, 1 góc cố định máy tĩnh, 5 clip ~38s cùng 1 frame nền (chỉ đổi tư thế tay), Báo nằm nền im không thoại, trụ tiền/công việc, hook số tiền 33 triệu rưỡi, twist mail thưởng nằm spam, câu hỏi hai vế bật/tắt thông báo ngân hàng. Tiêu đề theo công thức lặp lại mới: "Công ty chuyển nhầm 25 triệu cho tôi, chỉ vì một email." Trang phục đề xuất dùng lại váy SANJOLI đen làm "đồng phục" kênh cho ep028–030. Đề xuất đổi tên folder → ep028-nham-luong, chờ duyệt. Lưu r04 tại prep/before-r05/script.md. Handoff Muse r04 tại production/muse-handoff.md BẤT HOẠT khi r05 được duyệt — cần handoff mới. R05 nháp chờ duyệt; chưa tạo prompt/frame/media.

## 09/12/2026 — R06: viết lại sau phản hồi "không hay, làm sao lấy được comment"

Richard chê r05: kể chuyện khép kín, khán giả không có phe để chọn, không có gì để sửa, câu hỏi kết quá dễ trả lời. R06 gắn 3 cơ chế lấy comment: (1) My làm điều 50% khán giả sẽ chê — tuyên bố "người lớn phải trả lại" nhưng thực đợi 4 ngày xem có ai đòi (tự vạch mặt, điểm khán giả muốn sửa); (2) câu hỏi kết chuyển sang hỏi chuyện người xem "đợi người đòi hay tiêu luôn cho khỏi đấu tư tưởng" — hai vế đều phải bảo vệ bản chất; (3) caption mời kể chuyện tiền lạ. Thêm punch tự giễu "căng thẳng bốn ngày vì tiền của chính mình". Giữ format talking-head 1 frame nền, tiêu đề công thức, spec gen/giọng/hậu kỳ như r05. Lưu r05 tại prep/before-r06/script.md. Chưa duyệt, chưa gen.

## 10/12/2026 — R07 "Lương Nhầm": viết lại sau phản hồi "quá nhạt, cần viral"

Richard chê r06 nhạt. Chẩn đoán: twist "tiền là thưởng của mình" xả hết căng thẳng, câu hỏi có đáp án đúng giáo trình. R07: tiền chuyển nhầm là lương đồng nghiệp cùng vị trí (33,5tr vs 8,5tr); My trả lại trong 7 phút, 6 phút đầu chụp màn hình; đồng nghiệp tiết lộ "đòi gấp đôi, họ đồng ý luôn"; câu hỏi "mang ảnh lên sếp hay xóa đi nộp CV chỗ khác". 4 điểm cãi + đề xuất open loop phần 2 (chờ Richard chốt). Lưu r06 tại prep/before-r07/script.md. Chưa duyệt, chưa gen.

## 10/12/2026 — R08 "Bạn Vay Tiền": đổi tình huống theo phản hồi "chưa đủ đời, chưa phổ thông"

Richard: r07 tốt hơn nhưng chưa chạm số đông. R08 đổi sang chuyện bạn thân vay 5 triệu tám tháng không trả, đăng story iPhone mới; My comment đòi công khai; bạn trả kèm "Trả cho đứa tính toán" rồi chặn. Câu hỏi "đòi thẳng hay bỏ tiền giữ bạn". Đề xuất folder ep028-ban-vay-tien. Lưu r07 tại prep/before-r08. Chưa duyệt, chưa gen.

## 10/12/2026 — Richard duyệt r08 + lập gói bàn giao Muse

Richard duyệt kịch bản r08 "Bạn Vay Tiền" trong chat. Đã cất hồ sơ cũ r04 vào `prep/before-r05/production/` và lập hồ sơ mới cho r08: `script.md` đánh dấu đã duyệt, `wardrobe.md` (đề xuất váy SANJOLI đen, chờ chốt cùng frame đầu), 12 prompt tại `input/prompts/` (`sh010`–`sh060`), `episode.yaml` (schema 2, revision 2, 6 shot, SHA-256 đầy đủ), `production/muse-handoff.md`. Tracker chuyển `ready_for_muse`. Chưa tạo project Flow, chưa gen frame/clip.


## 10/12/2026 — R09: cập nhật sau review kịch bản

Lưu bản r08 tại `prep/before-r09/script.md`. Sau review và xác nhận từ Richard ("đăng bài nhé"), cập nhật đồng bộ r09 (`script.md`, `episode.yaml` rev3, 5 prompt `sh020-image`, `sh020/sh040/sh050/sh060-motion`, `wardrobe.md`, `production/muse-handoff.md`, `production-tracker.csv`): (1) đổi "đăng story / comment story" sang "đăng bài / bình luận thẳng dưới bài" (chặt logic đòi công khai, giảm từ tiếng Anh cho Veo/TTS); (2) đổi câu hỏi kết `sh060` sang "bạn đòi công khai như tôi, hay nhắn riêng cho êm?" (chia phe 50/50); (3) đổi tư thế `sh020` sang cầm điện thoại lướt rồi ngẩng lên nhướng mày, đồ họa bài đăng chèn nổi Remotion; (4) rút gọn nhịp `sh050` còn 16 từ để chừa khoảng đứng hình + SFX cuối. Chưa tạo project Flow, chưa gen frame/clip.

## 11/12/2026 — Đổi số ep028-nghe-chon-loc → ep029-ban-vay-tien

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.
