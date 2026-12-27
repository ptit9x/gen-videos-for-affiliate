# Quản lý từng tập

Dùng [skill thao-my-episode](/Users/richard/.codex/skills/thao-my-episode/SKILL.md) để tạo `05_episodes/epNNN-ten-tap/`; nếu đã có script thì chỉ thêm file thiếu, không copy đè. Quy trình chính ở [AGENTS.md](../AGENTS.md); validator offline đã bỏ 09/12/2026.

- `script.md`: ý tưởng, thoại, diễn xuất và storyboard để review.
- `episode.yaml`: hồ sơ sản xuất duy nhất, schema v2; thứ tự `shots` là thứ tự cảnh. Revision nội dung độc lập với phiên bản schema.
- `input/prompts/<shot>-image.txt`: hướng dẫn sửa ảnh; `<shot>-motion.txt`: chỉ prompt video cần paste. Ghi chú/lịch sử nằm ngoài prompt video.
- `input/references/`: ảnh nguồn sửa cảnh, giữ basename gốc. Không đưa trực tiếp vào payload video.
- `input/frames/`: mỗi shot một frame cảnh đã duyệt, lưu riêng/hash trước khi sửa asset Flow tiếp; không thay bằng ảnh body hay tự dựng lại ảnh lịch sử bị thiếu.
- `generated/<shot>/takeNNN.mp4`: clip nguồn không ghi đè. Hồ sơ tập ghi mọi take, ID Flow và lý do loại; thiếu file local thì `file: null` cùng ghi chú trung thực.
- `edit/manifest.yaml`: chỉ take được chọn theo thứ tự dựng, trim nếu có, âm thanh, thời lượng khóa, lệnh dựng và QC; tham chiếu take trong hồ sơ tập.
- `delivery/`: master đạt QC, SRT riêng và báo cáo. Render tạm trong `edit/` trước khi giao.

Mọi đường dẫn tài sản trong hồ sơ tính từ thư mục tập, đi kèm SHA-256 byte file. Chưa có tài sản thì dùng null; draft được kiểm tra cấu trúc nhưng không được vượt cổng generation. Không đặt đường dẫn giả cho file chưa tải.

Khi đổi nội dung/prompt/frame sau gen, tăng revision, giữ tài sản nguồn và lịch sử take; không sửa hồ sơ đang dùng để gửi. Chỉ bấm một lần cho mỗi lượt được yêu cầu; nếu không rõ đã gửi chưa, đối chiếu Flow trước, không tự gửi lại. Không lưu session/cookie/password.

ep001 rev3 dùng mặt mới/body v003, chưa gen frame/clip mới; ID take rev2 được giữ, hai file clip local cũ không tìm thấy khi kiểm tra ngày 2026-11-15. Giọng còn chờ chọn preset. Tồn tại/hash file không chứng nhận hình, âm thanh hay khớp môi. Không tự đăng bài.

---

## Lineup — 20 tập (cập nhật 2026-11-19)

### Solo (giữ nguyên)

| Tập | Tên | Trạng thái |
|---|---|---|
| ep000-pilot1 | Pilot | Đã đăng |
| ep002-ly-do | Lý do | Draft |
| ep003-co-hoi-cuoi | Cơ hội cuối | Draft |
| ep009-gio-hang | Giỏ hàng | Draft |
| ep016-last-christmas | Last Christmas | Draft |
| ep017-bao-gio-lay-chong | Bao giờ lấy chồng | Draft |
| ep018-no-800-trieu | Nợ 800 Triệu | Đã lên lịch đăng 19:00 03/12/2026 (Facebook + TikTok) |
| ep019-don-hang-bi-an | Đơn Hàng Bí Ẩn | Đang gen (`sh010` dub xong chờ duyệt, `sh020` cắt 3s đã duyệt; chờ credit gen `sh030`, `sh050`) |
| ep020-em-co-ten-roi | Em Có Tên Rồi! | Review 03/12 duyệt, đã sửa 7 lỗi + lồng hết Báo bằng clone (mẫu sh050 ep019); đang làm 5 frame |
| ep021-ai-moi-la-chu-nhan | Ai Mới Là Chủ Nhà? | Draft (chốt tên **Báo**, Veo native cho Báo, chờ duyệt script + đồ tối) |

### Ngoài series

| Tập | Tên | Câu chốt | Trend |
|---|---|---|---|
| ep007-kham-benh | Khám Bệnh | "Không có thì khỏi cần." | Châm biếm bảo hiểm y tế |

