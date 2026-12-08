# ep017 — Bao Giờ Lấy Chồng — Work log

## 30/11/2026 — review kịch bản + rebuild hồ sơ

- 06:30: review kịch bản hằng ngày — verdict **CẦN SỬA**. 5 lỗi: sh020/sh030 nhét 2 lời vào 1 clip (câu hỏi tưởng tượng của cô Hai + câu đáp của My + "Tôi tập nói:"); cả 3 motion prompt phạm luật cấm chữ ("Không phụ đề. Không chữ trên màn hình."); hook yếu + không có cú chốt; tập Tết mà không có gì Tết trên hình; sh020 CU trong gương rủi ro continuity. Lỗi nhỏ: sh010 9 từ/sh020 10 từ dưới sàn 12 từ; tuổi ghi 25 thay vì 26; image prompt sh020/sh030 không khóa nền; script/manifest mâu thuẫn nhau và mâu thuẫn luật giọng hiện hành (VieNeu); chưa có wardrobe.md/work-log.md; location phòng khách chưa duyệt; target 24s ngắn nhất series.
- 07:18: Richard duyệt hết ("Duyệt hết làm đi") + lệnh riêng về trang phục: "Lấy trang phục My tập trước đó luôn, đỡ phải upload".
- 07:19–: rebuild hồ sơ theo đúng 7 quyết định đã chốt (commit này):
  1. Thoại mới (đúng từng chữ): sh010 12 từ "Tết này về, cô Hai chắc chắn hỏi: Bao giờ lấy chồng?"; sh020 12 từ "Dạ chưa cô, con đang ế nhưng ế có chọn lọc ạ."; sh030 14 từ "Dạ con không kén, con chỉ cần anh ấy giàu, đẹp, ngoan thôi ạ."; sh040 MỚI 10 từ "Thôi, năm nay con về quê ăn Tết với mẹ." (My bỏ gương, nói thật lòng). Tổng 4 shot × 8s = 32s, target_duration_seconds 24 → 32.
  2. Motion prompt: xóa "Không phụ đề. Không chữ trên màn hình." khỏi cả 4 motion prompt (sh010–sh040); chỉ giữ "Không nhạc nền. Camera tĩnh." Đã grep kiểm chứng: không còn "phụ đề" hay "chữ trên màn hình" trong bất kỳ motion prompt nào.
  3. Image prompt cả 4 shot: tuổi 26; trang phục khóa cứng = set đầm hai dây len gân đỏ đô + cardigan (aff-0009, như ep016); bối cảnh khóa cứng phòng khách/sofa/ánh sáng ban ngày chép từ sh010; son đỏ vừa, móng tự nhiên không sơn; sh010 thêm cành đào nhỏ (chi tiết Tết nhẹ); sh020 giữ nguyên CU mặt trong gương (không đổi thành medium shot — kiểm tra gương lệch hay không ở bước frame sau).
  4. Giọng: bỏ hẳn VieNeu-TTS khỏi manifest + script; ghi theo luật hiện hành — giọng clone ThaoMy (preset ThaoMy, clone trên Colab); giữ tiếng gốc Veo chỉ khi đúng giọng nữ miền Bắc, còn không thì tắt hẳn tiếng gốc và lồng clone ThaoMy. Không ducking.
  5. Location: phòng khách, dùng lại phòng khách ep016; Flow project https://flow.google.com/project/32a1fa8f-d196-4f03-95db-decbfa184f07 (picker "Chọn dự án", không upload mới). Location đã duyệt theo lệnh "duyệt hết" 30/11.
  6. Affiliate: giữ mặc định không affiliate.
  7. Viết mới wardrobe.md + work-log.md (file này).
- Trang phục: bộ ep016 (aff-0009) THAY cho váy đỏ U&M aff-0010 ở ep017 — **aff-0010 dời sang ep18**.
- Trạng thái sau rebuild: editorial_status script_approved; 4 frame chưa có local (frame_status missing_local); validator mặc định exit 0.

## 30/11/2026 — khóa frame sh010 + sh020 đã duyệt

