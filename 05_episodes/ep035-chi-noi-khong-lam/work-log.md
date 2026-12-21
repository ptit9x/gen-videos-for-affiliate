# Work log — ep035-chi-noi-khong-lam

## 2026-11-22 11:10 — Lưu tư liệu nguồn + draft kịch bản, chưa gen

- Richard gửi link Facebook reel Hồ Hùng ("Sao anh nói mà không thấy làm?", 21s, 495K views) và dặn: download kịch bản này. Sau khi tải xong + gửi transcript, Richard gật "có" khi Bee hỏi có viết lại thành draft Thảo My luôn không.
- Trình duyệt mở được reel (id 1503833614936068, caption + counts đầy đủ) nhưng facebook-cli báo chưa kết nối nên không decode/download được bằng connector. Facebook không có nút tải; FDOWN bị Cloudflare Turnstile chặn 3 lần; Getfvid tải được file HD, đã verify trên disk bằng ffprobe (720×1280, 21,076s, 2.245.078 byte, sha256 `0e047e8690418d28dea40a1333ce76e0d49c94632a392c4f173fa0af48d562b7`).
- Transcript: nghe toàn bộ 3 lần trên reel + 1 lần trên file tải về, đối chiếu phụ đề tự động Facebook ở ~3s/~7s/~13s — 5 câu thoại, khớp nhau. Ghi trong `input/references/source-transcript.md`.
- Viết `script.md` draft: phỏng theo reel gốc, giữ nguyên 5 câu thoại (chỉ đổi 1 đại từ ở sh040: "tôi" → "anh" cho nhất quán), 5 shot × 8s = 40s đúng chuẩn series. My im lặng 3 shot đầu (chỉ cười trừ/cúi mặt), chàng trai hỏi 3 lần leo thang rồi gắt, My lật lại ở sh050. Freeze sepia ~5s cuối của reel gốc KHÔNG tách thành shot riêng — giữ trong sh050 + hậu kỳ, để tổng vẫn 40s.
- `episode.yaml` draft: 5 shot, chưa prompt, chưa frame, `approved_for_generation: false` tất cả.
- Số tập: ep001–022 đều đã có tên nên tập mới là ep023 — slot trống tiếp theo.
- Chưa làm gì thêm: chưa duyệt kịch bản, chưa làm frame, chưa gen clip. Bước tiếp theo chờ Richard duyệt kịch bản (và chốt: chàng trai là ai — Nam ep008 (đề xuất) / Thảo ep021 / người mới; giữ đồ theo reel gốc hay đổi đồ; bối cảnh công viên lấy location nào).

## 2026-11-22 12:05 — Richard DUYỆT kịch bản, CHỐT Nam ep008

- Richard gật widget "Duyệt, dùng Nam ep008".
- Cập nhật hồ sơ: `script.md` trạng thái → kịch bản đã duyệt 22/11, chàng trai chốt Nam ep008 (mặt `nam-front-v002.jpg`, sha `340a246d…d1f`, nhân vật Flow "Nam" đã tạo ở project ep008, reusable); `episode.yaml` editorial_status `draft` → `script_approved`; `wardrobe.md` cập nhật theo.
- Trang phục My (áo hai dây hoa + short denim) + bối cảnh công viên lấy theo đề xuất trong draft đã duyệt — đổi được trước khi làm frame nếu Richard nói.
- Validator mặc định đạt (exit 0, chỉ thiếu frame/giọng như mọi draft). Commit riêng scope ep023: `43b4def` (7 file), đã push lên main — chỉ add đúng thư mục ep023, không gom file ep009/ep008 đang dở trong repo.
- Push lần đầu lỗi `Host key verification failed` (2 lần): ssh tìm `~/.ssh` theo getpwuid (root → `/root/.ssh`, trống sau VM replacement) thay vì `$HOME=/home/hatch`, nên không đọc được config + known_hosts đã lưu 17/11. Đẩy được bằng `GIT_SSH_COMMAND="ssh -i /home/hatch/.ssh/id_ed25519_github_bee -o IdentitiesOnly=yes -o UserKnownHostsFile=/home/hatch/.ssh/known_hosts" git push`. Ghi vào `AGENTS.md` để lần sau dùng luôn lệnh này.
- Bước tiếp theo: làm 5 frame (project Flow riêng `CNTM · EP023 · Chỉ Nói Không Làm`, 0 credit) — chờ Richard gật làm frame, hoặc đổi đồ/location trước.

