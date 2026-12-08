# Work log — ep021 Nợ 800 Triệu

## 2026-11-21 06:38 — Lưu tư liệu nguồn + draft kịch bản, chưa gen

- Richard gửi link share Facebook reel Hoàng Hiếu ("Mới yêu nhau 1 tuần mà anh đã gặp ngay thử thách cuộc đời", 65s, 182 reactions / 17 comments / 8 shares) và dặn: kịch bản ổn, lưu lại ở tập tiếp theo, nhưng chỉ lấy đến đoạn nợ 800tr thôi.
- Trình duyệt mở được reel (id 1426807959536187, caption + counts đầy đủ) nhưng không nghe được audio và không tải được file — lỗi nghe audio xảy ra cả với video YouTube test, tức là lỗi chung của trình duyệt chứ không riêng Facebook.
- Kéo trực tiếp bằng yt-dlp (`python3 -m yt_dlp`) từ link share, về đủ file 720×1280/65,18s/9,0MB, sha256 `6628dfc2…e7757`. Transcript bằng faster-whisper base local; Whisper nghe sai có hệ thống "cưới"→"cửa", "trả"→"chả", "sính lễ"→"xinh lễ" — đã sửa theo ngữ cảnh + chữ trên màn hình "HẸN HÒ 1 TUẦN CƯỚI LUÔN?". Đoạn 56,7–60,8s Whisper lặp câu cuối với độ tin cậy ~0 nên bỏ qua. Soi frame tại 2s/14s/22s/28s để xác nhận bối cảnh quán cà phê sân vườn, váy ren trắng, áo phông trắng.
- Viết `script.md` draft: phỏng theo reel gốc, viết lại giọng Bắc, 6 shot × 8s = 48s, CẮT ĐÚNG ở câu chốt "Trả nợ 800 triệu, là tiền em nợ." (~0:29 reel gốc). Phần sau của reel gốc (có sẵn con gái, đang mang bầu con trai, không biết bố đứa nhỏ là ai) KHÔNG đưa vào, chỉ ghi trong `source-transcript.md` để đối chiếu.
- `episode.yaml` draft: 6 shot, chưa prompt, chưa frame, `approved_for_generation: false` tất cả.
- Số tập: ep001–020 đều đã có tên (ep009 đã có draft Giỏ hàng) nên tập mới là ep021 — slot trống tiếp theo, Richard đã 👍 xác nhận.
- Chưa làm gì thêm: chưa duyệt kịch bản, chưa làm frame, chưa gen clip. Bước tiếp theo chờ Richard duyệt kịch bản (và chốt: giữ 6 shot hay cắt sh040 về 5, sh060 2 người trong 1 shot hay tách 7 shot, chàng trai là ai, trang phục My váy ren trắng hay SANJOLI).

## 2026-11-21 06:51 — Richard chốt tách shot + trang phục (rev2)

- Richard nhắn: sh060 chia thành 2 shot là chuẩn; trang phục mặc áo dài Thanh Nghi tiếp theo.
- script.md rev2: tách sh060 thành sh060 anh hỏi "Trả gì?" + sh070 My đáp "Trả nợ 800 triệu, là tiền em nợ." — giờ 7 shot × 8s = 56s, đúng luật 1 người nói/shot. Trang phục My CHỐT: áo dài Thanh Nghi hồng đậm, quần hồng nhạt, tóc xõa (mặc tiếp sau ep008).
- Tạo `wardrobe.md` mới cho ep021 (ref áo dài + sha như ep008). episode.yaml + manifest lên rev2, target 56s.
- Chưa làm gì thêm: chưa duyệt kịch bản rev2, chưa làm frame, chưa gen clip. Bước tiếp theo chờ Richard duyệt kịch bản rev2 + cấp ảnh chàng trai rồi mới làm frame.

## 2026-11-21 06:52 — Richard gửi ảnh Nam tạm, chỉ lưu lại

