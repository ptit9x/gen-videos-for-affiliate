# Work log — ep043-cuop-dep-trai

## 2026-11-25 20:27 — Richard gửi link Facebook, "update kịch bản ... thêm kịch bản này"

- Link: https://www.facebook.com/share/r/1Ctg73UQ9Q/?mibextid=wwXIfr → reel https://www.facebook.com/reel/1655734339670095 (Táo Đen Shop, verified, caption "POV: Bị cướp nhưng cướp đẹp trai cao 1m8 😭", ~53s ước chừng, 13,6K reactions / 101 comment / 97 share lúc xem 25/11).
- Facebook connector chưa kết nối nên không decode được bằng facebook-cli (lỗi "not connected"); mở bằng trình duyệt cloud, không cần đăng nhập, không post/like/comment/share/download gì. Tóm tắt nguồn lưu tại `input/references/source-facebook.md`.
- Transcript gốc KHÔNG chắc từng chữ: reel không có phụ đề, thoại nhanh + chồng lấn + ồn đường phố, trình duyệt nghe lại nhiều lần vẫn đánh dấu nhiều câu "wording uncertain" (nhất là đoạn giữa đưa đồ). Draft không chép nguyên văn — chỉ giữ cấu trúc + ý thoại, viết lại hoàn toàn sang giọng Bắc.

## 2026-11-25 20:35 — Viết draft ep031, 6 shot × 8s = 48s

- Viết `script.md` draft: chuyển thể cấu trúc gốc (hỏi lịch sự → có người yêu chưa → khen trai cao 1m8 → đưa điện thoại + chìa khóa xe → chốt "Còn em nữa, anh lấy em đi!"), giữ nguyên ý thoại gốc, viết lại theo giọng Bắc Thảo My.
- `episode.yaml` draft: 6 shot, chưa prompt, chưa frame, `approved_for_generation: false` tất cả, `editorial_status: draft`.
- `wardrobe.md` draft: My áo thun xanh nhạt ôm + chân váy sáng màu theo reel gốc, móng đỏ đậm (khác chuẩn móng tự nhiên — cần Richard chốt); đạo cụ túi hồng + iPhone + chìa khóa xe; location đường phố ban ngày là mới, chưa có master.
- `edit/manifest.yaml`: placeholder copy theo ep013 (chưa tới bước dựng) — tới bước edit sẽ rebuild theo plan giọng trong script (My native-nếu-Bắc không thì clone ThaoMy, cướp sh030 giữ native).
- Số tập: ep026–ep028 đã giữ cho 3 draft Ghost (script-only, chưa lưu repo); ep029, ep030 đã có trong repo nên tập mới là ep031.
- Chàng trai CHƯA CHỐT lúc draft: đề xuất A giữ POV không mặt (khuyến nghị — không cần khóa mặt nam mới, đúng góc reel gốc); phương án B dùng Nam ep008 làm cướp (lệch continuity, chỉ khi Richard muốn thấy mặt). Chờ Richard chọn.
- Chưa làm gì thêm: chưa duyệt kịch bản, chưa làm frame, chưa gen clip, chưa commit repo.

## 2026-11-25 20:38 — Richard DUYỆT kịch bản, CHỐT cướp POV không mặt

- Richard gật widget "Duyệt draft, giữ POV không mặt".
- Cập nhật hồ sơ: `script.md` trạng thái → kịch bản đã duyệt 25/11, chàng trai chốt POV không lộ mặt (phương án B dùng Nam ep008 đã bỏ); `episode.yaml` editorial_status `draft` → `script_approved`; `wardrobe.md` cập nhật theo (không cần mặt/trang phục nam).
- Trang phục My (áo thun xanh nhạt + chân váy sáng, móng đỏ đậm theo reel gốc) + bối cảnh đường phố lấy theo đề xuất trong draft đã duyệt — đổi được trước khi làm frame nếu Richard nói.
- Đối chiếu script ↔ episode.yaml (profile check): 6 shot, thoại khớp từng chữ, số tiếng đếm tay 14/6/1/13/14/7, mỗi shot đúng 1 câu, đều trong ngân sách 8s. Không có prompt ảnh/motion hay manifest âm thanh để đối chiếu (chưa tới bước đó). Validator đạt (exit 0; chỉ note thiếu frame 6/6 shot + voice pending — đúng trạng thái draft đã duyệt, như ep013/ep029).
- Lưu hồ sơ vào repo: commit riêng scope ep031, chạy validator trước, push lên main.
- Bước tiếp theo: làm 6 frame (project Flow riêng `CNTM · EP031 · Cướp Đẹp Trai`, 0 credit) — cần ảnh nền đường phố ban ngày đồng bộ 6 shot (location mới, chưa có master) + tay cướp POV vào khung từ mép/trên cao. CHỜ Richard gật làm frame — không tự gen, vì ep012 master r05 vẫn đang làm dở ở chat khác và quy tắc không chạy 2 task Flow song song.

## 2026-11-25 20:39 — Richard thêm 2 điểm sau khi duyệt: ốp iPhone + áo dài