- 07:35: Richard duyệt cả 2 frame ("Duyệt").
- Khóa vào repo: copy byte-identical sh010-frame-v1.png + sh020-frame-v1.png vào input/frames/; SHA-256 sau copy khớp đúng 2 SHA đã xác minh (sh010 fe2521266259876c65111304c7157ae2a7cfa2d0213a8bca7739b7d5408bee66; sh020 ceb451af1b20b41058ae1daeed50e718d202292e510431dff21502e18a28a9e1). episode.yaml: first_frame + frame_status approved + approved_for_generation true cho sh010/sh020; sh030/sh040 vẫn missing_local. Validator mặc định exit 0.

## 30/11/2026 — khóa frame sh030 + sh040 đã duyệt

- 08:38: Richard duyệt cả 2 frame ("duyệt").
- Khóa vào repo: copy byte-identical sh030-frame-v1.png + sh040-frame-v1.png vào input/frames/ (cmp byte-identical OK); SHA-256 sau copy khớp đúng 2 SHA đã xác minh (sh030 a13194b9d18ac68f538a616bf3da7abb41b5ab377fbeccbd08c32056fafa5a25; sh040 172983e57b07f4206ebfa07635433dcc9853ba1c092276370ed884a56f7aa264). episode.yaml: first_frame + frame_status approved + approved_for_generation true cho sh030/sh040 theo đúng pattern sh010/sh020 (sha256 không ngoặc kép, flow_image_asset_id null). Cả 4 frame sh010–sh040 đều approved. Validator mặc định exit 0.

## 30/11/2026 — Richard chê mặt sh010 take001 + lệnh cắt 1.5s cuối, lồng clone

- 09:05: Richard xem sh010 take001: mặt "không giống lắm", lệnh cắt 1.5s cuối + lồng giọng clone ThaoMy (mute hẳn giọng gốc).
- Đã cắt + lồng xong, QC pass, chờ Richard nghe lại:
  - Video cắt 7.93s → 6.43s (190 frames → 154 frames, cắt 36 frames = 1.5s).
  - TTS clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4 session ep017-dub-sh010, đã stop): `~/workspace/colab-t4-test/ep017-dub-sh010/thaomy-ep017-sh010.wav` (4.40s, 48kHz mono).
  - Wordalign theo energy envelope (onset thật 1.60s; Whisper "Tết 1.08" là smear, không dùng): P1 1.60–2.40 (atempo 1.187), P2 3.50–4.85 (atempo 1.000), P3 5.70–6.40 (atempo 1.286). Native MUTE hẳn, không ducking, không bed nền.
  - File: `~/workspace/ep017-bao-gio-lay-chong-clips/sh010-clip-v1-dubbed.mp4` (720×1280, 6.43s, sha256 c95176a5378f30fff93d17c96067096638377f833baaee064f17fa3fbb036d16).
  - QC: Whisper base đủ 12 từ đúng thứ tự (4 lệch đồng âm là artifact Whisper; có prompt khôi phục đúng nguyên câu); corr per-channel vs native −0.05 tổng (âm, không rò; corr vs track clone đã căn = +1.000); F0 median 255 Hz khớp wav clone gốc 253 Hz; môi há đúng 3 đầu cụm; loudness −16.00 LUFS, TP −1.26 dB. Chi tiết: `wordalign-sh010/dub-qc-ep017-sh010.md` trong thư mục clip.
  - Lưu ý: bản lồng chỉ thay giọng, không sửa được mặt — nếu Richard vẫn chê mặt thì phải gen lại take khác.
- (Ghi chú này chưa commit — commit gom sau khi đủ 4 clip.)

## 30/11/2026 — kiểm tra sau reset 10:05 (cron ep017-gen-sh010-sh020-after-reset) — ĐỦ 4 CLIP, KHÔNG GEN THÊM