## 2026-12-01 — Cập nhật r02 (nâng độ mặn & nhịp thoại 8s)

- Nâng 3 câu xin phép của Nam lên màu "thủ tục hành chính" (xin phép → cấp phép → xin duyệt nốt bước) để vừa khung 8s và leo thang hài hơn; đổi sh040 bỏ chữ "bị câm"; nâng sh050 thành "Em im là để anh làm đấy. Ai bảo anh đọc hết quy trình hành chính?".
- Cập nhật `script.md`, `episode.yaml` (`revision: 2`, tạm về `editorial_status: draft` chờ Richard gật thoại mới), `edit/manifest.yaml`. Chàng trai vẫn giữ Nam ep008.

## 2026-12-02 09:17 — Richard DUYỆT r02, chốt trang phục cũ ít xuất hiện & hoàn thiện hồ sơ tiền sản xuất

- Richard duyệt kịch bản `r02` và giao tự chọn trang phục cũ ở các tập trước chưa xuất hiện hoặc ít xuất hiện cho vào tập.
- Chọn **áo sơ mi linen dài tay form rộng LAHSTORE màu tím nhạt pastel (`aff-0002`, `prd-0002`) + quần short trắng + sandal trắng** — mới xuất hiện đúng **1 lần** ở `ep010-love-bombing` (chỉ 1 shot `sh020`, đăng 25/11), hợp bối cảnh hẹn hò công viên chạng vạng bên Nam (áo thun be + quần đen), không trùng lịch các tập `ep018`–`ep021`, sẵn link affiliate `aff-0002` đã xác minh (`active`).
- Tạo đủ thư mục `input/prompts/`, `input/frames/`, `generated/`, `delivery/`. Copy 4 ảnh tham chiếu vào `input/references/` kèm SHA-256 thực tế (`thao-my-face-front-v002.png`, `thao-my-body-front-v003-face-v002-review.png`, `nam-front-v002.jpg`, `lahstore-linen-shirt-2026-11-19.jpg`).
- Viết 10 prompt ảnh + chuyển động (`sh010`–`sh050`) theo thoại `r02`, khóa công viên lúc chạng vạng (Nam trái, My phải), `sh010`–`sh030` ghi rõ My im lặng không nói.
- Cập nhật `episode.yaml` (`editorial_status: script_approved`, `image_sources`, `image_prompt`, `motion_prompt`), `edit/manifest.yaml` (`Colab-TTS-clone` / `ThaoMy`, `planned_source_duration_seconds: 40`), `wardrobe.md`, `script.md`, `00_docs/production-tracker.csv`, `02_characters/thao-my/wardrobe/REGISTRY.md`.
- Chờ bước tiếp theo: tạo project Flow `CNTM · EP023 · Chỉ Nói Không Làm` và dựng 5 frame cảnh đầu để gửi Richard duyệt trước khi gen video.

## 05/12/2026 — đổi số theo yêu cầu Richard

- Chèn “Phí Giữ Bí Mật” vào ep023: `ep023-chi-noi-khong-lam` → `ep024-chi-noi-khong-lam`. Nội dung, revision, trạng thái duyệt, take và URL Flow giữ nguyên.
- Các mục nhật ký/nguồn và tên project Flow cũ giữ số tại thời điểm ghi; chưa đổi tên project trên UI.

## 05/12/2026 — chèn Ai Bày vào ep024

- Richard duyệt bản dài “Ai Bày?” và chỉ định ep024; `ep024-chi-noi-khong-lam` → `ep025-chi-noi-khong-lam`.
- Đã kiểm tra SHA-256 toàn bộ file trước/sau di chuyển, nguyên byte trước khi cập nhật ID/đường dẫn hồ sơ chữ. Giữ media, revision, trạng thái duyệt và Flow URL. Nhật ký cũ và tên project thực tế giữ nguyên.