- Richard gửi ảnh nam (biển, sơ mi linen trắng mở cổ, quần be, tóc rối + râu nhẹ) và dặn: nhân vật Nam tạm thời dùng ảnh này sinh trong Google Flow — rồi nhắn thêm "lưu lại vậy đã nhé".
- Ảnh đã lưu vào `input/references/nam-front-temp-v001.jpg` (1023×1537, sha256 `f9c75fe8…5f889`). **Chỉ lưu, CHƯA tạo nhân vật Flow, chưa gen gì.**
- **Cờ đỏ đã ghi vào script.md + wardrobe.md: mặt này KHÁC mặt Nam ep008** (`nam-front-v001.jpg`, không râu, tóc vuốt phồng) — nên lưu riêng trong thư mục tập ep021, KHÔNG ghi đè file Nam của ep008, KHÔNG đưa vào `02_characters/nam/`. Cần Richard xác nhận: cùng 1 Nam xuyên 2 tập (chọn 1 mặt) hay Nam-bản-tạm chỉ dùng cho ep021.
- Chưa làm gì thêm: chưa duyệt kịch bản rev2, chưa làm frame, chưa gen clip.

## 2026-11-21 06:54 — Richard xác nhận: cố tình khác để khán giả so sánh

- Richard nhắn: tập này ảnh Nam khác là đúng rồi, cậu ấy muốn so sánh xem khán giả muốn anh nào.
- Đã sửa ghi chú trong script.md + wardrobe.md: KHÔNG còn là cờ đỏ — đây là ý đồ: ep021 là một chàng trai KHÁC ep008, để khán giả vote/compare. Ảnh vẫn lưu riêng trong thư mục ep021, không đụng `nam-front-v001.jpg` của ep008.
- Còn mở: cả 2 anh hiện đều gọi là "Nam" trong hồ sơ — cần Richard đặt tên riêng cho anh ep021 trước khi làm frame, không thì khán giả vote khó phân biệt.
- Chưa làm gì thêm: chưa duyệt kịch bản rev2, chưa làm frame, chưa gen clip.

## 2026-11-21 06:57 — Richard chốt tên anh ep021 là Thảo

- Richard nhắn: tên là Thảo, nếu kết hôn thành "Gia đình Thảo My" quá hợp.
- Đã đổi tên trong script.md + wardrobe.md: anh ep021 từ nay gọi là **Thảo** (không gọi Nam nữa). File ref đổi tên theo: `input/references/nam-front-temp-v001.jpg` → `input/references/thao-front-temp-v001.jpg` (git mv, sha256 giữ nguyên `f9c75fe8…5f889`). Các entry work-log cũ giữ nguyên chữ "Nam" vì đó là cách gọi lúc ghi.
- Chưa làm gì thêm: chưa duyệt kịch bản rev2, chưa làm frame, chưa gen clip. Bước tiếp theo chờ Richard duyệt kịch bản rev2 rồi mới làm frame.

## 2026-12-01 — Cập nhật r03 (mặn hơn, rút từ 7 shot/56s xuống 5 shot/40s)

- Rút gọn cấu trúc bỏ 2 shot mớm lời thừa, giấu chữ "nợ" tới câu cuối bằng cú lừa "800 triệu cưới xong chia đôi" → Thảo mắt sáng rực mắc bẫy → My chốt "Ừ, anh bốn trăm, em bốn trăm. Cuối tháng ngân hàng siết nợ rồi!".
- Cập nhật `script.md`, `episode.yaml` (`revision: 3`, `target_duration_seconds: 40`), `edit/manifest.yaml`. Chờ Richard duyệt thoại r03.

## 2026-12-01 — Richard duyệt thoại r04, yêu cầu thử Dreamina

