# Work log — ep040-gym

## 2026-11-18 — Draft Gym r02, chưa duyệt

- Script r02: đối thoại trực tiếp Thảo My ↔ Tuấn (Gym bro date), 4 shot × 8s = 32s. Ảnh tạo hình Tuấn đã duyệt trong bộ casting-2026-11-18 ("ok ổn").
- Trạng thái: draft chờ review, chưa duyệt gen. Trang phục theo tập chưa chốt, location quán ăn/nhà hàng chưa duyệt.

## 2026-11-25 16:37 — Đổi số ep013 → ep030 + rebuild yaml (phát hiện yaml lệch)

- Richard chốt: 'Chỉ Biết Dễ Thương' (lúc đó là ep030) làm sớm hơn, đổi thành ep013; Gym lùi xuống ep030.
- Khi kiểm kê để đổi số mới phát hiện `episode.yaml` + 8 prompt trong thư mục vẫn thuộc tập "Đêm Noel" (mồ côi từ đợt đổi số 20/11, không còn tập nào dùng) — title, thoại, prompt đều là Noel, lệch hoàn toàn với script Gym r02.
- Xử lý (theo skill profile-check: rebuild toàn bộ khi lệch chạm 3 file trở lên):
  - `git mv` thư mục ep013-gym → ep030-gym.
  - Rebuild `episode.yaml` theo đúng script Gym r02: episode_id ep030, title Gym, 4 shot với đúng thoại r02, prompt null, image_sources mặt + body (sha đã verify bằng shasum).
  - `edit/manifest.yaml`: episode_id ep013 → ep030.
  - 8 prompt Noel cũ chuyển nguyên vào `prep/noel-stale-2026-11-20/` + README giải thích, không xóa.
  - `script.md`: header ep013 → ep030; số tiếng sh020 sửa 12 → 13 (đếm lại tay); thêm ghi chú đổi số vào mục Lịch sử.
  - `prep/before-dialogue-r02/script.md` (bản r01): header ghi rõ lúc viết là ep013.
  - File casting Tuấn (`02_characters/casting-2026-11-18.*`, `02_characters/tuan/*`): episode ep013 → ep030. Tracker + README tập cập nhật theo (xem commit đổi số).
- Validator chạy sau rebuild — xem entry dưới.
- Trạng thái sau đổi số: vẫn draft, chưa duyệt, chưa làm frame, chưa gen clip. Không có gì khác thay đổi về nội dung Gym.

## 2026-11-25 — Profile check sau đổi số (theo skill sitcom_episode_profile_check)

- Đối chiếu script r02 ↔ episode.yaml rebuild: 4/4 thoại khớp từng chữ, số tiếng 13/13/15/13 (trong ngân sách 8s), validator đạt (exit 0; chỉ note thiếu frame 4/4 shot + voice pending — đúng trạng thái draft).
- Cờ vàng (có từ draft r02 gốc 18/11, KHÔNG tự sửa thoại vì draft chưa duyệt): sh010 2 câu, sh020 3 câu, sh030 2 câu — vi phạm luật 1 shot = 1 câu. Khi nào Richard duyệt/review lại kịch bản Gym thì đề xuất tách/cắt ở bước đó; hiện tại giữ nguyên thoại r02.
- Manifest vẫn là placeholder (voice pending) — tới bước edit mới rebuild theo plan giọng trong script (My native-nếu-Bắc không thì clone ThaoMy, Tuấn giọng nam miền Bắc, không lồng ThaoMy vào Tuấn).

## 2026-12-01 — Cập nhật r03 (1 câu/shot, thoại mặn hơn)

- Sửa cờ vàng r02: gộp mỗi shot đúng 1 câu trọn ý; tăng độ vô lý PT ("bốn lòng trắng trứng, không gia vị", "chạy bù một tiếng") và đổi câu chốt "client" thành "Thôi anh gửi số tài khoản đi, em chuyển tiền buổi PT rồi về ăn phở!".
- Cập nhật `script.md`, `episode.yaml` (`revision: 2`), `edit/manifest.yaml`.

## 05/12/2026 — đổi số theo yêu cầu Richard