### Series hẹn hò — Thảo My vs 13 chàng trai

| Tập | Chàng | Câu chốt | Trend |
|---|---|---|---|
| ep001-sap-toi | Anh "2 Phút" | "Cút." | Speed date |
| ep004-chia-bill | Anh Chia Bill | "Lập bảng Excel cho bữa ăn" | Chia bill first date |
| ep005-me-anh-bao | Anh "Mẹ Anh Bảo" | "Hẹn hò với anh, không phải với mẹ anh" | Mama's boy |
| ep006-ban-lam | Anh "Bận Lắm" | "Tổng thống cũng tweet hằng ngày" | Situationship |
| ep010-love-bombing | Anh Love Bombing | "Dội bom xong rút quân" | Love bombing → ghost |
| ep011-noi-xau-ex | Anh "Nói Xấu Ex" | "Bốn mối. Lần nào cũng lỗi người ta" | Toxic ex talk |
| ep012-flex | Anh "Flex" | "Đồng hồ limited mà chia bill cà phê" | Thùng rỗng kêu to |
| ep013-chi-biet-de-thuong | Anh Nam | "Ồ... thì... phối kiểu... dễ thương." | Chỉ biết khen "dễ thương" |
| ep014-day-doi | Anh "Dạy Đời" | "Em không cần thầy giáo" | Mansplaining |
| ep015-lo-het | Anh "Lo Hết" — **ĐÃ BỎ 07/12/2026** | Giữ hồ sơ lịch sử, không sản xuất | Richard chốt trong chat |
| ep041-gym | Anh Gym | "Em là người yêu hay là client?" | Gym bro date |

## Cập nhật số tập 05/12/2026

Richard chèn “Phí Giữ Bí Mật” vào ep023. Các mục lịch sử ghi số cũ giữ nguyên; số vận hành hiện tại:

| Tập | Tên | Trạng thái tại lần cập nhật |
|---|---|---|
| ep022-lau-quanh | Lau Quanh | Nháp kịch bản |
| ep023-phi-giu-bi-mat | Phí Giữ Bí Mật | Tạm chấp nhận ý tưởng, chỉ định slot; chờ đồ/frame |
| ep024-chi-noi-khong-lam | Chỉ Nói Không Làm | Giữ trạng thái script_approved, trước là ep023 |
| ep025-ngu-khong-ngay | Ngủ Không Ngáy | Giữ hồ sơ/duyệt hiện có, trước là ep024 |
| ep026-nguoi-mot-tay | Người Một Tay | Nháp r02, trước là ep025 |
| ep031-gym | Gym | Giữ hồ sơ hiện có, trước là ep030 |
| ep032-cuop-dep-trai | Cướp Đẹp Trai | Giữ hồ sơ/Flow hiện có, trước là ep031 |

Bốn bản tại ep022-lau-quanh/next-scripts.md vẫn chưa gán số. Không khôi phục các tập đã bị xóa. Chi tiết: [bảng đổi số](../00_docs/renumber-ep023-2026-12-05.json).

## Chèn ep024 — 05/12/2026 (ưu tiên hơn bảng đổi số phía trên)

| Số hiện tại | Tên | Số ngay trước lần chèn này |
|---|---|---|
| ep023 | Phí Giữ Bí Mật | Giữ nguyên |
| ep024 | Ai Bày? | Mới, kịch bản đã chấp nhận; chưa gen |
| ep025 | Chỉ Nói Không Làm | ep024 |
| ep026 | Ngủ Không Ngáy | ep025 |
| ep027 | Người Một Tay | ep026 |
| ep032 | Gym | ep031 |
| ep033 | Cướp Đẹp Trai | ep032 |

Xem [bảng ánh xạ lần chèn ep024](../00_docs/renumber-ep024-2026-12-05.json). Trạng thái duyệt/nguồn/take các tập dịch số giữ nguyên; chưa đổi tên project Flow thực tế.


## Lineup Báo ưu tiên — cập nhật tiếp 05/12/2026

Richard yêu cầu gán số cho loạt Báo và lùi các tập với các anh trai. Bảng này ưu tiên hơn các bảng số trước; slot đã xếp, kịch bản mới vẫn chờ duyệt.