- Chốt bản 5 câu từ review trong chat; cập nhật script/yaml/manifest revision 4, bản cũ giữ prep/before-r04. Nhịp dựng dự kiến 28–34s, chưa đo/khóa; target hồ sơ 30s.
- Yêu cầu dùng Dreamina trên trình duyệt đã login là ủy quyền thử công cụ mới. Chưa có frame được trình duyệt hay video mới.
- UI Dreamina thấy 540 credit; Seedance 2.5 mặc định 5s/720p hiển thị 425 credit, chưa bấm gen. Seedream 5.5 hiển thị 16/image (giá gạch 21/image), mặc định 4 ảnh; chưa gen ảnh. Không mua credit/gói.
- Không có mã Muse được cung cấp; thao tác bằng Codex trong chat này, không tự gán mã Muse hoặc URL Flow.

### Frame thử Dreamina đã tạo và tải

- Session https://dreamina.capcut.com/ai-tool/generate?workspace=22294064178436. Seedream 5.5 yêu cầu nâng cấp → đóng; Seedream 5.0 Flash gen 1 ảnh, 14cr, 540→526.
- `05_episodes/ep021-no-800-trieu/input/frames/ep021-dreamina-frame-test-r04-v001.jpeg` SHA-256 `571928d9cf6365fa7d7c64ee60252707ae3885dfc1b52310ead0f8d48179cc04`. Frame chờ duyệt, chưa gán first_frame hay approved_for_generation. Cả hai đang nhìn camera/ngồi cạnh nhau, cần sửa hướng nhìn và vị trí trước gen đoạn đối thoại.
- Chưa video/Seedance take; chờ phản hồi mặt từ Richard. R04 cấu trúc valid bằng uv run --with jsonschema --with pyyaml python 06_automation/validate_episode.py 05_episodes/ep021-no-800-trieu; không chứng nhận generation/QC.

### Frame v002 — sửa hướng nhìn

- Gen lần hai bằng Seedream 5.0 Flash, 14cr, còn 512 (tổng 28cr). Hai người nhìn nhau; giữ v001 lịch sử.
- Tải xong `05_episodes/ep021-no-800-trieu/input/frames/ep021-dreamina-frame-test-r04-v002.jpeg` SHA-256 `d8eaf777ef3206bd36dd2bcf946f4d6e87c37307092f38758f003ab0a5ef8225` (1080×1920 JPEG). Gửi Richard duyệt trước gen Seedance, mọi shot vẫn approved_for_generation=false. Chưa video.

## 2026-12-01 — Richard duyệt frame v002 để thử video

- Richard nhắn “ok duyệt thử” sau khi được trình frame v002: duyệt frame cho một lượt thử đoạn sh030→sh040, không phải duyệt cả tập/take cuối.
- Đã mở Generate video từ đúng frame v002 trong Dreamina. Seedance 2.5 Flash 720p mở hộp Premium; không mua. Kiểm tra 480p, chưa gửi Generate video; UI phản hồi chậm nên tải lại trang. Số dư xác minh trước tải lại: 512.

## 2026-12-02 — Tiếp tục thử Dreamina, bị chặn Premium

- Người dùng yêu cầu tiếp tục trên Chrome. Khôi phục điều khiển bằng chuyển full screen rồi Exit Full Screen; đã mở được picker và nạp đúng frame v002 đã duyệt.
- Chọn First and last frames, chỉ nạp first frame v002; không frame cuối/nguồn nhân vật. Nhập thoại sh030→sh040, đặt 10s bằng nút 10 (setValue stepper không cập nhật ổn định).
- Seedance 2.5 Flash 480p/10s hiển thị 210cr (giá gạch 280), bấm Generate đúng 1 lần → mở Premium, không tạo job. Seedance 2.0 Mini và Seedance 2.5 Draft cũng mở Premium khi chọn. Không mua gói hay credit.
- Số dư cuối xác minh 540; chưa có clip/video, chưa QC. Phiên giữ frame/prompt, model cuối Seedance 2.5 Draft, 480p/10s. Không khẳng định mọi model đều bị khóa; chưa thử Seedance 1.0 Fast vì mục tiêu là thử đổi lượt thoại tiếng Việt.

## 2026-12-02 — Chuyển thử Kling theo lệnh Richard

