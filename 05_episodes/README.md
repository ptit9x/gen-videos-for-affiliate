# Quản lý từng tập

Dùng [skill thao-my-episode](/Users/richard/.codex/skills/thao-my-episode/SKILL.md) để tạo `05_episodes/epNNN-ten-tap/`; nếu đã có script thì chỉ thêm file thiếu, không copy đè. Quy trình chính ở [AGENTS.md](../AGENTS.md), lệnh kiểm tra ở [validator](../06_automation/README.md).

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
| ep015-lo-het | Anh "Lo Hết" | "Anh lo hết — trừ việc hỏi em muốn gì?" | Ga-lăng toxic |
| ep032-gym | Anh Gym | "Em là người yêu hay là client?" | Gym bro date |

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
