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

## 19/12/2026 — Chốt gói mặc định + sửa hồ sơ/prompt, dựng frame trên milo

Richard chốt giữ thứ tự ep037 trước ep043 và làm frame ngay (chat chính 19/12); credit milo còn 10cr sau clip ep043 (refresh 19:13 20/12) nên slot 19:00 20/12 không còn kịp 60cr cho 6 clip — thứ tự slot đang chốt lại trong chat chính, frame làm trước vì 0 credit. Áp gói mặc định review 18/12: giữ thoại r05, target ~36s, giữ sh040 hai câu, title pill 2s đầu, hộp câu hỏi hiện từ đầu câu cuối giữ qua freeze, khóa ref đúng nhân vật từng shot (sh010 My+Thảo; sh020/sh040 chỉ Thảo; sh030 chỉ My; sh050/sh060 My+Báo — Báo không lộ trước sh050), motion prompt nối 1 dòng (sh040 bổ sung "Camera tĩnh. Không nhạc nền."), continuity vòng cổ (giơ gần máy sh010, nằm trên đùi sh030–sh060), affiliate để trống. Đã sửa 12 prompt + episode.yaml (image_sources theo shot, hash lại SHA) + script.md/manifest.yaml; production-tracker.csv còn ghi "~32–34s + hộp chữ 3s" chưa sửa vì file đang có sửa dở của việc khác. Đang tạo nhân vật Thảo + dựng 6 frame Nano Banana 0 credit trên milo trình duyệt mặt/nền. Chưa gen clip, chưa commit/push.

## 19/12/2026 — Dựng xong 6 frame v1 trên milo, chờ duyệt mặt/nền