| Tập | Tên | Trạng thái |
|---|---|---|
| [ep025-hang-moi](./ep025-hang-moi/script.md) | Hàng Mới | Nháp chờ duyệt |
| [ep026-ve-muon](./ep026-ve-muon/script.md) | Về Muộn | Nháp chờ duyệt |
| [ep027-nhan-chung](./ep027-nhan-chung/script.md) | Nhân Chứng | Nháp chờ duyệt |
| [ep028-tan-lam](./ep028-tan-lam/script.md) | Tan Làm | Nháp chờ duyệt |
| [ep029-nghe-chon-loc](./ep029-nghe-chon-loc/script.md) | Nghe Chọn Lọc | Nháp chờ duyệt |
| [ep030-di-dao](./ep030-di-dao/script.md) | Đi Dạo | Nháp chờ duyệt |
| [ep031-anh-tu-nhien](./ep031-anh-tu-nhien/script.md) | Ảnh Tự Nhiên | Nháp chờ duyệt |
| [ep032-ai-goi](./ep032-ai-goi/script.md) | Ai Gọi? | Nháp chờ duyệt |
| [ep033-choi-tron-tim](./ep033-choi-tron-tim/script.md) | Chơi Trốn Tìm | Nháp chờ duyệt |
| [ep034-doi-vai](./ep034-doi-vai/script.md) | Đổi Vai | Nháp chờ duyệt |
| [ep035-chi-noi-khong-lam](./ep035-chi-noi-khong-lam/script.md) | Trước là ep025-chi-noi-khong-lam | Giữ trạng thái duyệt hiện có |
| [ep037-nguoi-mot-tay](./ep037-nguoi-mot-tay/script.md) | Trước là ep027-nguoi-mot-tay | Giữ trạng thái duyệt hiện có |
| [ep043-cuop-dep-trai](./ep043-cuop-dep-trai/script.md) | Trước là ep033-cuop-dep-trai | Giữ trạng thái duyệt hiện có |
| [ep036-ngu-khong-ngay](./ep036-ngu-khong-ngay/script.md) | Trước là ep026-ngu-khong-ngay | Giữ trạng thái duyệt hiện có |
| [ep042-gym](./ep042-gym/script.md) | Trước là ep032-gym | Giữ trạng thái duyệt hiện có |

Giữ khoảng trống số cũ giữa các tập lùi; không khôi phục tập đã xóa. Ánh xạ và hash trước đổi số: `00_docs/renumber-bao-2026-12-05.json`. Tên project/asset Flow thực tế giữ nguyên.


## Phát triển kịch bản Báo r02 — 05/12/2026

Sau khi pull origin/main tới `1951393`, đã phát triển ep025–034 theo yêu cầu Richard: tăng đối đáp, thêm phản đòn của My và chốt hài; mục tiêu khoảng 41–49 giây/tập tùy bản. Cả 10 bản r02 là nháp chờ duyệt, giữ slot; r01 lưu trong prep/before-r02 từng tập. Chưa gen media.

## Xóa ep028 Tan Làm và dịch số — 09/12/2026 (ưu tiên hơn các bảng phía trên)

Richard xóa ep028-tan-lam (Tan Làm, r03 cùng ngày chưa duyệt) sau đó các tập sau dịch số lên 1 bằng `git mv`. Bảng vận hành hiện tại:

| Tập | Tên | Trạng thái | Ngay trước lần đổi này |
|---|---|---|---|
| [ep025-hang-moi](./ep025-hang-moi/script.md) | Hàng Mới | r02 đã duyệt 07/12 | Giữ nguyên |
| [ep026-ve-muon](./ep026-ve-muon/script.md) | Về Muộn | r03 đã duyệt 08/12 | Giữ nguyên |
| [ep027-nhan-chung](./ep027-nhan-chung/script.md) | Nhân Chứng | r04 đã duyệt 09/12; handoff Muse sẵn sàng | Giữ nguyên |
| [ep028-nghe-chon-loc](./ep028-nghe-chon-loc/script.md) | Bạn Vay Tiền | r08 đã duyệt 10/12; handoff Muse sẵn sàng | ep029 |
| [ep029-di-dao](./ep029-di-dao/script.md) | Con Nhà Người Ta | r07 đã duyệt 10/12; handoff Muse sẵn sàng | ep030 |
| [ep030-anh-tu-nhien](./ep030-anh-tu-nhien/script.md) | Thiệp Cưới | r06 đã duyệt 10/12; handoff Muse sẵn sàng | ep031 |
| [ep031-ai-goi](./ep031-ai-goi/script.md) | Ai Gọi? | Nháp chờ duyệt | ep032 |
| [ep032-choi-tron-tim](./ep032-choi-tron-tim/script.md) | Chơi Trốn Tìm | Nháp chờ duyệt | ep033 |
| [ep033-doi-vai](./ep033-doi-vai/script.md) | Đổi Vai | Nháp chờ duyệt | ep034 |
| [ep034-chi-noi-khong-lam](./ep034-chi-noi-khong-lam/script.md) | Chỉ Nói Không Làm | Giữ trạng thái script_approved | ep035 |
| [ep035-ngu-khong-ngay](./ep035-ngu-khong-ngay/script.md) | Ngủ Không Ngáy | Giữ trạng thái duyệt hiện có | ep036 |
| [ep036-nguoi-mot-tay](./ep036-nguoi-mot-tay/script.md) | Người Một Tay | Giữ trạng thái duyệt hiện có | ep037 |
| [ep041-gym](./ep041-gym/script.md) | Gym | Giữ hồ sơ hiện có | ep042 |
| [ep042-cuop-dep-trai](./ep042-cuop-dep-trai/script.md) | Cướp Đẹp Trai | Giữ hồ sơ/frames hiện có | ep043 |