- Chèn “Phí Giữ Bí Mật” vào ep023: `ep030-gym` → `ep031-gym`. Nội dung, revision, trạng thái duyệt, take và URL Flow giữ nguyên.
- Các mục nhật ký/nguồn và tên project Flow cũ giữ số tại thời điểm ghi; chưa đổi tên project trên UI.

## 05/12/2026 — chèn Ai Bày vào ep024

- Richard duyệt bản dài “Ai Bày?” và chỉ định ep024; `ep031-gym` → `ep032-gym`.
- Đã kiểm tra SHA-256 toàn bộ file trước/sau di chuyển, nguyên byte trước khi cập nhật ID/đường dẫn hồ sơ chữ. Giữ media, revision, trạng thái duyệt và Flow URL. Nhật ký cũ và tên project thực tế giữ nguyên.


## 05/12/2026 — Ưu tiên loạt Báo

Richard yêu cầu lùi các tập với các anh trai. Đổi slot ep032-gym → ep042-gym; giữ thoại, revision, trạng thái duyệt, nguồn và project Flow thực tế. Không gen hoặc đăng bài.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep042-gym → ep041-gym bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep041-gym → ep042-gym

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R04: mở đầu 2 giây + câu hỏi kết 2 vế + đồng bộ ref/prompt/wardrobe

Lưu bản `r03` vào `prep/before-r04/`. Theo lệnh Richard 14/12: (1) đẩy xung đột thẳng vào 2 giây đầu `sh010` ("Đi hẹn hò anh gọi sẵn ức gà luộc rồi, bụng em ăn phở sao siết được dáng."); (2) đổi "buổi PT" → "buổi tập" ở `sh040` để tránh lỗi phát âm từ viết tắt tiếng Anh; (3) thêm `sh050` câu hỏi kết 2 vế kiểu bài ảnh ("Đi hẹn hò bị cấm ăn món mình thích — bạn chiều theo hay về đi ăn phở?"); (4) copy ref Tuấn và trang phục `couple-08-side.jpg` vào `input/references/`, lập đủ 10 prompt, nâng `episode.yaml` & `edit/manifest.yaml` lên `revision: 4` và sửa tiêu đề `wardrobe.md` sang `ep042`.

## 17/12/2026 — R05: sửa thoại sh040 cho khớp bối cảnh

Review kịch bản 17/12 phát hiện sh040 "chuyển tiền buổi tập" hụt logic (kịch bản chưa thiết lập buổi tập trả tiền). Theo lệnh Richard "sửa thoại cho hợp lý": đổi thoại sh040 thành "Thôi anh ăn ức gà một mình đi, em gọi thêm bát phở rồi tính tiền cả bàn!" (17 từ), hành động đổi thành giơ tay gọi phục vụ; cập nhật `script.md`, `episode.yaml` (revision 5, r05), `edit/manifest.yaml` (revision 5), prompt `sh040-image.txt` + `sh040-motion.txt` và SHA-256 tương ứng. Chưa gen, chưa duyệt frame.

## 2026-12-21 — Đổi số ep042 → ep038 (đánh số lại toàn dãy)

- Pull origin/main (ac06dd5) đã cập nhật; dồn dãy liền số: ep042→ep038, ep043→ep039, ep044→ep040 … ep049→ep045. Mapping: `00_docs/renumber-ep044-2026-12-21.json`.
- Chỉ đổi tên thư mục + tham chiếu hồ sơ (script, episode.yaml, wardrobe, manifest); frame, prompt, log lịch sử giữ nguyên số cũ.

## 2026-12-21 — Đổi số ep038 → ep040 (dịch +2 nhường slot cho 2 kịch bản mới)

- Richard yêu cầu 2 kịch bản mới (Thức Khuya, Trà Sữa) nhận ep038/ep039, các tập sau lùi lại: ep038→ep040, ep039→ep041 … ep045→ep047. Mapping: `00_docs/renumber-ep038-2026-12-21.json`.
- Kịch bản r05 đã duyệt giữ nguyên nội dung, chỉ cập nhật tham chiếu số tập; frame, prompt, log lịch sử giữ nguyên số cũ.
