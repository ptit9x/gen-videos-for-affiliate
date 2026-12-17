# Work log — ep037-nguoi-mot-tay

## 2026-11-22 15:24 — Richard gửi link reel Jason Chen Music, nhờ tải kịch bản

- Link: https://www.facebook.com/share/r/1A9w48ULfp/?mibextid=wwXIfr (reel id 4522897961284657).
- Trình duyệt mở được reel: Jason Chen Music (verified), caption "UNO Reverse: explain yourself", 1,8 triệu like / 28,9 nghìn comment / 48 nghìn share. Trình duyệt nghe chép 2 lượt + đối chiếu phụ đề cháy và caption tự động — **reel gốc toàn thoại tiếng Anh, không có thoại Việt**.
- Facebook không có nút tải, trình duyệt không tải được qua menu. Bee kéo trực tiếp URL `og:video` bằng curl: file 360×640, 74,79s, 2.363.050 byte, sha256 `86a3a57e80d8fa93a1d52db6c1102b42ce631a239348a7a0f3ceb6c7a2f3d051`, verify bằng ffprobe. Metadata `og:video` ghi 1080×1920 nhưng file về thực tế là 360×640 (bản SD).
- File gốc lưu tại `input/references/source-reel-jason-chen-uno-reverse.mp4`. Transcript gốc lưu dạng tóm tắt tại `input/references/source-transcript.md` (không chép nguyên văn toàn bộ thoại tiếng Anh).

## 2026-11-22 15:31 — Viết draft ep025, 6 shot × 8s = 48s

- Viết `script.md` draft: phỏng theo reel gốc, viết lại hoàn toàn giọng Bắc, 6 shot. Beat dọa dọn đồ của gốc đã cắt để giữ 48s (phương án thêm lại → 7 shot / 56s đã ghi trong script).
- `episode.yaml` draft: 6 shot, chưa prompt, chưa frame, `approved_for_generation: false` tất cả.
- Số tập: ep001–024 đều đã có tên nên tập mới là ep025 — slot trống tiếp theo.
- Chưa làm gì thêm: chưa duyệt kịch bản, chưa làm frame, chưa gen clip.

## 2026-11-22 15:34 — Richard sửa sh020: "shot2 phải là Anh tháo nhanh thế chứ"

- Bản draft đầu Bee viết nhầm vai: để Thảo (lúc đó là Nam) hỏi ngược My "Em tháo nhanh thế?". Richard sửa: sh020 PHẢI là My nói "Anh tháo nhanh thế chứ?" — người tháo vòng là Thảo, My mới là người cà khịa.
- Draft sửa toàn bộ theo: sh010 Thảo tháo vòng cho My (nhanh, hai tay); sh020 My cà khịa; sh030 Thảo lật ngược; sh040 My chối; sh050 Thảo gặng.

## 2026-11-22 15:35 — Richard đổi chàng trai: Nam → Thảo ep021

- Draft đầu đề xuất Nam ep008 (như ep023/ep024). Richard chọn "Đổi chàng trai khác" rồi gật "Dùng Thảo ep021".
- Thảo: tóc đen rối, râu nhẹ, sơ mi linen trắng mở cổ theo ảnh tạm ep021 (`thao-front-temp-v001.jpg`, sha `f9c75fe8…5f889`), CHƯA tạo nhân vật Flow. Trang phục ep025 giữ sơ mi linen trắng mở cổ theo ảnh ref, không lấy áo thun xám của reel gốc.
- Lưu ý: ep021 vẫn chưa duyệt kịch bản, nên nếu ep025 đi trước thì Thảo ra mắt khán giả ở ep025, không phải ep021.

## 2026-11-22 15:44 — Richard DUYỆT kịch bản, CHỐT Thảo ep021

- Richard gật widget "Duyệt, dùng Thảo ep021".
- Cập nhật hồ sơ: `script.md` trạng thái → kịch bản đã duyệt 22/11, chàng trai chốt Thảo ep021; `episode.yaml` editorial_status `draft` → `script_approved`; `wardrobe.md` cập nhật theo.
- Trang phục My (áo hai dây kem + vòng cổ mảnh) + bối cảnh phòng khách buổi tối lấy theo đề xuất trong draft đã duyệt — đổi được trước khi làm frame nếu Richard nói.
- Lưu hồ sơ vào repo: bước này ban đầu bị chặn kiểm tra an toàn (repo có thể chạy code khi xử lý), Bee đã hỏi lại; **16:17 Richard gật "Lưu vào repo luôn"** → lưu scope ep025, chạy validator, commit + push riêng như ep023/ep024.
- Bước tiếp theo: làm 6 frame (project Flow riêng `CNTM · EP025 · Người Một Tay`, 0 credit) — tạo nhân vật Thảo trước, rồi mới làm frame — chờ Richard gật làm frame, hoặc đổi đồ/location trước.

## 2026-12-01 — Cập nhật r02 (vá lỗ hổng logic Ghost, mài thoại mặn hơn)

- Giữ nguyên cấu trúc 6 shot, nhân vật Thảo ep021 + chó Ghost, nhưng sửa sh040 ("Làm gì có ai! Ở nhà toàn bị cắn đứt mất móc thôi.") và sh050 ("Cái gì cơ?! Thằng nào dám cắn vòng cổ của em?") để khớp logic chó cắn vòng cổ, tăng độ sốc hài. Rút sh030 từ 17 → 14 từ.
- Cập nhật `script.md`, `episode.yaml` (`revision: 2`, tạm về `editorial_status: draft` chờ Richard gật thoại mới), `edit/manifest.yaml`.