## 05/12/2026 — Ưu tiên loạt Báo

Richard yêu cầu lùi các tập với các anh trai. Đổi slot ep025-chi-noi-khong-lam → ep035-chi-noi-khong-lam; giữ thoại, revision, trạng thái duyệt, nguồn và project Flow thực tế. Không gen hoặc đăng bài.

## 09/12/2026 — Đổi số theo yêu cầu Richard

Xóa ep028-tan-lam (Tan Làm), các tập sau dịch số lên 1. Đổi slot ep035-chi-noi-khong-lam → ep034-chi-noi-khong-lam bằng git mv; sửa số trong script.md, episode.yaml, edit/manifest.yaml và input/references; giữ nguyên thoại, revision, trạng thái duyệt, prep và log lịch sử. Không gen media.

## 11/12/2026 — Đổi số ep034-chi-noi-khong-lam → ep035-chi-noi-khong-lam

Đưa `test-bao-cham-diem` vào slot chính thức `ep028-bao-cham-diem`, dịch các tập sau lùi 1 số bằng `git mv`. Cập nhật số tập trong `script.md`, `episode.yaml`, `wardrobe.md`, `production/muse-handoff.md`, `edit/manifest.yaml` (nếu có); giữ nguyên thoại, revision, trạng thái duyệt, `prep/` và log lịch sử.

## 14/12/2026 — R03: làm lại mở đầu 2 giây + thêm câu hỏi kết 2 vế kiểu bài ảnh

Lưu bản `r02` và bộ 10 prompt cũ vào `prep/before-r03/`. Theo lệnh Richard 14/12 làm lại mở đầu và kết thúc mọi video mới: (1) `sh010` mở thẳng bằng mốc thời gian gây xung đột trong 2 giây đầu ("Hẹn hò buổi thứ năm rồi, cho anh xin phép được nắm tay em nhé?"); (2) gộp `sh050` thành 1 câu trọn ý 16 từ; (3) thêm `sh060` My nhìn thẳng máy đặt câu hỏi chia phe ("Hẹn hò gặp người cái gì cũng xin phép — bạn bật đèn xanh hay cho nghỉ luôn?") + hộp chữ 3s cuối + caption 1 dòng ngắn; (4) làm sạch 12 prompt theo chuẩn 12/12 (bỏ câu cấm chữ dài ở motion prompt), cập nhật SHA-256 trong `episode.yaml` (rev 3) và sửa tiêu đề `wardrobe.md` sang `ep035`.

## 2026-12-16 — Đổi trang phục My: bỏ sơ mi tím, chốt áo dài Mai Linh đỏ đô