- "còn điểm nữa là ốp iphone như mọi khi nhé, sản phẩm ấy" → điện thoại My là iPhone trong ốp lưng trong suốt MagSafe Slimcase aff-0003 (https://s.shopee.vn/AKcGpsTOV8, active, đích đã xác minh 19/11) như ep006/ep009. Ảnh sản phẩm 02 đã copy vào `input/references/slimcase-phone-ref.jpg` (sha `e492d33a…`, byte-identical với `04_products/prd-0003/`, đúng ảnh ep009 đã dùng). Khi làm frame: dùng ảnh này làm ref ốp + ghi dòng ốp Slimcase vào image prompt từng shot như ep009. Link ốp gắn bằng comment Page sau khi đăng (mẫu ep009 plc-0011), không vào mô tả.
- "áo dài nữa" → My mặc áo dài thay áo thun + chân váy của reel gốc. Tao chọn **Vân Linh xanh nhạt** (đã dùng ep008/ep011, có sẵn trong Flow project ep008 asset `9a824890`, lấy lại qua picker — không upload mới) vì đó là áo dài đã chứng minh trong Flow; Mai Linh đỏ đô (aff-0007, ep012) và Thanh Nghi hồng đậm là phương án đổi, đã ghi trong wardrobe.md để Richard đổi trước khi làm frame nếu muốn. Ảnh ref đã copy vào `input/references/aodai-van-linh-xoa-v3.jpg` (sha `2f71722d…`, đúng file ep008). Lưu ý: tay trái ảnh này cầm vật vàng — frame phải để tay trống.
- Cập nhật: `script.md` (trạng thái + trang phục My + đạo cụ + affiliate), `wardrobe.md` (áo dài Vân Linh + ốp Slimcase + cách gắn aff-0003). Thoại 6 shot KHÔNG đổi nên không cần duyệt lại thoại; đối chiếu lại script ↔ episode.yaml vẫn khớp (validator chạy lại trước commit).
- Commit lần này gộp cả duyệt draft 20:38 + 2 điểm thêm 20:39 (chưa commit riêng lúc duyệt vì 2 tin nhắn tới liền nhau) — xem commit message.

## 2026-11-25 20:42 — Richard "ok" = chốt móng đỏ đậm + gật làm frame

- Bee hỏi "móng đỏ đậm hay về tự nhiên?" + "bước tiếp theo là làm 6 frame, đang chờ mày gật"; Richard đáp "ok" → hiểu là: giữ móng đỏ đậm theo draft + bắt đầu làm 6 frame.
- Cập nhật: móng đỏ đậm CHỐT trong `script.md` + `wardrobe.md`.
- Kiểm tra trước khi giao frame: không có task Flow nào khác đang chạy (browser windows chỉ còn task Facebook reel đã completed) — ep012 ở chat khác đang làm master r05 local (dub + dựng), không phải task Flow, nên không vi phạm quy tắc không chạy 2 task Flow song song.
- Giao trình duyệt làm 6 frame (project Flow riêng `CNTM · EP031 · Cướp Đẹp Trai`, sửa ảnh Nano Banana 0 credit): mặt lấy lại ThaoMy002 qua picker (project EP003), áo dài Vân Linh xanh nhạt lấy lại qua picker từ project ep008 (asset `9a824890`), ốp Slimcase + mặt chuẩn local làm ref dự phòng, nền đường phố ban ngày đồng bộ 6 shot, tay cướp POV chỉ tay/cánh tay không mặt.

## 2026-11-25 20:45 — Task frame tạm dừng ở xác minh thiết bị Google

- Trình duyệt đăng nhập acc huynhdn.developer@gmail.com (email + mật khẩu đều được chấp nhận), Google hiện "Verify it's you" và gửi thông báo tới iPhone 13 Pro Max + iPhone 12 của Richard. Chưa tạo project, chưa làm frame nào.
- Cần Richard: mở thông báo Google trên iPhone, bấm "Yes", rồi bấm số **98** hiện trên trang đăng nhập. Xong báo tao để tao cho task chạy tiếp.

## 2026-11-25 21:23 — 6 frame v1 XONG, Bee QC đạt, chờ Richard duyệt frame

- Project Flow: `CNTM · EP031 · Cướp Đẹp Trai` — https://flow.google.com/project/77341ed7-c79a-47de-9d3d-7d29c311c25a (acc huynhdn Pro). Đăng nhập xong sau khi Richard xác minh iPhone (Yes + số 98). 0 credit video, chỉ sửa ảnh Nano Banana 2.1, mỗi frame 1 edit trực tiếp từ master, không nối tiếp.
- Tái dùng qua picker, không upload mới: mặt ThaoMy002 (character_id `801850a3-2913-47e0-8fba-6fadef05f045`, project EP003); áo dài Vân Linh từ project ep008 (asset `9a824890`). Ốp Slimcase upload 1 lần làm asset project, chỉ dùng cho sh050.
- Map take theo artifact ID (f1–f6) + Flow asset ID, kiểm chứng file trên disk bằng find + ffprobe (768×1376, đúng 9:16), không tin toast:

| Shot | Frame local | sha256 (đầu) | Flow asset ID |
|---|---|---|---|
| sh010 | sh010-frame-v1.jpg (PNG→JPG) | 7edc1df3… | 8f7d583a-20a3-4529-83c3-ab9ba2941ab0 |
| sh020 | sh020-frame-v1.jpg (PNG→JPG) | 9aa2e0d4… | ed060d72-4434-4971-9f46-114c87de1328 |
| sh030 | sh030-frame-v1.jpg (PNG→JPG) | 4b45541a… | 5f7273b6-ae30-4c12-b2a6-57bd94cbdc9b |
| sh040 | sh040-frame-v1.jpg | c191b2c7… | a48d6db5-106e-4d2f-bd21-fdc3e898b17c |
| sh050 | sh050-frame-v1.jpg | 5a046ee2… | 9ed9d4de-a798-46c0-8efb-d36840a4aa24 |
| sh060 | sh060-frame-v1.jpg | 5763b3f9… | 97b9f72f-52cc-4aaa-a5b8-d7c1ea1ed171 |

- Bee QC tự soi cả 6 ảnh, ĐẠT: mặt khớp master, áo dài Vân Linh xanh nhạt hoa chìm, túi hồng 1 cái, móng đỏ đậm, son đỏ, tay cướp chỉ tay/cánh tay không mặt (sh010 tay áo đen, sh030/sh060 tay trần từ trên cao, sh050 tay áo xám), phố HN ban ngày (cây, xe máy đậu, ô tô trắng, cửa hàng) đồng bộ. sh050 tốt nhất: vòng MagSafe trắng + 3 camera thấy rõ, chìa khóa xe treo ở túi hồng.
- Nits đã ghi (không chặn duyệt, Richard quyết): (1) sao Gemini nhỏ góc phải dưới mọi frame (như ep011); (2) nốt ruồi cằm trái nhỏ, không thấy rõ mọi frame (thấy mờ ở sh010); (3) sh040 có bóng người mờ xa gần cửa hàng, không thấy mặt; (4) ốp sh050 đọc hơi tối (màu máy) nhưng vòng MagSafe rõ; (5) góc phố hơi khác nhau giữa các shot (không có background master khóa cứng) nhưng cùng đoạn phố, cùng đạo cụ.
- Sự cố giữa chừng: sh050 Flow chặn 2 lần "unusual activity" (không tính phí); reload + chờ 5 phút thì hết, gen lại được. Bot-challenge agent test thêm 2 ảnh sh060 dự phòng (asset `89a88b67…`, `784d21f7…`) + 1 ảnh phone nữa trong project — KHÔNG dùng, không tải về, không ghi vào hồ sơ.
- `episode.yaml`: flow_project đã ghi, 6 shot `first_frame` + sha + `flow_image_asset_id`, `frame_status: pending_review`. Validator đạt (exit 0; chỉ note voice pending — đúng trạng thái).
- CHỜ: Richard duyệt 6 frame → gen 6 clip Veo 3.1 Lite (60 credit).

## 2026-12-01 — Cập nhật r02 (tinh chỉnh sh040 cho duyên và khớp frame, giữ nguyên 6 frame v1)

- Sửa sh040 từ "Con gái ai cũng thích trai cao một mét tám, đúng không anh?" (nói chung chung hơi sượng) → "Đẹp trai cao mét tám thế này mà đi cướp, phí của giời anh ạ!" (15 từ, khớp 100% ảnh `sh040-frame-v1.jpg` My ngước nhìn lên mỉm cười).
- Giữ nguyên 5 shot còn lại, giữ nguyên `flow_project` và 6 `first_frame` đã tạo 25/11. Cập nhật `episode.yaml` (`revision: 2`, tạm về `editorial_status: draft` chờ Richard gật sh040 mới + duyệt 6 frame) và `edit/manifest.yaml`.

## 05/12/2026 — đổi số theo yêu cầu Richard

- Chèn “Phí Giữ Bí Mật” vào ep023: `ep031-cuop-dep-trai` → `ep032-cuop-dep-trai`. Nội dung, revision, trạng thái duyệt, take và URL Flow giữ nguyên.
- Các mục nhật ký/nguồn và tên project Flow cũ giữ số tại thời điểm ghi; chưa đổi tên project trên UI.

## 05/12/2026 — chèn Ai Bày vào ep024

- Richard duyệt bản dài “Ai Bày?” và chỉ định ep024; `ep032-cuop-dep-trai` → `ep033-cuop-dep-trai`.
- Đã kiểm tra SHA-256 toàn bộ file trước/sau di chuyển, nguyên byte trước khi cập nhật ID/đường dẫn hồ sơ chữ. Giữ media, revision, trạng thái duyệt và Flow URL. Nhật ký cũ và tên project thực tế giữ nguyên.


## 05/12/2026 — Ưu tiên loạt Báo

Richard yêu cầu lùi các tập với các anh trai. Đổi slot ep033-cuop-dep-trai → ep043-cuop-dep-trai; giữ thoại, revision, trạng thái duyệt, nguồn và project Flow thực tế. Không gen hoặc đăng bài.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep043-cuop-dep-trai → ep042-cuop-dep-trai bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep042-cuop-dep-trai → ep043-cuop-dep-trai

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R03: mở đầu 2 giây + hộp câu hỏi kết 2 vế + bổ sung 12 prompt & báo cáo QC 6 frame v1

Lưu bản `r02` vào `prep/before-r03/`. Theo lệnh Richard 14/12: (1) rút mở đầu `sh010` vào thẳng xung đột trong 2 giây đầu ("Khoan giật túi đã anh cướp, cho em hỏi nhanh một câu được không?"); (2) thêm hộp câu hỏi kết 2 vế kiểu bài ảnh trên 3s frame đóng băng cuối `sh060` ("Gặp tên cướp đẹp trai cao mét tám — bạn hô hoán chạy ngay hay đứng lại xin số?") để không lệch hướng nhìn ngước lên tay cướp của `sh060`; (3) giữ nguyên byte 6 file `input/frames/sh010..sh060-frame-v1.jpg`, ghi rõ 3 lỗi continuity (4 kiểu tay áo cướp, túi hồng nhảy kiểu ở `sh050`, biển chữ giả ở `sh040`/`sh060`) và lập sẵn 12 prompt đã khóa continuity trong `input/prompts/`; (4) cập nhật `episode.yaml` (rev 3) và tiêu đề `wardrobe.md` sang `ep043`.

## 17/12/2026 — R04: chỉnh nhịp theo số liệu kênh 17/12

Phân tích board sức khoẻ kênh 17/12 (`07_analytics/channel-health-board-2026-12-17.json`) cho thấy retention là nút thắt (xem TB TikTok 1,58–4,54s, completion 0–6,3%). Theo lệnh Richard "update kịch bản": (1) rút mục tiêu dựng về ~28–35s (ep036: 37–40s → 33–35s; ep037: 34–38s → 32–34s; ep043: 34–38s → 32–35s), cập nhật nhịp từng shot trong storyboard; (2) thêm yêu cầu chữ lớn trên màn hình từ frame đầu — title pill hiện ngay giây 0 làm payoff teaser ≤5s; (3) chuyển mồi comment chính sang comment ghim đặt NGAY KHI ĐĂNG (câu hỏi chọn phe) + trả lời mọi comment trong giờ đầu, vì đa số người xem không tới hộp chữ cuối. Thoại và shot giữ nguyên bản duyệt r03 14/12; `episode.yaml` + `edit/manifest.yaml` lên rev 4 (r04). Frame chưa gen, chưa duyệt frame mới.

Richard DUYỆT r04 trong chat 17/12/2026 ("duyệt"). Kịch bản chốt, chuyển sang bước dựng/trình frame (luật 26/11: trình frame duyệt trước khi gen clip). ep037 + ep043: editorial_status draft → script_approved trong episode.yaml và production-tracker.csv; ep036 đã là script_approved từ trước.

## 17/12/2026 — R05: nâng độ "bậy" thoại theo lệnh Richard

Richard chốt hướng content bậy/gây tranh cãi hơn ("có" trong chat 17/12, sau khi duyệt r04). Thay đổi: xem script.md revision note của r05 (ep036: sh060 mỉa xoáy ngược 'người một nhà'; ep037: sh040 đỉnh ghen vô lý đòi 'gặp phụ huynh'; ep043: CHỐT twist phũ sh060 đã ghi sẵn từ r03 — 22 từ, ngoại lệ có kiểm; frame sh060 v1 chìa tay trống không còn khớp, buộc dựng lại Nano Banana kèm đợt sửa continuity). episode.yaml + manifest lên rev 5; prompt sh040/sh060-motion tương ứng cập nhật + SHA-256. editorial_status giữ script_approved.

## 19/12/2026 — R06: Richard chốt gói review, chuẩn bị dựng lại frame

Review hằng ngày 06:30 19/12 verdict CẦN SỬA TRƯỚC KHI GEN CLIP; Richard chốt gói mặc định trong chat review ("Chốt" 11:02). Đã sửa hồ sơ, chưa gen frame/clip, chưa commit:

- Thoại `sh060` rút 22→19 từ: "Cao mét tám đi giật túi lẻ thảo nào ế, cầm hai chục ăn sáng rồi đi xin việc!" — cập nhật `script.md` + `episode.yaml` + motion prompt `sh060` nguyên văn; tổng thoại 69 từ, target dựng 36s khớp `episode.yaml`.
- Dựng lại cả 6 frame cận vừa đùi/hông lên (Nano Banana 0 credit), trình duyệt mặt từng frame rồi mới gen clip; frame `v1` không dùng nữa, file giữ nguyên làm lịch sử. `episode.yaml`: `first_frame: null`, `frame_status: missing_local`, `flow_image_asset_id: null` cả 6 shot chờ frame v2.
- Ngoại lệ ghi vào `script.md` + `edit/manifest.yaml`: miễn Báo (không có Báo, ngoại lệ luật gatekeeper 7/12); hộp câu hỏi hiện ngay khi dứt câu twist `sh060`, giữ qua đóng băng ~3s (ngoại lệ luật 16/12).
- Tài khoản milo, tạo project Flow mới `CNTM · EP043` khi dựng frame (`flow_project: null` chờ URL; bỏ project cũ huynhdn `77341ed7…`). Slot dự kiến 19:00 21/12 cả Facebook + TikTok. Affiliate `aff-0003` gắn comment Facebook ngay sau lên sóng + kiểm chứng, TikTok để sau.
- Sửa 12 prompt theo review: cả 6 image prompt bổ sung son đỏ + móng đỏ đậm + nốt ruồi cằm trái + tóc, khóa tay áo khoác đen + túi hồng quilted nhỏ đeo vai trái cùng một cỡ, nền phố xóa mờ mạnh không biển hiệu chữ, khung cận vừa đùi/hông lên; điện thoại iPhone ốp Slimcase cầm tay trái suốt `sh010`–`sh040`, `sh050` chìa ra; image prompt `sh060` thêm tờ hai chục kẹp giữa hai ngón tay; bàn tay áo khoác đen mép trên khung `sh020`/`sh040`; motion prompt nối 1 dòng duy nhất, `sh060` bổ sung "Camera tĩnh. Không nhạc nền." cuối dòng. Hash lại `episode.yaml` (revision 6, r06).
- Validator: repo đã bỏ validator 09/12 (commit `1fed3c8`, chỉ còn `.pyc` mồ côi thiếu schema); chạy bản `.pyc` còn lại với schema khôi phục từ git history vào `/tmp` (bổ sung 2 field `script_revision`/`script_note` theo convention hiện hành) — exit 0. Không commit/push theo lệnh Richard tự quản repo.
- Bước tiếp theo: browser task tạo project `CNTM · EP043` trên milo, dựng 6 frame v2 0 credit theo brief, trình Richard duyệt mặt; duyệt hết mới gen 6 clip Veo 3.1 Lite (60cr, kiểm panel credit milo lúc gen).

## 19/12/2026 — Frame v2 xong 6/6 trên milo, chờ Richard duyệt mặt

Browser task tạo project `CNTM · EP043` trên acc milo (https://flow.google.com/project/04fe9313-db98-4692-9e3e-ec3199c61897), dựng 6 frame v2 cận vừa Nano Banana 0 credit (mỗi shot 2 attempts, giữ bản tốt hơn), tải về `input/frames/sh010..sh060-frame-v2.png` (768×1376). Mặt/body lấy lại qua picker (ThaoMy002 + mặt v002 từ EP025, body v003 từ EP026), áo dài Vân Linh + ốp Slimcase upload vào project EP043. `episode.yaml`: `flow_project` = URL project, 6 shot `first_frame` trỏ frame v2 + SHA-256, `flow_image_asset_id` đã ghi, `frame_status: pending_review` — CHƯA duyệt mặt, chưa gen clip.

QC soi file tải về: không biển chữ giả cả 6; tay áo khoác đen đủ 6 shot; tờ hai chục rõ ở `sh060`; sao AI mờ góc dưới phải cả 6 (crop đáy lúc dựng master). Lỗi continuity còn lại: túi hồng `sh010`/`sh020` vai trái đúng chốt nhưng `sh030`–`sh060` nhảy sang vai phải; điện thoại đổi tay theo (`sh030` tay phải, `sh050` chìa tay phải, `sh020`/`sh040` cầm 2 tay); áo dài hoa văn thêu bạc `sh020`/`sh030`/`sh040` đậm hơn `sh010`/`sh050`/`sh060`. Đã trình Richard duyệt mặt + quyết giữ hay gen lại `sh030`–`sh060` (0 credit nhưng mặt đổi theo).

Panel milo: 30 credit khả dụng, refresh hằng ngày 19:13 — 6 clip cần 60cr, duyệt frame xong kiểm panel sau refresh rồi gen, thiếu thì chia đợt. Slot dự kiến 19:00 21/12 giữ nguyên.

## 19/12/2026 chiều — Richard duyệt cả 6 frame v2, gen clip sau refresh 19:13

Richard duyệt cả 6 frame v2 (chiều 19/12), kể cả lỗi continuity đã trình: túi hồng `sh030`–`sh060` vai phải, điện thoại đổi tay, áo dài hoa văn không đều — chấp nhận, không gen lại. `episode.yaml`: cả 6 shot `approved_for_generation: true`, `frame_status: approved`.

Gen clip hẹn sau refresh credit 19:13 tối nay trên milo (panel sáng nay 30 credit khả dụng, 6 clip Veo 3.1 Lite cần 60cr; kiểm panel sau refresh, thiếu thì chia đợt ưu tiên `sh060` trước). Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 chiều — Gen sớm sh060 take001 theo lệnh Richard

Richard lệnh gen `sh060` luôn lúc 17:29, không chờ refresh. Clip `sh060` take001 gen Frames-direct Veo 3.1 Lite trên milo project `CNTM · EP043`, 1 attempt, 10cr, panel milo 30→20cr. Asset `883b748f-47dc-49c2-a91b-5cc3b9968d53` (https://flow.google.com/project/04fe9313-db98-4692-9e3e-ec3199c61897/edit/883b748f-47dc-49c2-a91b-5cc3b9968d53), file `generated/sh060-take001.mp4` (720×1280, 24fps, 8.0s, bản tải 720p gốc không upscale), `episode.yaml` ghi take `pending_review`, voice `native` chờ Richard nghe.

QC Bee đo trên file tải về: aHash frame đầu vs frame duyệt 2/256; thoại whisper base 0–5,12s, nửa sau khớp "cầm hai chục ăn sáng rồi đi xin việc", nửa đầu whisper nghe méo — chờ tai Richard phán; đuôi ~2,9s cười/vẫy tay, cắt lúc dựng master; sao AI + chữ Veo góc dưới phải, crop đáy lúc dựng; audio nóng peak 1,30, chuẩn hoá lúc dựng; mặt tự kiểm nhất quán cả clip, chờ Richard duyệt mặt/giọng.

5 clip còn lại (`sh010`–`sh050`) hẹn gen ~19:25 tối nay sau refresh credit 19:13. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 18:00 — Richard duyệt clip sh060 take001, chốt lồng clone, gen tiếp

Richard duyệt clip `sh060` take001 lúc 18:00 19/12 và chốt **lồng giọng clone ThaoMy** cho `sh060` (không giữ giọng native), lồng lúc dựng master. `episode.yaml`: take001 `status: approved`, `voice: clone`.

Gen tiếp các clip còn lại theo lệnh Richard: `sh010` + `sh020` gen ngay bằng 20cr còn lại trên milo, `sh030`–`sh050` gen sau refresh credit 19:13 tối nay. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 18:00 — Gen xong sh010 + sh020 take001, panel milo về 0cr

Gen tiếp theo lệnh Richard: `sh010` + `sh020` take001 gen Frames-direct Veo 3.1 Lite trên milo project `CNTM · EP043`, mỗi clip 1 attempt 10cr, panel milo 20→0cr. `sh010` asset `abd73d5d-cb59-4ec8-9b33-1be4704fe3fa`, `sh020` asset `43be79db-6c65-46c2-928a-73f425c74fe4`; file `generated/sh010-take001.mp4` + `generated/sh020-take001.mp4` (720×1280, 24fps, 8.0s, bản tải 720p gốc không upscale), `episode.yaml` ghi take `pending_review`, voice `native` chờ Richard nghe.

QC Bee đo trên file tải về: `sh010` aHash frame đầu vs frame duyệt 2/256; thoại whisper 0–4,0s gần nguyên văn (whisper méo đầu câu) — chờ tai Richard; đuôi ~4s cúi mặt nhắm mắt, cắt lúc dựng master; mép phải cuối clip lộ thoáng một phần mặt cướp, trim/crop lúc dựng; audio nóng peak 1,42. `sh020` aHash 5/256; thoại whisper 0–2,0s "Anh có người yêu chưa?" (thiếu "ạ" theo whisper) — chờ tai Richard; đuôi ~6s dài, cắt mạnh lúc dựng; ốp điện thoại giữa clip ngả tím; audio nóng peak 1,38. Cả hai: sao AI + chữ Veo góc dưới phải crop đáy lúc dựng, mặt tự kiểm nhất quán, chờ Richard duyệt mặt/giọng.

`sh030`–`sh050` hẹn gen ~19:25 tối nay sau refresh credit 19:13. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 18:38 — Richard duyệt sh020 giữ giọng native; sh010 bị chê màu áo dài

Richard duyệt clip `sh020` take001 lúc 18:38 19/12 và chốt **giữ giọng native** (không lồng clone). `episode.yaml`: take001 `sh020` `status: approved`, `voice: native`.

Clip `sh010` take001 bị Richard chê **"màu áo dài ko giống"** — chưa duyệt, giữ `status: pending_review`, chờ quyết định sửa (gen lại frame/clip hay chỉnh màu lúc dựng master). Chưa gen lại gì.

`sh030`–`sh050` vẫn hẹn gen ~19:25 tối nay sau refresh credit 19:13. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 18:57 — Richard duyệt frame sh010 mới thêu bạc, gen clip tối nay

Frame `sh010` gen lại Nano Banana 0 credit trên milo project `CNTM · EP043` theo mẫu thêu bạc của frame `sh020`: asset `4bca8a6b-4da2-43d2-b03e-71610f867d01` (edit https://flow.google.com/project/04fe9313-db98-4692-9e3e-ec3199c61897/edit/4bca8a6b-4da2-43d2-b03e-71610f867d01), file `input/frames/sh010-frame-v3.png` (768×1376). Màu áo dài đo H210 L69 khớp `sh020` H205, hết lệch tông so với frame v2 áo trơn H189 bị Richard chê. Richard duyệt frame mới lúc 18:57 19/12, chốt gen clip `sh010` tối nay sau refresh credit 19:13 cùng đợt `sh030`–`sh050` (~19:25).

Lỗi frame v3 chấp nhận: điện thoại tay phải/tay giơ xin dừng tay trái (ngược frame cũ), mép phải lộ một phần mặt cướp, sao AI góc dưới phải crop đáy lúc dựng. `episode.yaml`: `sh010` `first_frame` trỏ frame v3 + sha256, `flow_image_asset_id` mới, `frame_status: approved`, `approved_for_generation: true`; take001 cũ (clip áo trơn) `status: rejected` vì bị thay do màu áo dài. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 tối — Gen sh030 + sh050 + sh010 take002 xong; sh040 fail audio 5/5, chờ Richard quyết

Sau refresh 19:13 panel milo hiện 50cr. Gen Frames-direct Veo 3.1 Lite theo thứ tự sh030 → sh040 → sh050 → sh010, mỗi clip 10cr, prompt 1 dòng nguyên văn, verify frame bằng asset ID trong URL, tải 720p gốc bằng download-capture, verify file trên disk bằng ffprobe (720×1280, 24fps, 8,0s cả 3):

- `sh030` take001 asset `c1d691ff-7579-47eb-b930-e83235c711d6`, panel 50→40cr, file `generated/sh030-take001.mp4`. QC: aHash frame đầu 5/256; áo dài H207 L68 (thang đo cùng phương pháp: sh020 H208 L67, sh060 H197 L61); whisper base 0–1,0s "Chưa" nguyên văn, giọng nam ngoài khung chờ tai Richard; đuôi My cười nhìn camera cắt lúc dựng; ngón tay cướp mép trên hơi lạ; sao AI + chữ Veo góc dưới phải crop đáy; peak 1,40.
- `sh050` take001 asset `5c7d82da-885b-4189-8242-e1beff29bc0a`, panel 40→30cr, file `generated/sh050-take001.mp4`. QC: aHash 1/256; áo H202 L69; whisper 0–4,0s gần nguyên văn (méo "chìa khóa xe trong túi"), giọng nữ chờ tai Richard phán miền Bắc, không phải thì lồng clone; giữa clip cướp nhận điện thoại + túi hồng rồi rút khỏi khung, đuôi ~4s My đứng tay không — cắt trước đoạn trao xong lúc dựng kẻo phá câu chuyện sh060; sao AI/chữ Veo crop đáy; peak 1,20.
- `sh010` take002 asset `9508fce9-866d-4ecf-b172-d1a72e9ca95f` từ frame v3 thêu bạc `4bca8a6b…` (không dùng frame v2 cũ), panel 30→20cr, file `generated/sh010-take002.mp4`. QC: aHash vs frame v3 3/256; áo H208 L71 khớp sh020, hết lệch tông take001; whisper 0–4,2s gần nguyên văn (méo đầu câu), giọng nữ chờ tai Richard; mép phải lộ một phần mặt cướp như frame v3 đã chấp nhận; đuôi My cúi nhìn xuống cắt lúc dựng; sao AI/chữ Veo crop đáy; peak 1,34.
- `sh040` KHÔNG gen được: fail "Audio generation failed" 5/5 lần (4 lần thường + 1 lần bật "Return silent videos" theo tiền lệ ep022, prompt nguyên văn không đổi), hoàn đủ 5×10cr, panel cuối 20cr. Silent toggle không ngăn được lỗi audio. Chờ Richard quyết: sửa motion prompt sh040 (giữ nguyên thoại) / bỏ thoại khỏi prompt gen câm rồi lồng clone / để sau. Còn 20cr, đủ 2 attempt nữa.

Cả 3 clip mới `status: pending_review`, voice `native` chờ Richard duyệt mặt/giọng; mặt Bee tự kiểm nhất quán đầu/giữa/cuối clip, không trình clip lệch mặt. Chưa lồng tiếng, chưa dựng master. Slot 19:00 21/12 giữ nguyên; còn thiếu sh040 + duyệt 3 clip + lồng clone sh060 (và sh040 nếu gen câm) trước khi dựng.

## 19/12/2026 19:57 — Richard duyệt clip sh030 take001, dặn cắt đuôi

Richard duyệt clip `sh030` take001 lúc 19:57 19/12, giữ giọng nam ngoài khung native (không lồng clone), dặn cắt bớt đuôi nếu trống quá lúc dựng master (thoại "Chưa." xong ở ~1s, đuôi My cười nhìn camera dài). `episode.yaml`: take001 `status: approved`, `voice: native`. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 19:58 — Richard duyệt clip sh010 take002 giữ giọng native; sh050 lỗi 2 túi, gen lại

Richard duyệt clip `sh010` take002 (từ frame v3 thêu bạc) lúc 19:58 19/12, chốt **giữ giọng native** (không lồng clone). `episode.yaml`: take002 `status: approved`, `voice: native`.

Clip `sh050` take001 bị Richard chê **lỗi 2 túi hồng nhân đôi giữa clip** (túi trên vai vẫn còn mà trước bụng mọc thêm túi thứ hai lúc cướp nhận đồ; QC tối nay sót lỗi này) — chưa duyệt, giữ `status: pending_review`, Richard lệnh gen lại take002. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 tối — Gen lại sh050 take002 xong; sh040 fail audio 7/7, chờ Richard chọn hướng

Gen lại `sh050` take002 theo lệnh Richard sau lỗi 2 túi hồng nhân đôi ở take001: motion prompt sửa nhấn túi hồng duy nhất vẫn đeo trên vai, chỉ chìa điện thoại (thoại nguyên văn), file `input/prompts/sh050-motion.txt` + SHA trong `episode.yaml` đã cập nhật theo prompt đã dùng. Frames-direct Veo 3.1 Lite trên milo project `CNTM · EP043`, 1 attempt, 10cr, panel milo 20→10cr. Asset `e613b74f-8c1f-417d-81d7-e87ecc418705` (https://flow.google.com/project/04fe9313-db98-4692-9e3e-ec3199c61897/edit/e613b74f-8c1f-417d-81d7-e87ecc418705), file `generated/sh050-take002.mp4` (720×1280, 24fps, 8,0s, bản tải 720p gốc không upscale), `episode.yaml` ghi take002 `pending_review`, voice `native` chờ Richard duyệt mặt/giọng; take001 giữ `pending_review` + note lỗi 2 túi đã gen lại take002.

QC Bee tự soi file tải về: aHash frame đầu vs frame duyệt 2/256; 1 túi hồng duy nhất cả clip, cướp chỉ nhận điện thoại, túi + chìa khóa ở lại trên vai; áo dài H203 khớp thang sh020/sh060; thoại whisper 0–4,0s gần nguyên văn, giọng nữ chờ tai Richard phán miền Bắc, không phải thì lồng clone; đuôi clip cúi nhìn/chỉ tay cắt lúc dựng master; ốp điện thoại có chữ giả nhỏ trên vòng MagSafe; sao AI + chữ Veo góc dưới phải crop đáy; audio nóng peak 1,38 chuẩn hoá lúc dựng; mặt tự kiểm nhất quán.

`sh040` vẫn KHÔNG gen được: 2 prompt sửa (bỏ "duyên dáng"; bỏ chỉ dẫn giọng) đều fail "Audio generation failed", tổng 7/7 lần trên câu thoại nguyên văn, hoàn đủ credit, panel còn 10cr sau sh050. `episode.yaml` sh040 `takes: []` giữ nguyên. Chờ Richard chọn: gen câm bỏ thoại khỏi prompt rồi lồng clone ThaoMy / đổi cách viết thoại trong prompt. Chưa lồng tiếng, chưa dựng master. Slot 19:00 21/12 giữ nguyên; còn thiếu sh040 + duyệt sh050 take002 + lồng clone sh060 (và sh040 nếu gen câm) trước khi dựng.

## 19/12/2026 22:16 — Richard duyệt clip sh050 take002 giữ giọng native

Richard duyệt clip `sh050` take002 lúc 22:16 19/12, chốt **giữ giọng native** (không lồng clone). `episode.yaml`: take002 `status: approved`, `voice: native`; take001 `status: rejected` (lỗi 2 túi hồng nhân đôi, đã thay bằng take002). Còn thiếu sh040 (chờ Richard chọn hướng) + lồng clone sh060 trước khi dựng master. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 22:16–22:24 — Gen thành công sh040 take001 với thoại viết lại

Richard chọn đổi cách viết thoại `sh040` trong prompt (thay vì gen câm lồng clone). Thoại viết lại: "Anh đẹp trai cao một mét tám thế này mà đi cướp thì phí quá anh ạ." (câu gốc "Đẹp trai cao mét tám thế này mà đi cướp, phí của giời anh ạ!" fail "Audio generation failed" 7/7). Clip `sh040` take001 gen Frames-direct Veo 3.1 Lite trên milo project `CNTM · EP043`, 1 attempt, 10cr, panel milo 10→0cr. Asset `978f2077-9a45-481f-9d66-d93d58b89ea3` (https://flow.google.com/project/04fe9313-db98-4692-9e3e-ec3199c61897/edit/978f2077-9a45-481f-9d66-d93d58b89ea3), file `generated/sh040-take001.mp4` (720×1280, 24fps, 8.0s, bản tải 720p gốc không upscale). `input/prompts/sh040-motion.txt` cập nhật prompt đã dùng + hash; `episode.yaml` trường `dialogue` sh040 đổi sang câu viết lại (phụ đề dựng master theo câu này), take001 `status: pending_review`, `voice: native` chờ Richard duyệt mặt/giọng; `script.md` thêm ghi chú sản xuất, bảng storyboard giữ câu gốc.

QC Bee tự soi: aHash frame đầu vs frame duyệt 5/256; áo dài thêu bạc H207 khớp tông; 1 túi hồng duy nhất; thoại whisper 0–5,0s gần nguyên văn câu viết lại, giọng nữ chờ tai Richard phán miền Bắc; điện thoại biến mất khỏi tay giữa clip (frame cầm 2 tay, clip tay đan nhau trống) — nit continuity; đuôi cười nhắm mắt cắt lúc dựng master; sao AI + chữ Veo góc dưới phải crop đáy; audio nóng peak 1,31 chuẩn hoá lúc dựng; mặt tự kiểm nhất quán.

Đủ 6/6 clip. Còn: Richard duyệt mặt/giọng sh040, lồng clone sh060, dựng master. Slot 19:00 21/12 giữ nguyên.

## 19/12/2026 23:01 — Richard duyệt sh040 native, chốt slot ep043 19:00 20/12

Richard duyệt clip sh040 take001 giữ giọng native lúc 23:01 19/12, chốt ep043 lên slot 19:00 20/12/2026 (thay 21/12), ep037 giữ đủ 6 shot lùi 22/12, slot 21/12 trống. Đủ 6/6 clip duyệt: sh010 take002 native, sh020 native, sh030 native (cắt bớt đuôi trống), sh040 native (thoại viết lại), sh050 take002 native, sh060 lồng clone ThaoMy. Dựng master đêm 19/12 trình Richard duyệt sáng 20/12, chưa hẹn đăng.

## 19/12/2026 đêm — Dựng master v1 ep043, chờ Richard duyệt sáng 20/12

Lồng clone sh060: VieNeu v3 Turbo Colab T4 preset ThaoMy, take whole-b, atempo 1,10, onset 0,42s khớp cửa sổ miệng, speech_end 4,96s, tắt hẳn native (corr từng kênh 0,0014/0,0012). 5 shot còn lại native. Master v1 27,97s 1080×1920 30fps H.264 yuv420p AAC 48kHz, crop 612×1088 x54 bỏ sao AI/chữ Veo, hard cut, trim: sh010 0,30–5,00 / sh020 0,20–2,80 / sh030 0,00–2,60 / sh040 0,60–5,60 / sh050 0,10–4,80 / sh060 0,10–5,45 + freeze 3,0s. Title pill vàng 2 dòng "Bị cướp nhưng / cướp cao 1m8" 112px y110–411 hiện 2s đầu + bìa. Phụ đề Boxed accent #F59E0B + .srt rời, thoại sh040 theo câu viết lại. Hộp câu hỏi hiện 24,46s ngay khi dứt câu twist, giữ qua freeze (ngoại lệ ep043). Laugh Track 1 LittleRainySeasons CC BY burst 24,54–25,09s sau twist, ghi nguồn trong mô tả khi đăng. Loudnorm −15,5 LUFS TP −1,34. QC: chunk brightness 113–132 không đen, góc dưới phải sạch sao AI cả 6 shot, whisper master đủ 6 câu đúng mốc, bìa mặt My + title. File: delivery/ep043-master-v1.mp4 (sha256 a49e787b…), ep043-cover-v1.png, ep043-master-v1.srt. Chưa hẹn đăng — chờ Richard duyệt master sáng 20/12, slot 19:00 20/12 Facebook + TikTok nhãn AI, aff-0003 comment Facebook sau lên sóng.

## 20/12/2026 00:17 — Richard lệnh thêm shot Báo phán xét sau twist (master v1 hơi nhạt)

Ưu tiên lấy shot Báo từ tập trước thay vì gen frame mới. Đã quét frame ep020, ep021, ep023, ep026, ep027, ep028 (frame-v4-approved + cover v8; ep028 không có clip trong repo), ep031, ep032, ep033, ep034, ep035. Ba ứng viên cận mặt Báo trình Richard chọn (file ở `~/workspace/your_files/ep043-master/bao-candidates/`): A ep034 sh065 (nằm nhìn thẳng máy, trong nhà tông ấm, có clip gốc miệng cử động), B ep020 sh020 (nằm nhìn thẳng máy, phòng khách ban ngày, có clip gốc), C ep035 sh055 (ngoài trời công viên chập tối, Báo cận tiền cảnh, người phía sau). Chưa dựng master v2, chờ Richard chọn ứng viên.

Giọng Báo lồng clone xong: VieNeu v3 Turbo Colab, mẫu `bao-voice-sh050-netflix.wav`, câu "Đi cướp mà bị nạn nhân cho tiền ăn sáng. Nhục.", 10 take whole + 4+4 take cụm ở `~/workspace/colab-t4-test/ep043-dub-bao/`. Chọn whole-a 3,36s (whisper nghe đúng nguyên văn), dự phòng whole-d 3,92s có ngắt trước "Nhục.". Slot 19:00 20/12 giữ nguyên.

## 20/12/2026 00:42 — Richard chọn ứng viên B, dựng master v2 chèn shot Báo sh065

Richard chê master v1 hơi nhạt, lệnh thêm shot Báo phán xét sau twist và chọn ứng viên B ep020 sh020 lúc 00:42 20/12 (tông ban ngày khớp cảnh). Master v2 31,67s 1080×1920 30fps H.264 yuv420p AAC 48kHz: giữ nguyên 6 shot v1, chèn sh065 Báo trim 1,20–4,90s từ clip ep020 sh020 take001 (copy vào `generated/sh065-take001.mp4`, frame B copy vào `input/frames/sh065-frame-v1.png`), tắt hẳn tiếng gốc, lồng clone Báo whole-a 3,36s đặt 25,10s (thoại 25,18–27,22 + "Nhục." 27,88–28,08; corr L/R 1,000, corr với tiếng gốc đã mute −0,0027/−0,0011), phụ đề Boxed không che mặt Báo, crop 612×1088 x54 bỏ sao AI/chữ Veo. Thứ tự cuối: twist sh060 → Báo phán → laugh Track 1 28,20–28,75s → freeze My 3,0s + hộp câu hỏi từ 28,67s giữ tới cuối; sửa nit v1 phụ đề "việc!" ló dưới hộp câu hỏi. Loudnorm −15,5 LUFS TP −1,16. QC: Remotion 4 chunk ≤287 frame concurrency 1, brightness 113–137 không chunk đen; contact sheet + grab Báo/Nhục/hộp câu hỏi, góc dưới phải sh065 sạch sao AI/chữ Veo; whisper master đủ 7 câu thoại đúng mốc (sh060 tách 2 segment ASR), 950 frame. File: `delivery/ep043-master-v2.mp4` (sha256 8dcc17da…), `delivery/ep043-master-v2.srt`, bìa `delivery/ep043-cover-v2.png` byte-identical v1. Chưa hẹn đăng — chờ Richard duyệt master v2, slot 19:00 20/12 Facebook + TikTok nhãn AI, aff-0003 comment Facebook sau lên sóng.

## 20/12/2026 08:59 — Richard duyệt master v2, hẹn đăng 19:00 20/12 cả Facebook + TikTok

Richard duyệt master v2 (31,67s, `delivery/ep043-master-v2.mp4`) và lệnh hẹn đăng lúc 08:59 20/12. Đã hẹn 19:00 20/12/2026 cả hai nền tảng, caption "Đi cướp gặp đúng người, còn được cho tiền ăn sáng. 🐶". Facebook Page Chuyện Nhà Thảo My post `1425768429399766`, hẹn qua Meta Business Suite; không tìm thấy lối Affiliate Partnerships/Shopee trong Business Suite nên không gắn aff-0003 lúc hẹn và không có nhãn Commission eligible, share story bật lúc hẹn, composer không có toggle nhãn AI, bìa khung đầu title pill (không upload bìa riêng được). TikTok @chuyennhathaomy video `7721208063511907604`, nhãn AI bật, bìa title pill, kiểm tra nhạc/nội dung pass. Kiểm lên sóng đã đặt 19:20 20/12: xác minh live cả hai bên, bật nhãn AI Facebook nếu thiếu, đăng comment aff-0003 sau khi xác minh lên sóng.

## 20/12/2026 19:21–19:26 — Kiểm lên sóng ep043: ĐÃ LÊN SÓNG THẬT cả Facebook + TikTok

Kiểm trên trang thật lúc 19:21–19:26 20/12 (cron ep043-airing-check-20261220), không tin trạng thái hẹn. **Facebook:** reel thật https://www.facebook.com/reel/1039437778586562 (ID hẹn 1425768429399766 không phải ID public), Shared with Public, Business Suite ghi published 19:00 20/12; caption đúng nguyên văn "Đi cướp gặp đúng người, còn được cho tiền ăn sáng. 🐶" 1 dòng không link Shopee trong caption (Facebook tự gắn thẻ sản phẩm Shopee "Commission eligible" riêng ngoài caption); bìa mặt Thảo My + title pill vàng "Bị cướp nhưng cướp cao 1m8"; video 0:32; **nhãn AI đã bật sẵn** (badge AI content, switch Add AI label ON khóa trong Edit reel — không cần bật thêm); **story Facebook đã lên** (Active, đăng 19:00, còn 23 giờ); 12 view/1 like/0 share lúc ~19:23–19:25. **Comment aff-0003 đã đăng 19:25 bằng tư cách Page** (trước đó No comments yet, reload vẫn hiện, Author badge): "Ốp Slimcase My dùng trong tập này đây nhé: https://s.shopee.vn/AKcGpsTOV8", comment ID 2050986378900357, ghi plc-0025. **TikTok:** https://www.tiktok.com/@chuyennhathaomy/video/7721208063511907604 live, caption đúng nguyên văn không link Shopee, nhãn AI hiện (Creator labeled as AI-generated), video 00:31, 0 like/comment/favorite/share lúc kiểm, view không hiện trên trang video; bìa lưới profile **chưa kiểm được do slider captcha** (dừng theo lệnh, không vượt). Bookkeeping: publications.csv ghi 2 dòng URL thật, affiliate-placements.csv plc-0025, tracker ep043 → published (splice giữ 42 dòng), episode.yaml parse OK; chưa commit/push. Còn tay Richard: share story + ghim comment TikTok, ghim comment Facebook trên điện thoại nếu muốn.

## 21/12/2026 — Đánh số lại tập theo thứ tự lên sóng

Theo lệnh Richard 11:04 21/12, đánh số lại: ep043-cuop-dep-trai → ep037-cuop-dep-trai (lên sóng 20/12), ep037-nguoi-mot-tay → ep038-nguoi-mot-tay (slot 22/12), ep042-gym → ep039-gym (on_hold); thư mục trùng số cũ ep029-chon-tinh-yeu, ep030-di-dao, ep031-cuop-dep-trai đổi tiền tố archive-. Lịch sử phía trên giữ nguyên số cũ tại thời điểm ghi.