- Kiểm tra Flow project CNTM · EP016 · Last Christmas (acc tinphim2016@gmail.com, PLUS), 10:07–10:12:
  - **Số dư: đúng 10 credit** (panel Flow + Google One activity đều ghi 10; "Tín dụng AI — 0"). **KHÔNG có reset credit ngày lúc 10:00** như dự kiến — panel ghi "Làm mới vào ngày mai" và reset tháng 09:32 ngày 3/12. Số dư 40cr đọc lúc 08:45 là đúng (50 đầu ngày − 10 sh010), 3 clip sau trừ thêm 30 → còn 10. Log Google One ghi 4 lần trừ −10 sáng nay 08:42:37 / 08:54:00 / 08:59:27 / 09:05:38 (không ghi clip ID nên không gán giờ cho từng shot).
  - **Cả 4 clip ep017 đều đã có trong project** (đọc ID từ URL trang edit từng clip, khớp đúng ID buổi sáng): sh010 d9b1f9f9-1805-4673-b05e-b2bab2f47d44; sh020 54efc2fc-d2b0-4b35-a5b9-dee58d09b15e; sh030 1a4795c1-c6da-4b26-8cd7-fb7f7a40386d; sh040 aad6e8df-be8e-4eb8-a5c9-efb1b690a333.
  - File 1K đã về disk đủ 4 (`~/workspace/ep017-bao-gio-lay-chong-clips/sh0{10,20,30,40}-clip-v1.mp4`, 720×1280, 7.93s; sha256 sh020 5c00ac70…, sh030 c1e62afd…, sh040 26778b4c…); QC Whisper base buổi sáng: sh020 11/12 từ (thiếu "ạ" cuối), sh030 14/14, sh040 10/10; giọng nữ F0 198–224 Hz, không marker miền Nam.
- **Kết luận: KHÔNG gen clip nào thêm** (theo luật lịch: đủ 4 clip thì dừng; KHÔNG gen lại sh010). Số dư 10cr = vừa đủ gen lại đúng 1 take nếu Richard chốt clip nào chê mặt ("không giống lắm" ở 1 clip, chưa rõ clip nào — đang chờ cậu ấy chỉ rõ).
- Chưa ghi takes vào episode.yaml (takes vẫn []); ghi sau khi Richard chốt take nào dùng/chốt retake.

## Bước tiếp theo

- Cả 4 frame sh010–sh040 đã duyệt + khóa repo xong.
- Gen clip (Veo 3.1 Lite, 10cr/clip): lúc 07:38 30/11 kiểm tra Flow chỉ còn 10 credit nên chưa gen clip nào; đã đặt lịch kiểm tra lại lúc ~10:05 30/11 sau reset credit ngày, đủ credit thì gen sh010/sh020 trước (cron ep017-gen-sh010-sh020-after-reset). Lịch đăng: tập Tết, hợp dịp cận Tết, không vội đăng ngay trong tháng 12.

## 30/11/2026 — lồng clone ThaoMy cho sh030 + sh040 take001

- 14:30: Richard lệnh lồng giọng clone cho sh030 và sh040 ("sh030 và sh040 cũng cần lồng nhé"). Không cắt video — cả 2 giữ nguyên 7.93s (đuôi sh040 không cắt).
- Đã lồng xong cả 2, QC pass, chờ Richard nghe lại:
  - TTS clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4 session ep017-dub-sh030-040, đã stop — 1 session gen cả 2 câu): `~/workspace/colab-t4-test/ep017-dub-sh030-040/thaomy-ep017-sh030.wav` (5.28s) và `thaomy-ep017-sh040.wav` (3.68s), 48kHz mono.
  - sh030: wordalign theo energy envelope (P1 0.60–1.65 atempo 1.238, P2 2.20–4.25 atempo 1.195, P3 4.80–5.55 atempo 0.867 — ranh giới P2/P3 xác định bằng prompted Whisper vì energy mơ hồ ở 3.3–3.6s: "đẹp" 3.72–4.04 thuộc P2). File: `~/workspace/ep017-bao-gio-lay-chong-clips/sh030-clip-v1-dubbed.mp4` (720×1280, 7.93s, sha256 a1e9e0f74f70faed15e4783460a7b88da71504cbd725d92cf256c43560a3edde). QC: Whisper có prompt khôi phục đúng 14 từ (không prompt có 5 lệch đồng âm là artifact Whisper); corr per-channel vs native tổng −0.005/−0.006 (không rò; corr vs track clone đã căn = +1.000); F0 median 231 Hz khớp wav clone gốc 233 Hz; môi há đúng 3 đầu cụm; loudness −16.43 LUFS (gain cap +3.95 dB để peak 0.980, không clip).
  - sh040: wordalign theo energy envelope (P1 0.35–0.65 atempo 1.167, P2 1.10–3.15 atempo 1.220). File: `~/workspace/ep017-bao-gio-lay-chong-clips/sh040-clip-v1-dubbed.mp4` (720×1280, 7.93s, sha256 6099ac5ff0899aa536d9ba09d32cfd35f5531cca401055db0943ab463ec4673e). QC: Whisper không prompt đủ 10/10 từ (chỉ Tết→tếp nhầm thanh điệu); corr per-channel vs native tổng +0.003/+0.002 (không rò; corr vs track clone đã căn = +1.000); F0 median 276 Hz khớp wav clone gốc 274 Hz; môi khớp tương đối theo cụm (frame 1.20s mắt nhắm là chớp mắt đầu cụm, 2.00s miệng há giữa cụm); loudness −16.00 LUFS, TP −0.45 dB; đuôi ~4.9s lặng sạch.
  - Native MUTE hẳn cả 2 clip, không ducking, không bed nền. Chi tiết: `wordalign-sh030-040/dub-qc-ep017-sh030-sh040.md` trong thư mục clip.