- Tối 16/12 Richard bỏ sơ mi linen tím LAHSTORE (`aff-0002`, "mẫu này phế lắm"), chốt **áo dài Mai Linh đỏ đô** (`aff-0007`, https://s.shopee.vn/30ppBKBi6L) cho ep035, xin link vào lại xem.
- Đã cập nhật: `wardrobe.md`, `script.md`, `episode.yaml` (script_note + image_sources 6 shot), 6 image prompt (đổi mô tả trang phục, hash lại), copy 3 ref đỏ Mai Linh vào `input/references/`. Chưa commit/push.
- Affiliate theo luật 15/12: đợi Page đủ 1k follow mới gắn, link chỉ ở comment.

## 2026-12-16 (tối) — Đổi tiếp trang phục: áo dài mẹ và bé aff-0018

- Richard đổi chốt lần 2 cùng tối: lấy **áo dài mẹ và bé** https://s.shopee.vn/3qPUblnjW7 (ghi mã `aff-0018`) thay áo dài Mai Linh đỏ đô `aff-0007`.
- Shopee chặn login wall, chưa xem được tên/shop/giá/màu, chưa có ảnh mẫu. Chờ Richard gửi ảnh chụp sản phẩm rồi mới đổi `wardrobe.md`/`script.md`/`episode.yaml`/image prompt sang bộ này (hiện hồ sơ vẫn ghi Mai Linh).

## 2026-12-16 (tối) — Chốt màu đỏ, đã đổi hồ sơ sang áo dài mẹ và bé aff-0018

- Richard gửi 9 ảnh mẫu (4 màu: đỏ, hồng phấn, kem, xanh bạc; có ảnh trùng), chốt **màu đỏ** cho đợt này.
- Đã đổi: `wardrobe.md`, `script.md`, `episode.yaml` (script_note + image_sources 6 shot), 6 image prompt (áo dài gấm đỏ cổ tròn viền ngọc trai tay loe, ghi rõ chỉ lấy trang phục người mẹ, không trẻ em), ref `input/references/aodai-me-be-do.jpg`, gỡ 3 ref Mai Linh khỏi tập. Ảnh mẫu 4 màu lưu `04_products/prd-0018/`, CSV `aff-0018` cập nhật. Chưa commit/push.

## 2026-12-17 — Richard chốt giữ thoại gắt sh050

- 03:30 Richard: "ko bỏ thoại gắt" — giữ nguyên sh050 "Em im là để anh làm đấy, ai bảo anh đọc hết quy trình hành chính?", bác đề xuất bỏ của review 16/12.
- Còn chờ chốt: thêm beat Báo lườm Nam sh050 (không thoại) và rút sh060 còn 14 từ.

## 2026-12-17 — Richard duyệt gói mặc định còn lại

- 03:30 Richard: giữ thoại gắt sh050, "còn lại duyệt" — thêm beat Báo nằm dưới ghế lườm Nam sh050 (không thoại) + rút sh060 còn 14 từ "Gặp người cái gì cũng xin phép — bật đèn xanh hay cho nghỉ luôn?".
- Đã áp: dialogue sh060 (yaml/script/motion prompt), Báo vào image + motion prompt sh050 + ref `ghost-golden-front-v001.webp` vào tập và `image_sources` sh050, nối 6 motion prompt thành 1 dòng (tránh Enter-submit Flow), hash lại. Chưa commit/push.
- Tiếp: làm frame sh010 trình Richard duyệt mặt trước (luật frame-first).

## 2026-12-17 — Frame sh010 v1 xong, chờ Richard duyệt mặt

- Project Flow mới `CNTM · EP035 · Chỉ Nói Không Làm` (acc milo PRO): https://flow.google.com/project/992f8cf6-c559-4140-9c6a-631ece8935c6 — ghi vào `flow_project` + REGISTRY.
- Frame sh010 v1 Nano Banana 0 credit, 768×1376, `input/frames/sh010-frame-v1.png` (sha `1fbc2272…`), `frame_status: pending_review`. Bố cục đúng: Nam trái áo thun be tay đặt gối, My phải áo dài gấm đỏ cổ viền ngọc trai tay loe, ghế đá chạng vạng đèn vàng, không trẻ em, không chữ giả.
- Nit: dấu sao AI cháy trong file, góc dưới phải trên tà áo, khá to và lùi vào trong — crop đáy sẽ ăn nhiều hình; gen lại frame 0 credit có thể hết dấu (dấu xuất hiện ngẫu nhiên). Chờ Richard phán mặt + dấu AI trước khi gen clip (luật frame-first).

## 2026-12-17 — Richard duyệt mặt frame sh010, làm nốt 5 frame cho slot 18/12

- 11:11 Richard duyệt mặt frame sh010 v1, chốt làm nốt 5 frame sh020–sh060 hôm nay cho slot 19:00 18/12 + gắn comment aff-0001 cho ep034 tối nay.
- Giữ nguyên frame sh010 đã duyệt mặt (không gen lại tránh đổi mặt); dấu sao AI góc dưới phải xử lý crop lúc dựng master theo luật cũ.

## 2026-12-17 — 5 frame sh020–sh060 v1 xong, chờ Richard duyệt mặt

- Nano Banana 0 credit trong project ep035, 768×1376, đã copy vào `input/frames/`, `frame_status: pending_review`, ghi asset ID từng shot.
- Cả 5 frame đều dính dấu sao AI cháy góc dưới phải trên tà áo (xử lý crop lúc dựng master như sh010).
- Nit: sh050 Báo có mặt dưới ghế nhưng mắt nhìn về máy, lườm Nam chưa rõ; sh060 My không khoanh tay (tay để trên đùi), Nam mép trái khá nét thay vì mờ. sh040 My chỉ thấy một phần bên phải, không thấy mặt (đúng khung cận Nam).
- Chờ Richard duyệt mặt 5 frame; duyệt hết mới gen 6 clip Veo Lite 60cr cho slot 19:00 18/12.

## 2026-12-17 — Đổi màu áo dài sang KEM, gen lại 6 frame

- Richard chê đỏ không hợp cảnh tối, xem preview 3 màu rồi chốt **kem** (chat chính).
- Đã đổi ref sang `aodai-me-be-kem.jpg`, cập nhật wardrobe/script/episode.yaml/6 image prompt, gỡ ref đỏ khỏi tập.
- Gen lại 6 frame bằng cách sửa trực tiếp từ 6 frame đỏ v1 (giữ bố cục/biểu cảm, chỉ đổi màu áo) trình Richard duyệt mặt lại.

## 2026-12-17 — 6 frame kem v2 xong, chờ Richard duyệt mặt lại

- Sửa trực tiếp từ 6 frame đỏ v1 trong project ep035 (Nano Banana 0 credit), giữ bố cục/biểu cảm, chỉ đổi áo sang kem. File `input/frames/sh010–sh060-frame-v2.png`, `frame_status: pending_review` cả 6 (kể cả sh010), asset ID đã ghi.
- Dấu sao AI: worker báo có ở sh010/sh020/sh030/sh050/sh060 góc dưới phải trên tà áo, sh040 không thấy. Xử lý crop lúc dựng master như kế hoạch.
- Duyệt hết 6 frame mới gen 6 clip Veo Lite 60cr, giữ slot 19:00 18/12.

## 2026-12-17 — Richard duyệt 6 frame kem, gen 6 clip

- 17:12 Richard: "ok gen video đi" — duyệt cả 6 frame kem v2, `frame_status: approved`, `approved_for_generation: true`.
- Gen 6 clip Veo 3.1 Lite Frames-direct, 10cr/clip = 60cr, motion prompt 1 dòng.

## 2026-12-17 — Gen xong 5 clip sh010–sh050 (50cr), sh060 chờ refresh

- Acc milo chỉ còn 50 credit lúc 17:13 (refresh 19:13) nên gen sh010–sh050 trước, sh060 đặt lịch 19:25 gen nốt. Credit 50 → 0, đúng 10cr/clip. sh010 lần 1 fail unusual activity được hoàn, lần 2 thành công.
- QC Bee: cả 5 clip 8.00s 720×1280 có audio, aHash frame đầu vs frame duyệt 0–1/256, thoại đủ câu cả 5 (lệch chữ là artifact Whisper). Outro thì thầm "subscribe kênh Ghiền Mì Gõ" ở đuôi sh020 + sh030 rõ, sh050 mờ — cắt khi dựng master; sh010/sh040 đuôi sạch.
- Chờ Richard duyệt mặt + giọng 5 clip (Nam sh010–sh040, My sh050: native nữ miền Bắc thì giữ, không thì lồng clone ThaoMy).

## 2026-12-17 — Richard chê mặt Thảo My trong 5 clip milo, chuyển gen sang tinphim

- 17:34 Richard: "Mặt ThaoMy không giống" (5 clip sh010–sh050 gen trên milo), lệnh chuyển sang Flow tài khoản tinphim2016 gen lại vì milo hết credit.
- Project/asset không chuyển giữa tài khoản: tạo project mới trên tinphim, upload 6 frame kem v2 từ local, gen lại cả 6 clip (gồm sh060 chưa gen). Cron gen sh060 trên milo 19:25 giữ làm dự phòng, kiểm tra repo trước khi gen để tránh trùng.

## 2026-12-17 — Luật mới: Bee tự kiểm tra mặt Thảo My sau gen

- 19:26 Richard: "Tự kiểm tra mặt ThaoMy sau khi gen video nhé. Nếu không giống mặt thì phải gen kiểu khác."
- Áp dụng ngay cho 6 clip tinphim: trích frame giữa clip từng shot so với mặt chuẩn v002, shot lệch mặt thì không trình, đổi cách gen (frame chính diện/cận hơn, rút thoại) rồi kiểm lại.

## 2026-12-17 — Gen xong 6 clip trên tinphim (60cr), QC + kiểm mặt

- Richard tự đăng nhập tinphim qua takeover (Bee không thử mật khẩu). Credit tinphim 100 → 40, đúng 10cr/clip, không fail. Project mới: https://flow.google.com/u/1/project/7c638848-24ef-428f-9beb-82cbb2f78abc. Lịch dự phòng sh060 bên milo đã hủy để tránh gen trùng.
- QC Bee: 6/6 clip 8.00s 720×1280 có audio, aHash frame đầu 0–3/256, thoại đủ câu 6/6, đuôi sạch outro cả 6 (bản milo sh020/sh030 dính outro). Nit: sh040 vòng cổ ngọc trai xuất hiện giữa clip.
- Kiểm mặt theo luật mới: trích frame t=2/4/6 so mặt chuẩn v002 — mặt My nhất quán giữa 6 shot, mái thưa + tóc xoăn dài giữ nguyên, sh050/sh060 chính diện gần mặt chuẩn nhất. Trình Richard chốt mặt + giọng.

## 2026-12-17 — Richard chốt: lấy 3 clip cuối, 3 clip đầu làm lại mặt, lồng giọng tất

- 20:53 Richard: "Giọng lồng tất, lấy đc 3 cái cuối, 3 cái đầu mặt thảo my không giống."
- sh040 take002, sh050 take002, sh060 take001: approved (mặt đạt). sh010/sh020/sh030 take002: rejected_face.
- Kế hoạch: sửa frame sh010–sh030 trên tinphim bằng Nano Banana với ảnh mặt chuẩn v002 làm tham chiếu (giữ bố cục/ghế/Nam/áo dài kem, mặt My giống chuẩn và quay hơn về camera), trình frame duyệt trước khi gen lại 3 clip (30cr, tinphim còn 40cr).
- Giọng: lồng clone tất cả 6 shot, tắt hẳn native. My sh050/sh060 clone ThaoMy; Nam sh010–sh040 clone từ mẫu giọng native Nam cắt từ clip đã duyệt (chưa có mẫu Nam trong repo, theo mẫu ep034 Bằng).
- 20:53 Richard bổ sung: sh050 mặt Nam quay ra cũng không giống → sh050 take002 rejected_face, sửa frame sh050 theo mặt chuẩn Nam v002 (giữ mặt My). Tổng 4 clip gen lại = 40cr, tinphim còn đúng 40cr, không dư lượt retry.

## 2026-12-17 — Sửa xong 4 frame v3 theo mặt chuẩn (0 credit)

- Nano Banana trên tinphim, 0 credit cả 4, file 1530×2720: sh010/sh020/sh030 mặt My theo chuẩn v002 quay hơn về camera; sh050 mặt Nam theo chuẩn Nam v002 (góc nghiêng sau, mặt ít lộ). Dấu sao AI góc dưới phải cả 4, crop khi dựng master.
- first_frame 4 shot chuyển sang v3, chờ Richard duyệt mặt frame trước khi gen lại 4 clip (40cr, tinphim còn đúng 40).
- 21:04 Richard duyệt frame v3 sh010/sh020/sh050; sh030 mặt bị ngắn, đang sửa lại cho dài thon oval theo mặt chuẩn.
- 21:06 sh030 sửa lần 2 xong (v4, mặt dài thon oval hơn, 0 credit), chờ Richard duyệt.
- 21:07 Richard duyệt frame sh030 v4 nhưng lo mặt nghiêng quay ra sẽ sai. Kế hoạch: khóa góc mặt trong motion prompt cả 4 shot, gen sh030 trước làm test 10cr, kiểm mặt giữa clip đạt mới gen 3 clip còn lại.
- 21:12 Clip test sh030 take003: mặt giữ nguyên khi quay ra (không trôi mặt), nhưng cười phá lên từ giây 4 sai beat; thoại xong 2.98s, cắt ~3.5s sạch. Credit tinphim còn 30.
- 21:42 Richard chốt lấy sh030 take003 cắt 3.5s, gen tiếp sh010/sh020/sh050 (30cr, tinphim còn đúng 30).
- 21:49 Gen xong sh010/sh020/sh050 take003 (tinphim 30 → 0 credit). QC Bee: mặt My giữ nguyên cả 3, thoại đủ, outro đuôi sh010 mờ/sh050 rõ nhưng lồng tắt native nên không sao. Chờ Richard duyệt 3 clip, đủ 6 là lồng giọng tất + dựng master.
- 22:27 Richard duyệt cả 3 clip take003. Giọng chốt: Nam lồng clone (sh010–sh040), Thảo My tập này lấy native (sh050/sh060 giữ tiếng gốc). Đủ 6 clip: sh010/020/030/050 take003, sh040 take002, sh060 take001.

## 2026-12-17 — Lồng clone Nam sh010–sh040 xong, chờ Richard nghe duyệt

- Richard chốt: duyệt cả 6 clip, Nam lồng clone, Thảo My sh050/sh060 giữ native (không đụng).
- Mẫu giọng Nam: cắt native sh040 take002 đoạn 0.4–3.6s (thoại sạch, không cười/outro), lưu `02_characters/nam/source/nam-voice-sh040-ep035.wav` + mp3 + txt.
- Synth VieNeu trên Colab (session ep035-dub, đã tắt, không orphan): mỗi câu 8 take whole + 5 take cụm. Script `~/workspace/colab-t4-test/ep035_dub_nam.py`, kết quả `ep035-dub/`.
- Fit whole-take không atempo: sh010 đặt 0.90–3.84 (cửa sổ miệng 0.80–3.84), sh020 1.38–3.68 (1.38–3.68), sh030 0.45–2.81 (0–2.98, cắt 3.5s khi dựng), sh040 0.70–3.20 (0.62–3.42). Tắt hẳn native, track numpy đệm silence, WAV float32 tag 3.
- Kiểm chứng: corr per-channel vs native 0.006 / -0.011 / 0.009 / -0.027 (không lọt giọng gốc), đuôi 6–8s im lặng tuyệt đối cả 4 (transcript outro là Whisper bịa trên silence khuếch đại), Whisper transcript khớp thoại.
- File: generated/sh010-take003-dubbed.mp4, sh020-take003-dubbed.mp4, sh030-take003-dubbed.mp4, sh040-take002-dubbed.mp4. Chưa dựng master, chờ Richard nghe duyệt giọng clone.

## 2026-12-17 — Dựng master v1 (25.43s) chờ Richard duyệt

- Trim chặt theo dặn cắt đuôi chết: sh010 0.45–4.45 (trước đoạn Nam với tay nắm tay ~6–7s), sh020 0.90–4.35, sh030 0.10–3.50, sh040 0.30–3.85 (trước đoạn My quay ra + vòng cổ ngọc trai), sh050 0.40–4.85, sh060 0.25–4.85 (trước đoạn nhắm mắt) + freeze 2s.
- Crop 612×1088@54,0 sạch sao AI/chữ Veo, upscale 1080×1920. Title pill vàng "Buổi hẹn thứ 5 vẫn xin phép" suốt video (font 60px do title dài), phụ đề Boxed sh010–sh050 + SRT 6 cues, hộp câu hỏi từ đầu câu cuối qua freeze, laugh Track 1 burst 17.98–18.53 ngay sau câu chốt sh050.
- QC: 1080×1920 30fps H.264 yuv420p AAC 48kHz, loudness -15.5 LUFS TP -1.4, chunk brightness 74.8–89.8 không đen, góc dưới phải 6 shot sạch dấu AI, Whisper đủ 6 câu không outro subscribe, laugh RMS L/R 0.1042/0.1041, freeze im lặng.
- File: delivery/ep035-master-v1.mp4 + ep035-master-v1.srt + ep035-cover-v1.png. Chưa đăng/hẹn/commit.

## 2026-12-18 — Lồng clone ThaoMy sh060 + master v2 crossfade

- Richard chốt sáng 18/12: shot cuối cũng lồng giọng; chuyển cảnh giật nên thêm fade mượt giữa các shot. sh050 giữ native, title/nhịp v1 giữ nguyên.
- Clone ThaoMy VieNeu Colab (mẫu thaomy_voice.wav, dùng 8s đầu), take whole-c 4.32s đặt 0.59, thoại 0.65–4.59 khớp cửa sổ miệng 0.65–4.55, không atempo, tắt hẳn native, corr native −0.009 cả 2 kênh, đuôi im lặng. File generated/sh060-take001-dubbed.mp4. Session Colab đã tắt sạch.
- Master v2: crossfade 0.30s × 5 mối nối (sh010→sh020 3.70–4.00, sh020→sh030 6.85–7.15, sh030→sh040 9.95–10.25, sh040→sh050 13.20–13.50, sh050→sh060 17.35–17.65), audio fade cùng cửa sổ, thoại mọi shot nằm ngoài vùng fade; sh060→freeze cắt cứng (cùng khung hình). Tổng 23.93s, hộp câu hỏi từ 17.75s qua freeze, laugh burst 16.78–17.33 sau câu chốt sh050.
- QC: 1080×1920 30fps, loudness −15.51 LUFS TP −1.77, chunk brightness 74.5–87.0 không đen, Whisper đủ 6 câu đúng thứ tự không outro, laugh RMS L/R 0.1056/0.1056, freeze im lặng. Điểm giữa crossfade có ghosting hai mặt chồng nhau ngắn 0.3s (grab edit/qc-v2/master-xfade-*.png) — chờ Richard xem có lem mặt quá không, nếu có thì đổi fade qua đen.
- File: delivery/ep035-master-v2.mp4 + ep035-master-v2.srt, cover giữ v1. Chưa đăng/hẹn/commit.

## 2026-12-18 — Hẹn đăng ep035 master v2 19:00 18/12 cả 2 nền tảng

- Richard duyệt đăng luôn, bỏ shot Báo bổ sung cho kịp giờ (frame sh055 v1 đã gen, chưa dùng).
- Facebook Page Chuyện Nhà Thảo My qua Business Suite: hẹn 19:00 18/12 thành công, Planner hiện caption lúc 7:00 PM Fri 18, bìa ep035-cover-v1.png upload được, Share to Story bật, nhãn AI không có chỗ bật lúc hẹn, kiểm sau lên sóng. Không có ID bài hẹn.
- TikTok @chuyennhathaomy: hẹn 19:00 18/12 thành công, video 7720446665735294260, bìa upload, nhãn AI bật, không bị đòi xác minh email.
- Caption cả 2: "Hẹn hò buổi thứ 5 vẫn xin cấp phép nắm tay. 🐶". Kiểm lên sóng 19:20 + comment aff-0018 nếu đủ điều kiện (cron ep035-airing-check-2026-12-18).

## 2026-12-18 — Kiểm lên sóng 19:21–19:25: cả 2 nền tảng đã lên, comment aff-0018 đã đăng

- Facebook: reel thật https://www.facebook.com/reel/1945856463051533 Public đúng 19:00, caption đúng nguyên văn 1 dòng không link Shopee, bìa mặt My + title pill vàng, video 0:24, story Active đăng ~19:01, nhãn AI ĐÃ BẬT sẵn (Add AI label ON khóa trong Edit reel), 3 view/0 like lúc ~19:23, Page 1.057 follower.
- Affiliate: đủ điều kiện (lên sóng thật + ≥1.000 follower), trước đó không có comment nào; đã đăng comment Page 19:24 nguyên văn "Áo dài kem My mặc trong tập này đây nhé: https://s.shopee.vn/3qPUblnjW7" (comment 1757396809234194, plc-0024), reload 19:25 vẫn hiện kèm link preview. Không sửa caption, không ghim, không TikTok.
- TikTok: video https://www.tiktok.com/@chuyennhathaomy/video/7720446665735294260 đã lên public, caption đúng nguyên văn, bìa mặt My + title pill, nhãn AI có, 0 like/comment/favorite/share lúc 19:25; view không kiểm được (mở profile dính slider captcha ~19:25, dừng theo lệnh không vượt).
- Đã ghi publications.csv (2 dòng) + affiliate-placements.csv (plc-0024), chưa commit. Còn tay Richard: share story + ghim comment TikTok.