ep028-tan-lam (Tan Làm) đã xóa toàn bộ thư mục; r01–r03 vẫn tra cứu được trong git lịch sử. Log lịch sử các mục đổi số cũ giữ nguyên. Ánh xạ chi tiết: `../00_docs/renumber-ep028-2026-12-09.json`. Tên project/asset Flow thực tế giữ nguyên.


## Chèn ep028 Báo Chấm Điểm Trai và dịch số — 11/12/2026 (ưu tiên hơn các bảng phía trên)

Đưa `test-bao-cham-diem` (master v7 đã duyệt, hẹn đăng 08:00 CN 13/12 ngay sau `ep027-nhan-chung`) vào slot chính thức `ep028-bao-cham-diem`; dịch các tập từ `ep028` cũ trở đi lùi 1 số bằng `git mv` và chuẩn hóa tên thư mục 3 tập talking-head (`ep029-ban-vay-tien`, `ep030-con-nha-nguoi-ta`, `ep031-thiep-cuoi`). Bảng vận hành hiện tại:

| Tập | Tên | Trạng thái | Ngay trước lần đổi này |
|---|---|---|---|
| [ep027-nhan-chung](./ep027-nhan-chung/script.md) | Nhân Chứng | Master v2 duyệt; hẹn đăng 19:00 T7 12/12 | Giữ nguyên |
| [ep028-bao-cham-diem](./ep028-bao-cham-diem/script.md) | Báo Chấm Điểm Trai | Master v7 duyệt; hẹn đăng 08:00 CN 13/12 | test-bao-cham-diem |
| [ep029-ban-vay-tien](./ep029-ban-vay-tien/script.md) | Bạn Vay Tiền | r09 đã duyệt 10/12; handoff Muse sẵn sàng | ep028-nghe-chon-loc |
| [ep030-con-nha-nguoi-ta](./ep030-con-nha-nguoi-ta/script.md) | Con Nhà Người Ta | r07 đã duyệt 10/12; handoff Muse sẵn sàng | ep029-di-dao |
| [ep031-thiep-cuoi](./ep031-thiep-cuoi/script.md) | Thiệp Cưới | r06 đã duyệt 10/12; handoff Muse sẵn sàng | ep030-anh-tu-nhien |
| [ep032-ai-goi](./ep032-ai-goi/script.md) | Ai Gọi? | Nháp chờ duyệt | ep031-ai-goi |
| [ep033-choi-tron-tim](./ep033-choi-tron-tim/script.md) | Chơi Trốn Tìm | Nháp chờ duyệt | ep032-choi-tron-tim |
| [ep034-doi-vai](./ep034-doi-vai/script.md) | Đổi Vai | Nháp chờ duyệt | ep033-doi-vai |
| [ep035-chi-noi-khong-lam](./ep035-chi-noi-khong-lam/script.md) | Chỉ Nói Không Làm | Giữ trạng thái script_approved | ep034-chi-noi-khong-lam |
| [ep036-ngu-khong-ngay](./ep036-ngu-khong-ngay/script.md) | Ngủ Không Ngáy | Giữ trạng thái duyệt hiện có | ep035-ngu-khong-ngay |
| [ep037-nguoi-mot-tay](./ep037-nguoi-mot-tay/script.md) | Người Một Tay | Giữ trạng thái duyệt hiện có | ep036-nguoi-mot-tay |
| [ep042-gym](./ep042-gym/script.md) | Gym | Giữ hồ sơ hiện có | ep041-gym |
| [ep043-cuop-dep-trai](./ep043-cuop-dep-trai/script.md) | Cướp Đẹp Trai | Giữ hồ sơ/frames hiện có | ep042-cuop-dep-trai |