- (Ghi chú này chưa commit — commit gom sau khi đủ 4 clip.)

## 30/11/2026 — Richard nghe sh020 take002, lệnh lồng giọng clone

- 14:30: Richard nghe sh020 take002: "Giọng này cần lồng nhé" — lồng giọng clone ThaoMy (mute hẳn giọng gốc). Video giữ nguyên 7.93s, KHÔNG cắt.
- Đã lồng xong, QC pass, chờ Richard nghe lại:
  - TTS clone ThaoMyVeo (VieNeu v3 Turbo, Colab T4 session ep017-dub-sh020, đã stop): `~/workspace/colab-t4-test/ep017-dub-sh020/thaomy-ep017-sh020.wav` (4.72s, 48kHz mono). Lưu ý: lúc tạo session lần đầu bị "Allocation refused" vì session T4 của worker lồng sh030/sh040 đang chiếm slot free (chỉ 1 VM/lúc) — chờ slot trống rồi tạo lại thì được ngay.
  - Wordalign theo energy envelope (onset thật 1.15s; Whisper "Dạ 0.84" là smear, không dùng): P1 1.15–2.10 (atempo 1.053), P2 2.45–3.35 (atempo 0.944), P3 3.75–5.20 (atempo 1.207). Native MUTE hẳn, không ducking, không bed nền.
  - File: `~/workspace/ep017-bao-gio-lay-chong-clips/sh020-clip-v2-dubbed.mp4` (720×1280, 7.93s, sha256 1fe159fc33ee528c94eec38776367127cdd3356ebf93625d3b01dccb4c7a39ed).
  - QC: Whisper base đủ 12 từ đúng thứ tự (3 lệch đồng âm là artifact Whisper; có prompt khôi phục đúng nguyên câu); corr per-channel vs native −0.006 tổng (không rò; corr vs track clone đã căn = +1.000); F0 median 233 Hz khớp wav clone gốc 232 Hz; môi há đúng 3 đầu cụm; loudness −17.96 LUFS, TP −0.22 dB (gain +1.30 dB, giới hạn bởi peak TTS 0.845). Chi tiết: `wordalign-sh020/dub-qc-ep017-sh020.md` trong thư mục clip.
  - Lưu ý: bản lồng chỉ thay giọng, không sửa được mặt — mặt take002 vs take001 vẫn do Richard quyết.
- (Ghi chú này chưa commit — commit gom sau khi đủ 4 clip.)

## 30/11/2026 — Richard duyệt 4 bản lồng, lệnh ghép master ("ok đó" + "ghép lại đi", 14:40)