## 2026-12-01 — Đồng bộ tên chó Ghost → Báo

- Richard chốt tên chính thức của chó Golden Retriever là **Báo** tại `ep019-em-co-ten-roi`. Đã cập nhật `sh060` (`"Là Báo đó. Báo ơi, lại đây!"`) trong `script.md`, `episode.yaml` và `wardrobe.md` để khớp mạch với `ep018` và `ep019`.

## 05/12/2026 — đổi số theo yêu cầu Richard

- Chèn “Phí Giữ Bí Mật” vào ep023: `ep025-nguoi-mot-tay` → `ep026-nguoi-mot-tay`. Nội dung, revision, trạng thái duyệt, take và URL Flow giữ nguyên.
- Các mục nhật ký/nguồn và tên project Flow cũ giữ số tại thời điểm ghi; chưa đổi tên project trên UI.

## 05/12/2026 — chèn Ai Bày vào ep024

- Richard duyệt bản dài “Ai Bày?” và chỉ định ep024; `ep026-nguoi-mot-tay` → `ep027-nguoi-mot-tay`.
- Đã kiểm tra SHA-256 toàn bộ file trước/sau di chuyển, nguyên byte trước khi cập nhật ID/đường dẫn hồ sơ chữ. Giữ media, revision, trạng thái duyệt và Flow URL. Nhật ký cũ và tên project thực tế giữ nguyên.


## 05/12/2026 — Ưu tiên loạt Báo

Richard yêu cầu lùi các tập với các anh trai. Đổi slot ep027-nguoi-mot-tay → ep037-nguoi-mot-tay; giữ thoại, revision, trạng thái duyệt, nguồn và project Flow thực tế. Không gen hoặc đăng bài.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep037-nguoi-mot-tay → ep036-nguoi-mot-tay bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep036-nguoi-mot-tay → ep037-nguoi-mot-tay

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R03: mở đầu 2 giây + câu hỏi kết 2 vế + vá đường dẫn ref Thảo & lập 12 prompt

Lưu bản `r02` vào `prep/before-r03/`. Cập nhật theo lệnh Richard 14/12: (1) gộp mở màn vào thẳng xung đột 2 giây đầu ở `sh010` ("Mới chạm hai giây đã tháo xong vòng cổ, anh tháo cho mấy chục cô rồi hả?"), vừa vào thẳng kịch tính vừa tránh lỗi tay Veo tháo móc nhỏ; (2) đổi `sh050` sang Báo ngồi sẵn cạnh sofa thay vì chạy vào khung 2 người; (3) dành `sh060` cho câu hỏi kết 2 vế kiểu bài ảnh ("Người yêu tháo vòng cổ quá điêu luyện — bạn khen khéo tay hay tra hỏi tới cùng?"); (4) copy `thao-front-temp-v001.jpg` từ `ep018-no-800-trieu` cùng mặt/body My + Báo vào `input/references/`, lập đủ 12 prompt và đồng bộ `episode.yaml` (rev 3), `wardrobe.md` (`ep037`).

## 17/12/2026 — R04: chỉnh nhịp theo số liệu kênh 17/12

Phân tích board sức khoẻ kênh 17/12 (`07_analytics/channel-health-board-2026-12-17.json`) cho thấy retention là nút thắt (xem TB TikTok 1,58–4,54s, completion 0–6,3%). Theo lệnh Richard "update kịch bản": (1) rút mục tiêu dựng về ~28–35s (ep036: 37–40s → 33–35s; ep037: 34–38s → 32–34s; ep043: 34–38s → 32–35s), cập nhật nhịp từng shot trong storyboard; (2) thêm yêu cầu chữ lớn trên màn hình từ frame đầu — title pill hiện ngay giây 0 làm payoff teaser ≤5s; (3) chuyển mồi comment chính sang comment ghim đặt NGAY KHI ĐĂNG (câu hỏi chọn phe) + trả lời mọi comment trong giờ đầu, vì đa số người xem không tới hộp chữ cuối. Thoại và shot giữ nguyên bản duyệt r03 14/12; `episode.yaml` + `edit/manifest.yaml` lên rev 4 (r04). Frame chưa gen, chưa duyệt frame mới.

Richard DUYỆT r04 trong chat 17/12/2026 ("duyệt"). Kịch bản chốt, chuyển sang bước dựng/trình frame (luật 26/11: trình frame duyệt trước khi gen clip). ep037 + ep043: editorial_status draft → script_approved trong episode.yaml và production-tracker.csv; ep036 đã là script_approved từ trước.

## 17/12/2026 — R05: nâng độ "bậy" thoại theo lệnh Richard

Richard chốt hướng content bậy/gây tranh cãi hơn ("có" trong chat 17/12, sau khi duyệt r04). Thay đổi: xem script.md revision note của r05 (ep036: sh060 mỉa xoáy ngược 'người một nhà'; ep037: sh040 đỉnh ghen vô lý đòi 'gặp phụ huynh'; ep043: CHỐT twist phũ sh060 đã ghi sẵn từ r03 — 22 từ, ngoại lệ có kiểm; frame sh060 v1 chìa tay trống không còn khớp, buộc dựng lại Nano Banana kèm đợt sửa continuity). episode.yaml + manifest lên rev 5; prompt sh040/sh060-motion tương ứng cập nhật + SHA-256. editorial_status giữ script_approved.