Ánh xạ chi tiết: `../00_docs/renumber-ep028-2026-12-11.json`. Tên project/asset Flow thực tế và log lịch sử giữ nguyên.

## Nâng cấp mở đầu 2 giây, câu hỏi kết 2 vế & thay 4 tập Hybrid dẫn chuyện — 14/12/2026

Theo chốt của Richard ngày 14/12/2026: (1) xóa các bản kịch bản cũ trong `prep/`; (2) thay 4 tập `ep032`, `ep033`, `ep034`, `ep036` bằng 4 kịch bản Hybrid 7 shot — Thảo My (đồng phục váy SANJOLI đen `ep031` v2) dẫn chuyện đan xen 2 phân cảnh nhân vật nam trong `02_characters/` nói trực tiếp rồi cắt về My nhếch mép cười phản đòn; (3) làm lại mở đầu 2 giây đầu + câu hỏi kết cụ thể hai vế kiểu bài ảnh nhiều comment cho toàn bộ dải `ep032`–`ep043`:

| Tập | Chủ đề hiện hành | Format & Nhân vật | Trạng thái | Trước lần đổi tên 14/12 |
|---|---|---|---|---|
| [ep032-rua-bat-ra-mat](./ep032-rua-bat-ra-mat/script.md) | Ra Mắt Rửa Bốn Mâm (`r05`) | Hybrid 7 shot: My váy đen `ep031` + 2 cảnh **Khôi** (`02_characters/khoi`) | `ready_for_muse` — đã duyệt 14/12 | `ep032-ai-goi` |
| [ep033-hop-lop-chia-deu](./ep033-hop-lop-chia-deu/script.md) | Họp Lớp Chia Đều (`r04`) | Hybrid 7 shot: My váy đen `ep031` + 2 cảnh **Hùng** (`02_characters/hung`) | `ready_for_muse` — đã duyệt 14/12 | `ep033-choi-tron-tim` |
| [ep034-doi-qua-chia-tay](./ep034-doi-qua-chia-tay/script.md) | Chia Tay Đòi Quà Bảng Tính (`r05`) | Hybrid 7 shot: My váy đen `ep031` + 2 cảnh **Bằng** (`02_characters/bang`) | `ready_for_muse` — đã duyệt 14/12 | `ep034-doi-vai` |
| [ep035-chi-noi-khong-lam](./ep035-chi-noi-khong-lam/script.md) | Chỉ Nói Không Làm (`r03`, `aff-0002`) | Sitcom 6 shot (mở 2s + câu hỏi kết `sh060`) | `script_approved` (chờ dựng frame công viên) | Giữ nguyên |
| [ep036-thuong-tet-hai-tram](./ep036-thuong-tet-hai-tram/script.md) | Thưởng Tết Hai Trăm Nghìn (`r03`) | Hybrid 7 shot: My váy đen `ep031` + 2 cảnh **Phúc** (`02_characters/phuc`) | `ready_for_muse` — đã duyệt 14/12 | `ep036-ngu-khong-ngay` |
| [ep037-nguoi-mot-tay](./ep037-nguoi-mot-tay/script.md) | Người Một Tay (`r03`) | Sitcom 6 shot (mở 2s + câu hỏi kết `sh060`) | `draft` (đã đủ 12 prompt + vá ref Thảo) | Giữ nguyên |
| [ep042-gym](./ep042-gym/script.md) | Gym (`r04`) | Sitcom 5 shot (mở 2s + câu hỏi kết `sh050`) | `draft` (đã đủ 10 prompt + đồng bộ ref) | Giữ nguyên |
| [ep043-cuop-dep-trai](./ep043-cuop-dep-trai/script.md) | Cướp Đẹp Trai (`r03`, `aff-0003`) | Sitcom 6 shot (mở 2s + hộp câu hỏi kết 3s cuối) | `draft` (đã đủ 12 prompt; 6 frame v1 chờ sửa continuity/duyệt) | Giữ nguyên |

Ánh xạ đổi tên folder ngày 14/12: `../00_docs/rename-ep032-036-2026-12-14.json`.

## Cập nhật số tập 21/12/2026

Theo lệnh Richard, đánh số lại theo thứ tự lên sóng (ep043 lên 20/12 trước ep037 slot 22/12):