Project Flow CNTM · EP037 · Người Một Tay (https://flow.google.com/project/8fe85cc8-5bc7-4113-9cdc-c01be68ef342) trên milo. Nhân vật Thảo đã tạo từ thao-front-temp-v001.jpg (character 5ab40ff6-67e5-4378-a9d5-b689e48ec8e5), dùng làm ingredient sh010/sh020/sh040; ThaoMy002 không thấy trong picker project này nên mặt + body My dùng ảnh ref upload trực tiếp, Báo dùng ghost-golden-front-v001.webp. 6 frame Nano Banana 2.1 x1 (0 credit/frame, 768×1376) đã tải về input/frames/sh010–sh060-frame-v1.png, asset ID ghi trong episode.yaml, frame_status pending_review. LƯU Ý CREDIT: panel milo 10cr → 0cr trong lượt này — 10cr mất ở bước tạo nhân vật Thảo (trang character mặc định Nano Banana 3, tự gen portrait ngay khi upload, không hiện giá trước); frame gen 0 credit thật (sh020–sh060 gen được sau khi panel về 0). Panel 0cr tới refresh 19:13 20/12. QC file trên disk: cả 6 frame dính dấu sao AI cháy góc dưới phải (crop lúc dựng master); Báo không lộ trước sh050; vòng cổ thấy ở sh010 (tay My giữ dây) và nằm trên đùi sh030/sh050/sh060; nit sh060 My mặc quần jean đen dài lệch phần dưới các frame trước (váy/short kem) — gen lại 0 credit nếu Richard muốn. sh050/sh060 lần đầu bị Flow chặn "unusual activity" (hoàn credit), chờ + reload rồi gen lại thành công. Chưa gen clip, chưa commit/push.

## 19/12/2026 23:01 — Lùi slot ep037 sang 22/12

Richard chốt 23:01 19/12: ep043 lên 19:00 20/12, ep037 giữ đủ 6 shot lùi slot 19:00 22/12 (slot 21/12 trống). Credit milo 0cr tới refresh 50cr 19:13 20/12 nên ep037 gen 5 clip sau refresh 20/12, clip cuối sau refresh 21/12.

## 19/12/2026 — Đổi trang phục My sang váy đen (seri váy đen), gen lại 4 frame v2

Richard bắt lỗi trang phục My không đồng nhất ở frame v1 (sh010/sh050 váy kem liền, sh030 quần short, sh060 quần jean đen), rồi chốt đổi hẳn sang váy đen vì đang làm seri váy đen. Đã khóa váy hai dây lụa màu đen liền thân, dây mảnh, cổ đổ nhẹ (chuẩn frame ep036 sh010 làm ref trang phục) vào 4 image prompt + wardrobe.md + script.md, gen lại sh010/sh030/sh050/sh060 bản v2 Nano Banana 0 credit trên milo (panel 0cr trước/sau, không tốn credit), tải về input/frames/sh010/sh030/sh050/sh060-frame-v2.png, episode.yaml cập nhật first_frame + asset ID v2, frame_status pending_review. Bản kem sh030/sh060 v2 gen dở trước khi đổi kế hoạch đã bỏ, không dùng. QC: váy đen đồng nhất cả 4 frame (dài qua gối như ref seri), vòng cổ rõ ở tay sh010 và trên đùi sh030/sh050/sh060, Báo không lộ sh010/sh030, dấu sao AI cháy góc dưới phải cả 4 (crop lúc dựng). sh020/sh040 giữ frame v1. Affiliate aff-0001 váy đen đang chờ Richard chốt (gói cũ để trống). Chưa gen clip, chưa commit/push.

## 20/12/2026 — Richard duyệt 6 frame

Richard duyệt cả 6 frame lúc 00:15 20/12 (sh010/sh030/sh050/sh060 váy đen v2 + sh020/sh040 v1): frame_status approved, approved_for_generation true cả 6 shot. Slot ep037 lùi 22/12 (Richard chốt 19/12 bên chat ep043: ep043 lên 20/12, ep037 giữ 6 shot lùi 22/12, slot 21/12 trống). Kế hoạch credit: panel milo 0cr tới refresh 50cr 19:13 20/12; 6 clip cần 60cr nên gen 5 clip sau refresh 20/12 + 1 clip sau refresh 21/12, dựng master kịp slot 19:00 22/12 — chờ Richard lệnh gen. Affiliate aff-0001 váy đen vẫn chờ chốt. Chưa commit/push.

## 20/12/2026 — Thêm sh005 Thảo tháo vòng cổ mở đầu

Richard hỏi sao không có shot Thảo tháo vòng cổ hộ, chốt thêm sh005 mở đầu: My nhờ "Anh tháo hộ em sợi vòng này với." (8 từ), Thảo ngồi sát phía sau tháo vòng ở gáy, vòng tuột xuống tay My nối thẳng sh010 bắt thóp. Đã thêm shot vào episode.yaml (đầu danh sách, target ~41s, tổng 7 clip 70cr) + image/motion prompt sh005 (váy đen khóa như các shot My, motion 1 dòng) + storyboard script.md. Đang gen frame sh005 Nano Banana 0 credit trên milo trình duyệt mặt. Lịch gen clip 7 shot: 5 tối 20/12 sau refresh 19:13 + 2 tối 21/12, slot 19:00 22/12 — chờ Richard gật lịch. Chưa commit/push.

## 20/12/2026 — Frame sh005 v1 xong, chờ duyệt

Frame sh005 Nano Banana 0 credit trên milo (asset 9c982391-301a-4c4f-8721-78272b6bc403, 768×1376) đã tải về input/frames/sh005-frame-v1.png: Thảo ngồi sát sau tháo vòng ở gáy My, My cúi đầu vén tóc, váy đen đồng nhất, sợi vòng mảnh rõ trên cổ, không chó; dấu sao AI trên mu bàn tay My góc dưới phải. frame_status pending_review, trình Richard duyệt mặt. Chưa gen clip, chưa commit/push.

## 20/12/2026 — Richard duyệt frame sh005, đủ 7/7 frame

Richard duyệt frame sh005 lúc 00:42 20/12: frame_status approved, approved_for_generation true. Đủ 7/7 frame duyệt, sẵn sàng gen 7 clip (70cr). Chờ Richard gật lịch gen 5 clip sau refresh 19:13 20/12 + 2 clip tối 21/12 cho slot 19:00 22/12, và chốt affiliate aff-0001 váy đen. Chưa commit/push.

## 20/12/2026 — Richard gật lịch gen clip, đã đặt hẹn 2 đợt

Richard gật lịch gen rạng sáng 20/12: đợt 1 khoảng 19:25 20/12 sau refresh 19:13 gen sh005/sh010/sh020/sh030/sh040 (50cr), đợt 2 khoảng 19:25 21/12 gen sh050/sh060 (20cr), QC + trình duyệt mặt/giọng trong chat ep037, dựng master kịp slot 19:00 22/12. Đã đặt 2 job runonce ep037-gen-clips-batch1/batch2. Affiliate aff-0001 váy đen vẫn chờ chốt.

## 20/12/2026 — Gen 5 clip sh005–sh040 trên tinphim, chờ Richard duyệt

Sáng 20/12 Richard lệnh gen luôn: panel milo 0cr thật (refresh 19:13), Richard lệnh switch tinphim2016@gmail.com. Tinphim đã đăng nhập sẵn, panel 50cr (reset 09:32 3/1). Tạo project CNTM · EP037 · Người Một Tay trên tinphim (https://flow.google.com/project/8ee1302b-9ac6-46f1-8597-4d13737925ce), upload 7 frame duyệt, gen 5 clip sh005–sh040 Frames-direct Veo 3.1 Lite 10cr/clip 1 attempt mỗi clip, không fail, panel tinphim về 0cr. Luật kiểm mặt Richard nhắc 11:38: worker soi frame giữa sh005/sh010/sh030 không thấy lệch rõ nên không gen lại frame/clip; Bee QC local: 5 clip 1080×1920 8,0s, aHash frame đầu vs frame duyệt 1–4/256, thoại whisper khớp kịch bản cả 5, mặt My tự kiểm nhất quán (Richard quyết), nit sh005 cuối clip vòng nhân đôi trên cổ + trong tay (cắt sớm lúc dựng), sh010 giữa clip mặt My quay đi theo hành động, sao AI + chữ Veo góc dưới phải crop đáy. Clip lưu generated/sh005–sh040-take001.mp4, takes pending_review trong episode.yaml. sh050/sh060 chưa gen (tinphim hết credit): hủy hẹn gen đợt 1 tối nay trên milo vì đã gen xong, dời hẹn đợt 2 lên khoảng 19:25 tối nay 20/12 gen sh050/sh060 trên milo sau refresh 19:13. Chưa commit/push.

## 20/12/2026 — Richard duyệt frame sh010 v3, gen lại tối nay trên milo

Richard bắt lỗi tháo vòng sh010 take001 lúc 12:02 (vòng thành chuỗi hạt dài rồi biến mất khỏi tay ~2,5s, tay Thảo tháo vòng trong không khí 1,5–4,5s; seed lỗi từ frame v2 vòng giơ thòng + tay Thảo giơ cử chỉ mở). Frame sh010 v3 ứng viên sửa bằng pipeline ảnh của Bee từ frame v2 (0 Flow credit, không phải Google Flow): vòng cổ mảnh cuộn gọn trong lòng bàn tay phải My ngang đùi, cổ trống, tay Thảo đặt trên đùi khựng yên. Richard DUYỆT frame v3 lúc 16:22 20/12. Đã ghi frame vào input/frames/sh010-frame-v3.png, first_frame sh010 trỏ v3, motion prompt sh010 đổi bản khóa vòng trong tay suốt clip + tay Thảo trên đùi, take001 chuyển rejected. Hẹn gen tối nay khoảng 19:25 trên milo sau refresh 19:13 cập nhật: gen lại sh010 từ frame v3 upload (10cr) + sh050 + sh060 (20cr), tổng 30cr trong panel 50cr, còn 20cr đệm gen lại lệch mặt. Chưa commit/push.

## 20/12/2026 — Gen đợt 2 trên milo: sh010 take002 + sh050 + sh060, đủ 7 clip chờ duyệt

Sau refresh 19:13, panel milo.lemur@gmail.com về đúng 50cr (Google AI Plus, refresh hằng ngày 19:13). Gen theo thứ tự sh010 → sh050 → sh060 trong project CNTM · EP037 · Người Một Tay, Frames-direct Agent OFF Veo 3.1 Lite 9:16 8s 1 output, motion prompt 1 dòng nguyên văn, mỗi clip 10cr 1 attempt không fail, panel còn 20cr giữ nguyên không gen thêm. sh010 upload frame v3 duyệt làm frame đầu (asset mới 6edbaa5a-6e6b-4147-87e7-2519314f5a32, đã cập nhật flow_image_asset_id), clip 2803832f-c555-4f26-a986-a062abdb6051 lưu generated/sh010-take002.mp4. sh050 từ frame duyệt bac29de9-8cc9-45f8-8ebd-f05fbc00570f, clip 897103a4-fc4a-41b9-883b-eaf465ddff68, generated/sh050-take001.mp4. sh060 từ frame duyệt d296d884-4cb6-4e1a-bf83-3b7c2daecdb1, clip c8b8703d-3184-4f96-858a-5b281927f69a, generated/sh060-take001.mp4. Cả 3 tải 720p Original (1080p khóa Upgrade trên milo, khác đợt tinphim tải được 1080p), verify file thật trên disk: 720×1280 24fps 8,0s. QC Bee trên file tải về: aHash frame đầu vs frame duyệt sh010 3/256, sh050 2/256, sh060 5/256; soi frame 0/2/4/6/7,5s — sh010 vòng mảnh còn cuộn trong lòng bàn tay phải My suốt clip, không thành chuỗi hạt, không biến mất, tay Thảo trên đùi không tháo vòng trong không khí (lỗi take001 đã hết ở các frame soi); sh050/sh060 Báo đúng Golden, vòng trên đùi continuity, không prop nhân đôi, không chữ giả cháy; thoại faster-whisper khớp kịch bản cả 3 cho tai Richard; mặt My tự kiểm nhất quán nên không gen lại frame/clip theo luật lệch mặt, mặt/giọng chờ Richard duyệt. Sao AI + chữ Veo góc dưới phải crop đáy lúc dựng. Đủ 7 clip (sh005/sh010 take002/sh020/sh030/sh040/sh050/sh060) pending_review, sẵn sàng dựng master cho slot 19:00 22/12 sau khi Richard duyệt clip/giọng. Chưa dựng master, chưa hẹn đăng, chưa commit/push.

## 21/12/2026 — Richard duyệt sh060

Richard xem bản ghép duyệt 56s sáng 21/12, phán "duyệt được sh060" lúc 09:30: sh060 take001 chuyển approved. Sáu shot còn lại (sh005, sh010 take002, sh020, sh030, sh040, sh050) chưa có phán quyết chi tiết, đang chờ Richard nêu lệch mặt hay giọng từng shot để quyết gen lại/lồng clone. Credit dự phòng: milo còn 20cr, refresh 50cr 19:13 21/12. Slot 19:00 22/12 giữ nguyên.

## 21/12/2026 — Richard chốt gen lại 4 shot lệch mặt My

Richard phán 6 shot còn lại lệch mặt My là chính, chốt gen lại 4 shot có mặt My sh005/sh010/sh030/sh050; giữ nguyên sh020/sh040 (toàn Thảo, chờ phán giọng/mặt riêng), sh060 đã duyệt. Hướng sửa theo mẫu sh060 đạt: frame mới mặt My gần thẳng hướng camera, giảm cúi/quay đầu trong motion prompt. Trình tự: gen frame mới 4 shot 0 credit trên milo trình duyệt mặt trước, duyệt xong gen clip bằng 20cr milo hiện có (2 clip) + refresh 50cr 19:13 21/12 (2 clip còn lại), tổng 40cr. Master dựng 22/12 kịp slot 19:00.

## 21/12/2026 — Richard duyệt frame sh005 v2, 3 frame còn lại chưa đúng

Frame mới 4 shot gen 0 credit trên milo (sh005 v2 asset 334e3dec, sh010 v4 asset 88a7de03, sh030 v3 asset ffcfde37, sh050 v3 asset 84796af0; panel giữ 20cr). Richard phán 09:42: "không đúng lắm, vẫn là Thảo nên ngồi sau thì hơn, duyệt cái đầu" — duyệt frame sh005 v2, gen clip sh005 take002 ngay bằng 10cr milo hiện có, motion prompt sửa mặt gần thẳng ống kính không cúi đầu. Ba frame sh010/sh030/sh050 chưa duyệt, chờ Richard nói rõ chưa đúng ở mặt hay bố cục và ý "Thảo ngồi sau" áp cho shot nào.

## 21/12/2026 — Richard duyệt frame sh010 v4, gen clip luôn; gen lại frame sh030/sh050 chân váy dài

Richard phán 2 frame cuối sh030/sh050 váy không giống đoạn chân váy (ngắn trên gối, lệch seri váy đen dài qua gối), lệnh gen lại 2 frame khóa chân váy dài phủ bắp chân 0 credit. Frame sh010 v4 Richard DUYỆT lúc 09:43, gen clip sh010 take003 ngay sau sh005 bằng 10cr còn lại của milo (panel 20cr: sh005 10cr + sh010 10cr về 0), sh030/sh050 chờ duyệt frame mới + refresh 50cr 19:13 21/12 gen clip. first_frame sh010 trỏ v4 asset 88a7de03.

## 21/12/2026 — Clip sh005 take002 + sh010 take003 xong, frame sh030/sh050 váy dài chờ duyệt

Sáng 21/12 trên milo: clip sh005 take002 từ frame v2 (10cr, panel 20→10) và sh010 take003 từ frame v4 (10cr, panel 10→0), đều 1 attempt, 720×1280 8,0s (1080p khóa Upgrade), aHash frame đầu 5/256 và 4/256, thoại đúng câu, vòng không nhân đôi/chuỗi hạt theo QC worker. Take cũ sh005 take001 + sh010 take002 chuyển rejected vì Richard phán lệch mặt. Frame sh030 v4 (asset 9a36f20c) + sh050 v4 (asset b63d3a60) gen lại 0 credit khóa chân váy dài qua gối phủ bắp chân, chờ Richard duyệt mặt/váy; duyệt xong gen clip bằng refresh 50cr 19:13 21/12. Panel milo 0cr tới refresh tối nay. Chưa commit/push.

## 21/12/2026 — Đánh số lại tập theo thứ tự lên sóng

Theo lệnh Richard 11:04 21/12, đánh số lại: ep043-cuop-dep-trai → ep037-cuop-dep-trai (lên sóng 20/12), ep037-nguoi-mot-tay → ep040-nguoi-mot-tay (slot 22/12), ep042-gym → ep039-gym (on_hold); thư mục trùng số cũ ep029-chon-tinh-yeu, ep030-di-dao, ep031-cuop-dep-trai đổi tiền tố archive-. Lịch sử phía trên giữ nguyên số cũ tại thời điểm ghi.

## 23/12/2026 — Richard duyệt frame sh030 v4 + sh050 v4, gen clip tối nay

Richard duyệt frame sh030 v4 + sh050 v4 (váy đen dài qua gối) trong chat chính 22:38 23/12, chốt gen lại 2 clip tối nay trên milo 20cr (panel 40cr, còn 20cr đệm regen lệch mặt), slot giữ 19:00 24/12. episode.yaml sửa trỏ first_frame sh030/sh050 từ v2 (bản lệch mặt 21/12) sang v4 + asset Flow 9a36f20c/b63d3a60, sha đối chiếu runsheet tối 23/12. Đang gen 2 clip, tự kiểm mặt theo luật 17/12 mở rộng 20/12.

## 23/12/2026 — Clip sh030 take002 + sh050 take002 xong, chờ Richard duyệt

Gen tối 23/12 trên milo từ frame v4 Richard duyệt: sh030 take002 (asset clip 5fe29e42, panel 40→30cr) + sh050 take002 (asset clip aa6e27a5, panel 30→20cr), mỗi clip 1 attempt 720×1280 8,0s, aHash frame đầu vs frame v4 6/256 và 7/256, thoại đúng câu, mặt tự kiểm nhất quán không cần gen lại, đệm 20cr còn nguyên. Take001 hai shot chuyển rejected (lệch mặt 21/12). Trình Richard phán mặt/giọng cùng các phán treo sh005 take002, sh010 take003, giọng Thảo sh020/sh040; đủ phán sáng 24/12 dựng master slot 19:00 24/12. Chưa commit/push.

## 23/12/2026 — Richard duyệt clip sh030/sh050 take002, ghép thử master

Richard duyệt mặt clip sh030 take002 + sh050 take002 23:01 23/12, lệnh ghép thử master với giọng native hiện tại, lồng giọng shot nào tính sau. Take chọn ghép thử: sh005 take002, sh010 take003, sh020/sh040 take001, sh030/sh050 take002, sh060 take001 (duyệt từ 21/12). Phán mặt sh005/sh010 và giọng Thảo sh020/sh040 vẫn treo, xem trên bản ghép thử. Slot 19:00 24/12.

## 23/12/2026 — Master thử v1 xong, chờ Richard duyệt (slot 19:00 24/12)

Richard duyệt mặt clip sh030/sh050 take002 23:01, lệnh ghép thử + lồng clone ThaoMy sh050. Lồng: VieNeu v3 Turbo Colab T4 session ep040-dub (đã stop), 8 take whole chọn whole-b span 2,37s onset 0,70s khớp cửa sổ miệng gốc 0,70–2,90s, tắt hẳn tiếng gốc, corr từng kênh vs gốc -0,0073, file generated/sh050-take002-dubbed.mp4. Whisper base nghe clone thành outro rác nhưng cũng nghe rác take ep043 Richard đã duyệt giọng — không kết luận sai chữ, tai Richard phán. Các shot còn lại native (phán mặt sh005/sh010 + giọng Thảo sh020/sh040 xem trên bản thử).

Master thử delivery/ep040-master-v1-thu.mp4 32,40s 1080×1920/30fps H.264 yuv420p AAC 48kHz, LUFS -13,56 TP -0,99, sha d2718af4…; bìa delivery/ep040-cover-v1-thu.png; phụ đề delivery/ep040-master-v1-thu.srt. Cắt: sh005 0,40–2,60 / sh010 0,30–5,00 / sh020 0,30–4,80 / sh030 0,00–4,10 / sh040 0,20–5,20 / sh050 0,40–5,60 / sh060 0,10–6,00 + freeze 0,8s. Crop cân giữa loại sao AI/chữ Veo, tâm mặt đo grab master: sh005 56% / sh010 43% / sh020 43% / sh030 56% / sh040 49% / sh050 42% / sh060 52%. Title pill vàng "Tháo vòng cổ trong 2 giây" 2s đầu không che mặt. Phụ đề Boxed mọi shot thoại, số viết dạng số. Laugh Track 1 LittleRainySeasons CC BY 23,55–25,65s sau punch sh050 (RMS cửa sổ 0,142 vs khoảng lặng sau 0,020), không SFX reveal riêng vì không có file phù hợp sẵn. Hộp câu hỏi từ frame 780 (26,00s, đúng đầu câu cuối sh060) giữ qua freeze. Remotion chunk ≤287 frame concurrency 1, brightness QC pass cả 4 chunk. Script edit/build_dub_sh050.py, build_master_v1.py, build_captions_v1.py, build_final_v1.py. Chưa commit/push, chưa hẹn đăng.

## 23/12/2026 — Lồng giọng sh020, master thử v2 chờ Richard duyệt (slot 19:00 24/12)

Richard phán 23:38 23/12 "sh020 cũng cần lồng giọng". Thảo chưa có mẫu clone riêng nên lấy giọng native sh040 take001 làm sample: cắt đoạn thoại sạch 0,30–5,00s (whisper xác nhận đúng 1 câu nam, không nhạc/giọng lạ), enroll VieNeu v3 Turbo Colab T4 session ep040-dub-sh020 (đã stop, không còn session treo), gen 8 take whole + 6+6 take cụm. Chọn whole-b span 3,60s, onset 0,50s khớp cửa sổ miệng gốc 0,50–4,30s, không atempo, tắt hẳn tiếng gốc sh020, corr từng kênh clone vs gốc -0,0045/-0,0043, WAV float32 tag 3 readback diff 0, file generated/sh020-take001-dubbed.mp4. Whisper base nghe clone đúng nguyên văn câu (lệch chữ nhỏ kiểu ASR), F0 trung vị 187Hz giọng nam; tai Richard phán trên bản thử.

Master thử v2 delivery/ep040-master-v2-thu.mp4 32,40s 1080×1920/30fps H.264 yuv420p AAC 48kHz, LUFS -13,56 TP -0,97, sha 6e293adf…; phụ đề delivery/ep040-master-v2-thu.srt; bìa giữ nguyên ep040-cover-v1-thu.png vì khung hình không đổi. Giữ nguyên v1: điểm cắt, crop cân giữa, title pill 2s đầu, phụ đề Boxed từ script (chunk Remotion v1 dùng lại vì hình/timing không đổi, brightness QC pass cả 4), hộp câu hỏi frame 780 (26,00s, đúng đầu câu cuối) giữ qua freeze, laugh Track 1 23,55–25,65s sau punch sh050 (RMS cửa sổ 0,100 vs khoảng lặng sau 0,016 trong master cuối). Kiểm master cuối: cửa sổ sh020 corr 0,997 với clone stem, -0,004 với tiếng gốc — clone có mặt, gốc không lọt; lệch audio/video dưới 0,1s. Script edit/build_dub_sh020.py, build_master_v2.py, build_captions_v2.py, build_final_v2.py. Phán treo: mặt sh005 take002/sh010 take003, giọng Thảo sh040 native, giọng clone sh050 + sh020. Chưa commit/push, chưa hẹn đăng.