- Richard yêu cầu thử Kling đã login trong Chrome; tiếp tục dùng frame v002 đã duyệt và đoạn thoại sh030→sh040.
- Kling UI số dư 66cr. Mặc định Kling 4.0/4K/5s báo 175cr, chưa gen; đổi Kling 4.0 Flash/720p/10s/1 output, Keyframes, chỉ first frame v002, không last frame. Ratio UI Adaptive theo ảnh nguồn dọc; cần probe clip thật, không suy từ form trống sau submit (reset 16:9).
- Gửi đúng 1 lượt, giá 60cr; UI xác nhận Task submitted, Generation in progress; số dư 6. Queue ban đầu ước tính 3 phút.
- Project thực tế: https://kling.ai/app/creations/grid?ac=11&project=956932410133463129 (Default creation). Chưa clip, chưa QC tại mốc này. Không mua gói/credit.

### Kiểm tra kết quả Kling (10:04 2026-12-02)

- Đã kết nối Chrome qua `browser` subagent và quan sát tab `https://kling.ai/app/creations/grid?ac=11&project=956932410133463129` qua `screencast_start`/`screencast_stop`:
  - Trạng thái job: **đã gen xong** (hiển thị 1 video hoàn chỉnh trong `Default creation`, duration `00:10`, thumbnail khớp cảnh cặp đôi ngồi bàn; số dư credit `6`).
  - Bị chặn bước xem trước chi tiết & tải file vì MCP `chrome_devtools` trong `browser` subagent hiện chỉ bật 6 tool (`list_pages`, `close_page`, `get_css_styles`, `screencast_start`, `screencast_stop`, `set_logpoints`), tắt các tool tương tác (`select_page`, `take_snapshot`, `take_screenshot`, `click`, `evaluate_script`).
- Chưa tải được file về `generated/`, chưa probe `ffprobe` hay QC âm thanh/watermark/tỷ lệ. Chờ người dùng tải thủ công hoặc bật lại tool tương tác cho `chrome_devtools`.

## 2026-12-02 10:08–10:48 — Kiểm tra clip Kling tải về & chuẩn bị bộ prompt ep021 r04

- Người dùng đã tải file về `05_episodes/ep021-no-800-trieu/apprroved/kling_20261202_VIDEO_Static_med_2730_0.mp4` (`8,548,710` bytes, SHA-256 `d4b0d6275cefb7b7df6057ac362e4afa16b0ea960e3725b3dc01f2a29af9b85f`, `720×1280`, `24 fps`, `10.04s`, AAC `44.1 kHz` stereo, `-13.8 LUFS`).
- Kết quả đối chiếu `sh030 → sh040`: lời thoại tiếng Việt miền Bắc đúng nguyên văn (`00:01–00:04` My; `00:06–00:09` Thảo), đổi lượt nói mượt ở `~00:05`, diễn xuất/mặt/áo dài/bối cảnh giữ đúng frame `v002`. Nhược điểm: dính nhạc piano nền nhẹ dù prompt ghi `No music`, và góc dưới phải chồng watermark `KlingAI 4.0` lên `DreaminaAI` (kèm `AI` góc trên trái).
- Richard chốt hướng xử lý: chấp nhận crop bớt watermark ở hậu kỳ (đã test frame `657×1168` tại `(54, 38)` giữ 9:16 sạch watermark), **tắt tiếng gốc rồi lồng giọng sau**.
- Đã viết đủ bộ prompt chuẩn 5 shot (`input/prompts/sh010..sh050-image.txt` + `-motion.txt`) và gắn vào `episode.yaml`; đồng thời tạo 2 prompt Kling two-shot dùng lại frame `v002` (`kling-sh010-sh020-video-r04.txt`, `kling-sh050-video-r04.txt`) theo yêu cầu "Chuẩn bị prompt". Chưa tự ý di chuyển file trong `apprroved/`, chưa gen thêm frame/clip mới.

## 2026-12-02 — Gen các shot còn lại bằng Google Flow (ULTRA)