| Cũ | Mới | Ghi chú |
| --- | --- | --- |
| ep043-cuop-dep-trai | ep037-cuop-dep-trai | Đã lên sóng 19:00 20/12/2026 |
| ep037-nguoi-mot-tay | ep040-nguoi-mot-tay | Đẩy xuống sau ep038–ep039 (21/12/2026) |
| ep042-gym | ep041-gym | on_hold |
| ep029-chon-tinh-yeu | archive-ep029-chon-tinh-yeu | Trùng số cũ, lưu trữ |
| ep030-di-dao | archive-ep030-di-dao | Trùng số cũ, lưu trữ |
| ep031-cuop-dep-trai | archive-ep031-cuop-dep-trai | Bản cũ của Cướp Đẹp Trai, lưu trữ |

Các mục cập nhật số tập phía trên là lịch sử, giữ nguyên.

## Kịch bản mới & nháp gộp từ local (21/12/2026)

Cập nhật thứ tự 21/12/2026: đẩy Kỷ Lục Thức Khuya (`ep038`) và Trà Sữa 350k (`ep039`) lên trước Người Một Tay (`ep040`) và Gym (`ep041`), giữ nguyên `ep042`–`ep047`:

| Tập | Tên | Trạng thái | Ghi chú |
|---|---|---|---|
| [ep038-ky-luc-thuc-khuya](./ep038-ky-luc-thuc-khuya/script.md) | Kỷ Lục Thức Khuya (`r02`) | `script_approved` — đủ hồ sơ/prompt/manifest | Đẩy lên `ep038` (trước `ep040-nguoi-mot-tay`) |
| [ep039-tra-sua-350k-nuoc-loc](./ep039-tra-sua-350k-nuoc-loc/script.md) | Trà Sữa 350k, Nước Lọc 2k (`r02`) | `script_approved` | Đẩy lên `ep039` (trước `ep040-nguoi-mot-tay`) |
| [ep042-bao-cham-nguoi-yeu-cu](./ep042-bao-cham-nguoi-yeu-cu/script.md) | Báo Chấm Người Yêu Cũ (`r02`) | Nháp | Giữ nguyên |
| [ep043-giay-vay-cong-chung](./ep043-giay-vay-cong-chung/script.md) | Giấy Vay Công Chứng (`r02`) | Nháp | Giữ nguyên |
| [ep044-vay-500k-dam-cuoi-ex](./ep044-vay-500k-dam-cuoi-ex/script.md) | Váy 500k Đi Đám Cưới Ex (`r02`) | Nháp | Giữ nguyên |
| [ep045-ban-than-khi-chong](./ep045-ban-than-khi-chong/script.md) | Bạn Thân Kể Xấu Chồng Sắp Cưới (`r02`) | Nháp | Giữ nguyên |
| [ep046-no-may-giat-89k](./ep046-no-may-giat-89k/script.md) | Mượn Máy Giặt Đòi 89 Nghìn (`r02`) | Nháp | Giữ nguyên |
| [ep047-tang-lai-thuong-200k](./ep047-tang-lai-thuong-200k/script.md) | Tặng Lại Thưởng Tết 200 Nghìn (`r02`) | Nháp | Phụ thuộc ep036 lên sóng trước |
| [ep048-mung-cuoi-doi-them-300k](./ep048-mung-cuoi-doi-them-300k/script.md) | Mừng Cưới 500k, Đòi Thêm 300k (`r01`) | `script_approved` (27/12) | Đủ hồ sơ/prompt/manifest; chờ duyệt váy đen + 1 frame |
| [ep049-tra-phong-tru-coc-3-trieu](./ep049-tra-phong-tru-coc-3-trieu/script.md) | Trả Phòng Trọ Trừ Cọc 3 Triệu (`r01`) | `script_approved` (27/12) | Đủ hồ sơ/prompt/manifest; chờ duyệt áo dài Vân Linh + 1 frame |
| [ep050-nho-viec-5-phut-400k](./ep050-nho-viec-5-phut-400k/script.md) | Nhờ Việc 5 Phút, Hóa Đơn 400k (`r01`) | `script_approved` (27/12) | Đủ hồ sơ/prompt/manifest; chờ duyệt váy đen + 1 frame |
| [ep051-trong-chau-3-ngay](./ep051-trong-chau-3-ngay/script.md) | Trông Cháu 3 Ngày Bị Trách Vô Tâm (`r01`) | `script_approved` (27/12) | Đủ hồ sơ/prompt/manifest; chờ duyệt áo dài Vân Linh + 1 frame |