- Take chốt: sh010 take001 dubbed (6.43s, đã cắt 1.5s đuôi theo lệnh 09:05), sh020 take002 dubbed (7.93s), sh030 take001 dubbed (7.93s), sh040 take001 dubbed (7.93s). Cả 4 lồng clone ThaoMy, native MUTE hẳn, QC pass. Đã ghi vào episode.yaml (sh020 take001 rejected_editorial, file null).
- Validator: đã sửa từ trước (commit 0b4f13c — stage edit chấp nhận engine Colab-TTS-clone + voice_preset ThaoMy, không bắt VieNeu-TTS/mute_veo_native global nữa). Validator mặc định + --stage edit đều exit 0 trước khi dựng.
- Master 1080p XONG 30/11 (delivery/ep017-master-1080p.mp4 sha 554680e2…, 1080x1920 30fps, 27.40s, -15.51 LUFS, TP -0.99 dB; SRT 4 cues sha 94126a28…, khớp script 100%). Script: edit/build_master_ep017.py (adapt từ ep016).
- Crop thống nhất crop=594:1056:63:0 (720p → 1080x1920, x1.818): loại chữ "Veo" y~1255-1275, pill "AI" (sh020) y~1215-1260, sao Gemini (đỉnh cao nhất y~1120, sh030 tay áo) — margin 64px. Đã kiểm tra bằng mắt 4 corner crop (edit/build1080p/corner-*.png): sạch, không còn chữ/pill/sao. Chỉ mất 63px hai bên + 224px đáy (sofa/sàn, gấu váy, đỉnh gương tay sh040).
- Trims: sh010 6.43s (file đã cắt sẵn), sh020 6.30s (thoại hết 5.20 + 1.1s beat), sh030 6.65s (thoại hết 5.54 + 1.11s beat; thực tế segment 6.67s do làm tròn frame 30fps), sh040 7.93s ĐẦY ĐỦ — KHÔNG cắt đuôi (thoại hết 3.06s, còn ~4.9s đuôi mặt trôi sang cười rộng; nit để Richard quyết sau khi xem master).
- Phụ đề Boxed Remotion (accent #F59E0B), render chunk ≤287 frames, concurrency 1 (3 chunk: 9.57/9.57/8.27s, mean frame 138/104/106 — không đen). Whisper base trên assembly: đủ 48 từ đúng thứ tự (12/12/14/10). LƯU Ý: lần build 1 đã kill giữa chừng vì phát hiện Whisper (không prompt) gộp "thôi ạ" sh030 thành 1 từ "thuêa.", khiến leading-grunt fix chèn nhầm "Dạ" và 14 từ sh030 lệch 1 vị trí — đã sửa bằng SPLITS ("thuêa." → "thôi"+"ạ", span chia đôi 17.76-18.00/18.00-18.24) rồi build lại từ đầu; lần 2 alignment sạch (split log trong build-log-2026-11-30-run2.txt).
- Laugh Track 1 (Freesound LittleRainySeasons, CC BY) sau cú chốt sh040: từ cuối "mẹ." hết 22.55s, laugh nghe từ ~22.70s, kết ~24.54s, video 27.40s. Mix bằng numpy, KHÔNG adelay. QC per-channel: RMS L=R=0.1347, ratio 1.00, L-R/L+R = 0.000, envelope corr 1.000 — không leak 1 kênh.
- QC master: Whisper base trên final nghe 47 từ (thiếu 1 do "thôi ạ" lại gộp thành "thuêa." — artifact Whisper trên giọng clone đã biết; caption burn-in đã split đúng, SRT khớp script 100%); loudness -15.51 LUFS / TP -0.99 dB; 19 điểm frame mean 102–139 (không frame đen); contact sheet edit/build1080p/qc-contact.png (mids + cut frames) đã xem: caption highlight đúng từ (sh030 "GIÀU," amber), framing/cắt sạch. Nit nhỏ: caption sh010 ("GIỜ LẤY CHỒNG?") còn hiện ~0.4–0.8s sau từ cuối (6.39s → mất hẳn trước 7.2s), hết trước khi sh020 nói (7.59s) — không chồng thoại mới, không cần rebuild (cùng hành vi Boxed như master ep016 đã duyệt).
- Nit đuôi sh040 (CHƯA QUYẾT): thoại hết 3.06s, đuôi ~4.9s mặt trôi sang cười rộng + gương tay phản chiếu đổi (vệt tối → trắng trơn). Đã dựng đủ 7.93s theo lệnh — Richard quyết sau khi xem master (cắt đuôi hay giữ).
- CHỜ Richard duyệt master preview. Tập Tết, lịch đăng cận Tết, không vội đăng trong tháng 12. Không affiliate.

## 30/11/2026 — Richard lệnh cắt đuôi sh040 ("cắt đuôi đi cho tự nhiên", 15:16)

- Trim sh040 từ 7.93s xuống 5.60s, rebuild lại master bằng đúng edit/build_master_ep017.py (chỉ đổi trim sh040; không gen clip, không lồng lại, không đổi take).
- Master mới: delivery/ep017-master-1080p.mp4 sha 74516aef…, 1080x1920 30fps, 25.10s (nominal 24.98s, +0.12s làm tròn frame như lần trước), -15.40 LUFS, TP -0.99 dB. Từ cuối "mẹ." hết 22.55s, Laugh Track 1 nghe ~22.70s, kết ~24.54s, video kết 25.10s — còn 0.56s sau laugh, chỉ cắt phần im lặng chết sau đó.
- SRT ghi đè: 4 cues, nội dung khớp script 100%; chỉ cue 3 bắt đầu 13.40s thay vì 13.46s (Whisper re-run refine lại 0.06s), cue cuối vẫn kết 22.55s.
- Alignment sạch: Whisper base trên assembly đủ 48 từ đúng thứ tự (12/12/14/10); split "thuêa." → "thôi"+"ạ" sh030 áp dụng đúng (17.74-17.99 / 17.99-18.24, log build-log-2026-11-30-trim-sh040.txt), lỗi build lần 1 không quay lại.
- QC master mới: Whisper base trên final nghe 47 từ (thiếu 1 do "thôi ạ" lại gộp "thuêa." — artifact Whisper trên giọng clone đã biết, giống master trước; caption burn-in đã split đúng); frame mean 19 điểm 102–139, không frame đen; laugh per-channel RMS L=R=0.1361, ratio 1.00, envelope corr 1.000 — không leak 1 kênh; contact sheet edit/build1080p/qc-contact.png đã xem: caption highlight đúng từ, không chồng lấn; frame cuối 24.9s mặt cười mắt nhắm, không caption, kết tự nhiên sau laugh (không cắt giữa chừng tiếng cười).
- CHỜ Richard duyệt master đã cắt đuôi. Tập Tết, lịch đăng cận Tết, không vội đăng trong tháng 12. Không affiliate.

## 30/11/2026 — Bộ đăng (publish kit) soạn xong, chờ Richard duyệt caption + bìa

- File `delivery/ep017-publish-kit.md` (DRAFT, chưa khóa): 2 caption đề xuất theo mẫu ep011/ep012/ep014 (chính A "Ế nhưng ế có chọn lọc. 😌", dự phòng B "Tết này về, cô Hai hỏi: Bao giờ lấy chồng? 😌" + #chuyennhathaomy #phimnganai #haiviet); 3 bìa ứng viên đều là mặt Thảo My, trích từ master v2 bằng ffmpeg; pinned comment ngắn 3 dòng theo pattern 4 lớp; checklist hẹn đăng 16/12.
- Bìa ứng viên (1080×1920, đã xem bằng mắt + đo sáng, không khung đen):
  - A `delivery/ep017-cover-a-sh030-18.9s.jpg` (sha f5379c3c…, mean 102.5) — sh030 18.9s, mắt mở nhìn thẳng camera, cười nhẹ, KHÔNG phụ đề burn-in. Lưu ý: giữa sh030 (13.3s mắt nhắm, 15.7s cười rộng + phụ đề "CẦN ANH ẤY") không có khung sạch nên khung sạch nhất là 18.9s.
  - B `delivery/ep017-cover-b-sh020-9.4s.jpg` (sha cf583fae…, mean 126.0) — sh020 9.4s, mặt cười trong gương, miệng mở giữa câu "con đang ế". Lưu ý: có phụ đề burn-in "CON ĐANG Ế" ở mép dưới; khung cuối sh020 (12.4s) sạch phụ đề nhưng mắt nhắm.
  - C `delivery/ep017-cover-c-sh040-21.0s.jpg` (sha 22b47d8d…, mean 108.4) — sh040 21.0s, mặt chân thành, tay trái giơ lòng bàn tay. Lưu ý: có phụ đề burn-in "THÔI, NĂM NAY" ở mép dưới; khung cuối sh040 sạch phụ đề nhưng mắt nhắm cười rộng.
  - Mặt do Richard quyết — không tự chốt bìa.
- Lịch đã chốt với Richard 15:44: hẹn cả TikTok + Facebook vào 16/12 (cron `ep017-schedule-26-dec` chạy 16/12 19:30) → lên sóng 19:00 T7 26/12/2026. TikTok Studio chỉ hẹn tối đa 10 ngày nên không hẹn sớm hơn được.
- CHỜ Richard chọn caption + bìa → khóa kit → cron 16/12 hẹn theo kit; nếu kit chưa khóa thì không hẹn, báo lại.
- 2026-11-30 19:44: ĐÃ HẸN ĐĂNG TikTok + Facebook 1/12 19:00 (caption B + bìa C đã khóa, commit ee6c35a). TikTok video ID 7713943392303992070 (nhãn AI bật, bìa C custom). Facebook post ID 1478357724460243 (story-share bật; KHÔNG bật được nhãn AI trên web Business Suite — kiểm lại sau lên sóng). Cron kiểm chứng 19:20 1/12 đã đặt (ep017-verify-1-dec).

## 01/12/2026 — Kiểm chứng sau lên sóng 19:20 (cron ep017-verify-1-dec) — ĐÃ LÊN SÓNG CẢ 2 BÊN

- TikTok https://www.tiktok.com/@chuyennhathaomy/video/7713943392303992070 — LIVE: mở được (lúc hẹn trả 403, giờ mở bình thường), 25s, đăng "21m ago", create_time 1796126400 = 19:00 +07 đúng giờ hẹn. Caption B đúng từng chữ + hashtags, không link Shopee, không câu "Phim AI giải trí, nhân vật hư cấu". Bìa C đúng (tile profile + playback ~00:20: mặt My chân thành, tay trái giơ lòng bàn tay, burn-in "THÔI, NĂM NAY"). Nhãn AI CÒN BẬT trên bài live ("Creator labeled as AI-generated", góc trái dưới caption). Lúc kiểm tra: 1 like, 0 comment, 0 share.
- Facebook post ID 1478357724460243 — LIVE: Public (globe icon, "Shared with Public"), 0:25, phát được. Caption B đúng từng chữ + hashtags, không link Shopee, không câu "Phim AI...". Bìa C đúng (tile đầu Reels grid Page, sh040 tay giơ). NHÃN AI KHÔNG HIỆN trên bài live (các bài kề bên có tag "AI content"; chỉ ghi nhận, không kết luận lỗi — đúng như dự báo lúc hẹn: web Business Suite không có nút bật nhãn AI). LƯU Ý URL: link /reel/1478357724460243 báo "page isn't available" 2 lần (kể cả reload); reel mở được qua viewer https://www.facebook.com/reel/897204240116404 — ID 1478357724460243 có vẻ là post/feed ID, 897204240116404 là reel-viewer ID. Trước like: 0 like, 0 comment, 0 share; tile grid 5 views.
- Page like bài reel: ĐÃ LÀM sau khi xác minh lên sóng — 1 reaction ("Remove Like, 1 reaction"), reload vẫn giữ.
- publications.csv: cả 2 dòng ep017 chuyển scheduled → published, verified_at 2026-12-01, kèm bằng chứng kiểm chứng.
- CÒN VIỆC TAY CỦA RICHARD: (1) share reel TikTok lên story bằng tay; (2) đăng comment ghim (nội dung trong delivery/ep017-publish-kit.md): "Nói thật, ế có chọn lọc thì vẫn là ế — nhưng ế sang. 😌 / Tết này mọi người có bị hỏi 'bao giờ lấy chồng' không? / Tập sau My gặp ai, vote ở comment nhé."

## 07/12/2026 — Dọn backup theo yêu cầu Richard

- Đã xóa 1 file dư (15424005 byte). Danh sách, SHA-256 và lý do từng file tại `00_docs/cleanup-all-episodes-2026-12-07.json`.
- Giữ nguồn/frame đang khai báo, clip nguồn take chọn ở độ phân giải cao và bản lồng cần dùng, hồ sơ chữ và nguồn dùng chung. Phần chưa xác minh giữ lại theo danh sách trong báo cáo.
- Đường dẫn lịch sử ở manifest/lệnh dựng/báo cáo được giữ để truy vết; tài sản đã dọn tra theo inventory, không tự khôi phục.