- Richard mở sẵn tab Flow và chỉ định tài khoản ULTRA; project riêng của tập: https://flow.google.com/project/4cd31fdd-6baf-4623-a481-acdd5d6c1f67 (project "Dec 02 - 13:31", lúc bắt đầu trống, đã upload frame two-shot Dreamina v002 đã duyệt + mặt My v002 + ref áo dài + mặt Thảo).
- Richard duyệt gen video luôn trong chat ("Duyệt mà, gen video đi") — không chờ duyệt frame riêng cho tập này.
- Frame dựng bằng sửa ảnh Nano Banana Pro trong project (0 credit), từ frame two-shot v002 + ref mặt: sh010 "Woman resting chin at table" (asset `19ccfe6a-9c45-4b4e-88f1-df345610ba33`); sh020 "Man sitting at cafe table" (asset `82faa21e-2e94-49df-8360-05db8759ae20`); sh050 "Woman sitting at cafe table".
- Gen video Frames trực tiếp, tắt Agent, Veo 3.1 Lite, dọc 9:16, 8s, 1 output/shot, 5 credit/shot (tổng 15, số dư 24,990 → 24,975): sh010 "Woman asking about marriage" → `generated/sh010-flow-veo31-lite-take001.mp4`; sh020 "Man talking about marriage" → `generated/sh020-flow-veo31-lite-take001.mp4`; sh050 "Woman speaking and drinking coffee" (asset `b9c2f356-967d-4f8b-8aa5-89ace31eeb9e`) → `generated/sh050-flow-veo31-lite-take001.mp4`. Cả 3 clip 720×1280, 24 fps, ~7.93s, đã ffprobe trên VM.
- Cùng sh030+sh040 (Kling, `apprroved/sh030_and_sh040.mp4`, 10.04s — đã ghi ở các mục 2026-12-02 phía trên) là đủ 5 shot thoại của r04.

## 2026-12-02/03 — Dựng bản thử v1–v7 trên VM, Richard duyệt v7

- Dựng tại VM `~/workspace/ep021-trial/` (master + SRT + `manifest.md` chi tiết từng version). Bản chốt = **master v7**: 26.40s, 1080×1920, 30 fps, loudness ≈ −14.4 LUFS. Thứ tự: sh010 0–3.20 · sh020 3.20–8.20 · Kling sh030+sh040 8.20–18.23 · sh050 18.23–24.85 · sh060 24.85–26.40. Hard cut toàn bộ.
- Âm thanh: sh010 tắt tiếng Veo, lồng clone ThaoMy (VieNeu clone-B, giọng `ThaoMy-TikTok-7708358466150108423`) câu "Bao giờ anh cưới em?" — Richard duyệt hình sh010 và lệnh lồng giọng này. sh020 lồng clone giọng nam lấy từ chính đoạn Kling sh040 (mẫu donor 6.50–9.35s của clip Kling, đăng ký trong phiên là `Thao-ep021-Kling`) theo lệnh Richard "lồng tiếng giống giọng Nam của sh030+sh040". Đoạn Kling giữ native (vẫn dính piano nhẹ — mục còn mở). sh050 giữ native (Richard: "shot cuối thì ok lấy native").
- Crop watermark 657×1168 tại (54,38) áp cho đoạn Kling, sh020, sh050, sh060: sạch watermark dưới; badge "AI" góc trên trái ở các đoạn đầu vẫn còn — mục còn mở.
- Tiếng cười (Richard chọn ứng viên 4 trong 4 bản nghe thử): "small group laugh" của tim.kahn, freesound 30045, **CC-BY 4.0 — khi đăng phải ghi credit**. Vị trí cuối: sau sh040 ở 17.50–18.70s; và tại shot phản ứng sh060 ở 24.85–26.40s (Richard lệnh dời từ vị trí cũ ở đoạn My nhấp nước sang chỗ Thảo bất ngờ, 2026-12-03).
- Phụ đề: burn-in boxed kiểu Remotion BasicCaptions (style tái tạo faithful — không tải được source element gốc từ remotion.dev) + SRT rời `ep021-trial-v4.srt`.

