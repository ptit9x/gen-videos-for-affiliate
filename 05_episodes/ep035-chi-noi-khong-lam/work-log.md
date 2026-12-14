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