## 2026-12-03 — Thêm sh060 phản ứng + lên lịch đăng 19:00

- Richard phát hiện thiếu ảnh cuối Thảo ngạc nhiên (đúng nhịp đã ghi trong script r04). Gen sh060 trong cùng project Flow ULTRA: frame sửa từ frame sh020, video "Man staring in stunned silence" (asset `f8289b46-1e0a-4aeb-840e-da436ffdc24e`), Veo 3.1 Lite, 5 credit (24,975 → 24,970) → `generated/sh060-flow-veo31-lite-take001.mp4`. Khi dựng lấy đoạn raw 3.75–5.25s (1.5s), thay tiếng bằng im lặng.
- Richard lệnh cắt bớt đuôi đoạn My nhấp nước ở sh050 rồi cắt thẳng sang sh060 (đã áp: sh050 18.23–24.85).
- Richard duyệt v7 ("Ok ổn") và chốt lịch: **Facebook Reel Page "Chuyện Nhà Thảo My" ĐÃ LÊN LỊCH — xác minh state `scheduled`, 19:00 hôm nay 2026-12-03 (Asia/Saigon), scheduled_post_id `1247848354241321`**. TikTok @chuyennhathaomy: đang lên lịch 19:00 3/12 tại thời điểm ghi (15:13), chưa xác minh.
- Caption đã được Richard duyệt (dùng cho cả hai nền tảng):

> Mới quen một tuần đã đòi cưới 😳
> Quen 1 tuần My hỏi cưới, Thảo còn bảo phải tìm hiểu kỹ. Nghe "có khoản 800 triệu, cưới xong mỗi đứa một nửa" là đòi cưới luôn Chủ nhật. Ai ngờ 800 triệu đó là... nợ ngân hàng đòi cuối tháng 😂
> #ChuyenNhaThaoMy #HaiHuoc #AI
> Video được tạo bằng AI. Tiếng cười: "small group laugh" — tim.kahn (freesound.org), CC BY 4.0.

## 2026-12-03 — Đổi số tập theo lệnh Richard: ep021 → ep018

- Richard lệnh đánh số lại: tập này `ep021-no-800-trieu` → **`ep018-no-800-trieu`**; các tập bị dịch số tương ứng: `ep018-don-hang-bi-an` → `ep019-don-hang-bi-an`, `ep019-em-co-ten-roi` → `ep020-em-co-ten-roi`, `ep020-ai-moi-la-chu-nhan` → `ep021-ai-moi-la-chu-nhan`. Đã đổi tên thư mục + `episode_id` trong `episode.yaml` + tiêu đề H1 `script.md` của cả 4 tập, và `episode_id` trong `edit/manifest.yaml` của tập này.
- Các nhắc tới số tập cũ trong các mục work-log phía trên và tài liệu lịch sử được giữ nguyên như bằng chứng lịch sử, không viết lại.

## 07/12/2026 — Dọn backup theo yêu cầu Richard

- Đã xóa 1 file dư (6148 byte). Danh sách, SHA-256 và lý do từng file tại `00_docs/cleanup-all-episodes-2026-12-07.json`.
- Giữ nguồn/frame đang khai báo, clip nguồn take chọn ở độ phân giải cao và bản lồng cần dùng, hồ sơ chữ và nguồn dùng chung. Phần chưa xác minh giữ lại theo danh sách trong báo cáo.
- Đường dẫn lịch sử ở manifest/lệnh dựng/báo cáo được giữ để truy vết; tài sản đã dọn tra theo inventory, không tự khôi phục.

## 08/12/2026 — Xác nhận đăng và dọn master

Richard xác nhận ep018 đã đăng trong chat 08/12 (URL bài đăng chưa đối soát). Master delivery/master-v7.mp4 đã xóa theo policy backup 02/12, hash/size ghi tại 00_docs/cleanup-2026-12-08.json; file "ep018-master-1080p-v2.mp4" trong delivery của ep019 (đặt tên theo số tập cũ trước renumber 03/12) cũng xóa cùng đợt.
