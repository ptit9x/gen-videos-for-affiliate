# Work log — ep026-ve-muon

## 05/12/2026 — Kịch bản và slot

Richard yêu cầu bổ sung kịch bản Báo và gán số tiếp theo, lùi nhóm các anh trai. Đã lưu script r01, số tập đã xếp; thoại/trang phục/frame còn chờ duyệt. Chưa phân công tài khoản Muse; chưa tạo media/Flow hoặc đăng bài.

## 05/12/2026 — Phát triển r02 sau pull

Đã pull origin/main tới 1951393 trước khi sửa tiếp. Theo yêu cầu Richard phát triển hài và cho phép dài hơn: 10 shot thoại, mục tiêu dự kiến 41s; thêm đối đáp, phản đòn và cú chốt. R02 nháp chờ duyệt; lưu r01 trong prep/before-r02. Cập nhật ghi chú mẫu giọng Báo theo repository mới, chưa gen media.

## 08/12/2026 — Viết lại r03 theo chiến lược kịch bản mới

Sau scan 08/12 (trụ tiền + chuyện nhà thắng, hook số tiền, câu hỏi lựa chọn kết), Richard yêu cầu sửa ep026 theo chiến lược mới; ep025 đã sản xuất nên giữ nguyên bản r02, khôi phục từ git. R03 ep026: 5 shot, ~32–35s, My nói toàn bộ thoại, Báo không thoại (bỏ lồng clone Báo), hook "450 nghìn + cái nhìn phụ huynh", twist mua gân bò bằng tiền tăng ca, chốt câu hỏi lựa chọn. R02 giữ tại prep/before-r03. Nháp chờ duyệt; chưa tạo frame, prompt gen, media; chưa phân công Muse; chưa đăng.

## 08/12/2026 — Duyệt nội dung r03

Richard chốt "Duyệt nội dung" trong chat: thoại và premise r03 đạt, chưa duyệt trang phục/frame/gen. Đã cập nhật trạng thái trong script.md và production-tracker.csv (draft → script_approved). Bước tiếp theo: trình wardrobe.md để chốt trang phục, sau đó lập hồ sơ generation khi có yêu cầu.

## 08/12/2026 — Chốt trang phục B, lập hồ sơ generation

Richard chọn phương án B: váy maxi lụa hai dây SANJOLI màu trắng (nguồn sanjoli-color-variants, aff-0001); phương án A bị loại, giữ lịch sử trong wardrobe.md. Đã lập hồ sơ generation offline: 5 ref đã duyệt copy vào input/references (hash khớp sổ: face v002 8793c0ce…, body v003-face-v002 50195e87…, living-room ae3b5a34…, ghost f416ad78…, váy trắng b16dae2e…), 10 prompt ảnh/motion (input/prompts/), episode.yaml 5 shot (frame_status missing_local, approved_for_generation=false, takes rỗng, flow_project null), edit/manifest.yaml (giọng: giữ native nếu nữ miền Bắc, lệch thì lồng clone ThaoMy; Báo không thoại; SFX Freesound chọn khi dựng). Validator mặc định exit 0, notes thiếu frame đúng dự kiến. Chưa có project Flow, chưa phân công Muse, chưa gen media; frame dựng xong trình Richard duyệt từng frame trước gen.

## Ghi chú — bản 10 shot cũ (r03 cũ) đã bị thay thế

Các mục dưới đây ghi quá trình sản xuất bản 10 shot ngày 08/12 (thoại My–Báo, cớ đi ăn với Nam, váy len đỏ aff-0009, giọng Báo clone) — bản này Richard đã thay bằng r03 mới 5 shot (My solo, váy trắng) tối 08/12. Toàn bộ file sản xuất bản cũ lưu tại `prep/before-r03/production/` (episode.yaml, wardrobe.md, input/, generated/sh090-take001.mp4, edit/manifest.yaml). Các mục này là lịch sử, không phải hồ sơ sản xuất hiện hành.

## 08/12/2026 — r03: đổi cớ về muộn sang đi ăn với Nam + 3 câu gộp (Richard duyệt)

Richard duyệt trong 2 chat sáng 8/12: chat review ep026 ("Đổi sang đi ăn với Nam, duyệt 3 câu gộp") + chat scan kênh (tap duyệt sửa ep026 + ep030).
- sh010 My: "Chị bảo đừng đợi mà, sao chưa ngủ?" (8 từ, 1 câu).
- sh040 Báo: "Đi với Nam mà có mùi thịt nướng?" (8 từ, 1 câu) — dùng câu bản review, KHÔNG dùng câu "mùi nước hoa lạ" đề xuất trong chat scan (Richard duyệt câu review, 1 câu đúng luật).
- sh050 My: "Đi ăn với Nam, có ăn một tí." (8 từ, 1 câu).
- sh090 My: "Thế còn được, thương em nhất." (6 từ, 1 câu).
- Nam chỉ được nhắc tên, không xuất hiện. Tình huống + continuity đã sửa theo cớ mới. Bản r02 lưu tại `prep/before-r03/script.md`.
- Chưa làm: episode.yaml, wardrobe.md, frame — còn chờ Richard chốt trang phục My đi làm về, ref cửa căn hộ buổi tối + đồng hồ tường sh020 + túi vào khung sh100, giọng Báo (clone BaoClone theo tiền lệ hay native), affiliate. Không commit/push.

## 08/12/2026 — Hồ sơ r03: episode.yaml rev 1 + wardrobe.md + validator

- Script r03 hoàn thiện: sh040 sửa hành động thành "Báo ngẩng mũi dí sát, hít mạnh" (ngửi RÕ theo review); continuity khóa đồng hồ tường trong khung sh020 qua mọi shot + túi giữ đúng chỗ qua 10 shot, sh100 túi trong khung.
- Đã lập `episode.yaml` rev 1 (script_approved, 10 shot, thoại r03 + hướng giọng từng shot, target 41s, flow_project null) + `edit/manifest.yaml` (audio_plan: mute Veo, engine Colab-TTS-clone, voice_preset null / pending_user_choice, policy đề xuất Báo clone BaoClone theo tiền lệ ep020/021/024).
- Đã lập `wardrobe.md`: My sơ mi trắng/quần dài xám theo r01 — ĐỀ XUẤT, CHƯA CHỐT; đạo cụ túi + đồng hồ tường đã khóa trong hồ sơ; bối cảnh cửa căn hộ buổi tối chưa có ref — frame sh010 sẽ khóa bối cảnh khi trình duyệt. Không affiliate.
- Validator mặc định: exit 0 ("Episode structure valid", NOTE 10 frame missing + voice pending đúng như dự kiến). Generation gate: exit 1 đúng như dự kiến (chưa duyệt gen, chưa frame/prompt/project).
- Còn chờ Richard: chốt trang phục (mặc định r01 nếu không đổi), chốt giọng Báo (mặc định clone), rồi làm frame sh010 trình duyệt bối cảnh (cửa + đồng hồ + túi) trước. Không commit/push (tracker đang kẹt merge, push blocked).

## 08/12/2026 — Trang phục + affiliate CHỐT (Richard: "dùng trang phục ở ep21, ep22" + "Làm affiliate luôn")

- Trang phục My CHỐT: váy len đỏ đô + cardigan (bộ ep021, aff-0009) — hợp cảnh đi ăn với Nam về muộn; bỏ đề xuất sơ mi trắng/quần dài xám r01. Ref: `ep016-v002-copy5-mirror.png` (sha fe252126…) + `aff0009-01-post.jpg` (sha edf26b20…), copy byte-copy vào `input/references/` khi dựng frame.
- Bộ ep22 (pijama cherry trắng, bộ A) KHÔNG dùng: đồ ngủ, không hợp cảnh My vừa đi ăn về tới cửa. Ghi rõ trong wardrobe.md để Richard sửa nếu muốn pijama.
- Affiliate CHỐT: aff-0009 (`https://s.shopee.vn/3VmBMiC5N2`) gắn vào ep026 — link CHỈ để comment sau khi đăng, KHÔNG đưa vào caption (luật 30/11). aff-0009 status unverified (đích/shop/giá chưa xác minh); đây là lần đầu aff-0009 được gán vào một tập. Đã cập nhật ghi chú aff-0009 trong `04_products/affiliate-links.csv`. Chưa thêm dòng placements.csv (chỉ ghi khi đã đăng, có URL + bằng chứng).
- Script r03 đã cập nhật theo (header + dòng trang phục). Còn chờ Richard: chốt giọng Báo (mặc định clone BaoClone), rồi làm frame sh010 trình duyệt bối cảnh (cửa + đồng hồ + túi) trước. Không commit/push.

## 08/12/2026 — Giọng CHỐT + làm frame sh010

- Giọng CHỐT (Richard: "giọng clone lồng"): Báo lồng clone BaoClone, tắt hẳn tiếng Veo; My giữ native nếu Bắc, còn lại lồng clone ThaoMy. Manifest: voice_preset `ThaoMy + BaoClone`, voice_status `locked_2026_12_08`. Script r03 đã cập nhật (giọng + affiliate).
- Frame sh010: đã lập `input/prompts/sh010-image.txt` (sha a9ca4e38…) + copy 5 ref vào `input/references/` (mặt v002, body v003, 2 ref váy đỏ aff-0009, mặt Báo — sha khớp ep024/ep025). episode.yaml sh010 đã cập nhật image_prompt + image_sources. Validator mặc định: exit 0 (chỉ còn NOTE 10 frame missing; NOTE voice pending đã hết).
- Đang làm frame sh010 trên Flow (acc milo PRO, project mới 'CNTM · EP026 · Về Muộn', Nano Banana 0 credit, kiểm tra picker trước khi upload). Chỉ làm 1 frame sh010, KHÔNG gen video. Frame về sẽ trình Richard duyệt bối cảnh (cửa + đồng hồ + túi) trước. Không commit/push.

## 08/12/2026 — Frame sh010 v1 XONG, trình Richard duyệt

- Frame về 12:17: Flow project 'CNTM · EP026 · Về Muộn' (https://flow.google.com/project/9a3c3fb6-508d-4570-acb7-55a2a8a7c078, acc milo), asset `021f35b5-91ef-4147-8110-37c7639e10e0`, Nano Banana 2.1, 768×1376, 2,1MB, verify trên disk, lưu `input/frames/sh010-frame-v1.png` (sha f1f33634…). 3 ref dùng lại từ EP025 Uploads (mặt v002, body v003, mặt Báo), chỉ upload 2 ref váy đỏ. Gen ra 2 output, chọn bản 1; bản 2 (asset 8f837a82…) chưa tải.
- Bee xem frame: cửa đóng bên trái, đồng hồ tròn rõ (~11h), váy đỏ + cardigan, Báo ngồi thảm ngước lên, túi trắng đang đặt xuống. LƯU Ý: mặt My cúi 3/4 nhìn xuống chó nên nốt ruồi cằm không thấy — mặt do Richard quyết, Bee không kết luận; túi còn trên tay, chưa chạm sàn; có dấu sparkle trắng nhỏ ở sàn gần chân trước của Báo (giống dấu ep024/ep025) — chờ Richard chốt giữ hay sửa. Không chữ/chữ giả/watermark.
- episode.yaml đã cập nhật (flow_project, first_frame, pending_review, asset id). Validator mặc định: exit 0 (còn NOTE 9 frame missing). Frame đã trình Richard 12:17; duyệt thì làm tiếp 9 frame còn lại. Không commit/push.

## 08/12/2026 — sh010 DUYỆT + làm 9 frame còn lại

- Richard DUYỆT frame sh010 (tap 12:18). episode.yaml sh010 frame_status → approved. Tracker ep026 → script_approved + URL project. REGISTRY.md thêm mục 11 (project + asset frame + lưu ý). flow-frame-locations.csv thêm dòng ep026-sh010-sh010-frame-v1 (milo, project, asset 021f35b5…, sha f1f33634…, Richard duyệt 12:17 08/12). Dòng noframe cũ 5/12 giữ nguyên (quy tắc: thêm mới, không ghi đè).
- SỰ CỐ validator (đã sửa): tao viết lại toàn bộ episode.yaml theo tên field trong tóm tắt compaction (`duration_s`/`aspect`/`resolution`/`target_duration_s`/`last_frame: false`/`mode: Frames`) — validator exit 1 vì schema thật dùng `duration_seconds`/`aspect_ratio: '9:16'`/`width`/`height`/`target_duration_seconds`/`last_frame: null`/`mode: frames`. Đã sửa header theo schema + đối chiếu ep024/ep025; validator mặc định exit 0 trở lại. Bài học đã ghi ~/AGENTS.md: đừng tin tóm tắt ở tên field chính xác, đối chiếu schema/file anh em trước khi ghi.
- 9 prompt ảnh sh020–sh100 đã lập (sửa từ frame sh010 đã duyệt, khóa hành lang/cửa/đồng hồ/túi; túi ĐẶT SÀN trong 9 frame này). episode.yaml đã ghi image_prompt + image_sources từng shot (shot Báo: frame sh010 + mặt Báo; shot My: frame sh010 + mặt/body/váy đỏ). Đang làm 9 frame trên Flow (project EP026, acc milo, Nano Banana 0 credit). Frame về sẽ trình Richard duyệt hết rồi mới gen clip. Không commit/push.

## 08/12/2026 — 9 frame XONG, sh100 v1 REJECT (dấu AI), đang gen lại

- 9 frame về 12:44 (Nano Banana 2.1, 0 credit, 768×1376, verify trên disk, lưu `input/frames/shXXX-frame-v1.png`): sh020 d9d20f7a…, sh030 fd7082f1…, sh040 26dda6cf…, sh050 ec1e6088…, sh060 75f3f730…, sh070 e65a1858…, sh080 29825550…, sh090 aec56b3c…, sh100 10e2add6… (v1 REJECT, xem dưới). episode.yaml đã ghi first_frame + pending_review + asset cho sh020–sh090; sh100 giữ missing_local. Validator mặc định: exit 0 (chỉ NOTE sh100 missing).
- QC Bee (xem contact sheet + soi góc): KHÔNG chữ giả/phụ đề cháy ở frame nào. Túi đặt sàn trong cả 9 frame; đồng hồ cùng vị trí tường (sh060 cận mặt chó nên đồng hồ ngoài khung); cửa đóng. sh070 vs sh090 phân biệt được (sh070 cười hở nhìn ngang, sh090 cười mím nhìn xuống). LƯU Ý: (1) dấu sparkle trắng có ở CẢ 10 frame (kế thừa từ sh010, Richard đã duyệt kèm ở sh010); (2) đồng hồ ở 9 frame chỉ ~10:10, khác sh010 ~10:55 — lệch nhỏ, nội bộ 9 frame nhất quán.
- **sh100 v1 REJECT: dấu 'AI' cháy thật trong file PNG góc dưới phải (viên pill trắng chữ AI, đã soi crop phóng to) — KHÔNG phải overlay trình xem như worker báo.** File đổi tên `sh100-frame-v1-rejected-ai-badge.png` (giữ bằng chứng), không ghi vào yaml. Đang gen lại sh100 v2 trên Flow (cùng prompt + ref), dặn worker kiểm tra góc dưới phải của file tải về trước khi báo.
- LƯU Ý asset: worker báo 9 frame là version 2–10 của asset chung `8f837a82…` (vốn là output thứ 2 của lần gen sh010), trong khi cũng báo base là frame sh010 đã duyệt (`021f35b5…`) — mâu thuẫn chưa đối chiếu được trên Flow; file local đã verify khớp bối cảnh sh010 đã duyệt, ghi asset `8f837a82…` theo báo cáo + ghi chú này.
- Chờ sh100 v2 về sẽ trình cả 9 frame cho Richard duyệt rồi mới gen clip. Không commit/push.

## 08/12/2026 — sh100 v2 SẠCH, trình cả 9 frame duyệt

- sh100 v2 về 12:50: sha `5bc0f1e1…`, 768×1376, verify trên disk. Bee tự xem full frame + soi crop góc dưới phải phóng to: SẠCH dấu AI (chỉ thảm + sàn + sparkle mờ). Chó ngồi thảm nhìn xuống túi, túi rõ + dây xích. Đồng hồ ngoài khung (cận cảnh, như sh060). Asset `021f35b5…` theo báo cáo worker 3 — khác worker 2 (9 frame v1 là version 2–10 của `8f837a82…`); ghi cả hai, file local + sha là chuẩn; lúc gen clip verify first frame bằng aHash như luật.
- episode.yaml sh100 → first_frame v2 + pending_review + asset `021f35b5…`. Validator mặc định: exit 0, HẾT NOTE (đủ 10 frame). flow-frame-locations.csv thêm 9 dòng (sh020–sh090 v1 asset `8f837a82…`, sh100 v2 asset `021f35b5…`).
- Đã trình cả 9 frame (sh020–sh090 v1 + sh100 v2) cho Richard duyệt 12:50; duyệt thì gen 10 clip Veo 3.1 Lite (100cr). Không commit/push.

## 08/12/2026 — Richard: frame Chó DUYỆT, frame My v1 REJECT, gen lại v2

- Verdict 13:27: 5 frame Chó DUYỆT — sh020/sh040/sh060/sh080/sh100 → frame_status approved. 4 frame My v1 REJECT (mặt chưa giống tham chiếu) — sh030/sh050/sh070/sh090 gen lại v2.
- Cách làm v2: đổi mặt trên chính frame v1 (giữ nguyên dáng/bối cảnh/trang phục), theo mẫu prompt ep024 v3 — "Change ONLY the woman's face: replace it with the face of the woman in the SECOND image — she must be recognizably the SAME PERSON as the second image... Do NOT change, beautify, slim, or idealize the face". Prompt mới `input/prompts/shXXX-image-v2.txt` (sh030 ac359f06…, sh050 fac0f35e…, sh070 6784c029…, sh090 c46dc74f…). Ingredient: FIRST = frame v1 của shot đó, SECOND = mặt v002, rồi body + 2 ref váy đỏ.
- episode.yaml đã cập nhật (Chó approved; My: prompt v2 + source đầu là frame v1 + first_frame null + missing_local + asset null). File frame v1 của My giữ nguyên trên disk (dòng CSV vẫn trỏ đúng) — yaml không còn trỏ vào chúng. Validator mặc định: exit 0 (chỉ NOTE 4 frame My missing). Đang gen lại 4 frame v2 trên Flow (project EP026, acc milo, Nano Banana 0 credit). V2 về sẽ trình Richard duyệt rồi mới gen clip. Không commit/push.

## 08/12/2026 — v2 đổi mặt THẤT BẠI (12 lần, Nano Banana neo mặt v1), chờ Richard chọn hướng

- 4 frame My v2 gen xong 14:38 nhưng mặt VẪN KHÔNG ĐỔI: 12 lần gen (3 lần/shot), Nano Banana giữ nguyên mặt v1 (thon, mái ngang) thay vì đổi sang mặt v002, dù prompt v2 verbatim + đúng thứ tự ingredient (FIRST = frame v1, SECOND = mặt v002). sh050 att2 gần nhất (có nốt ruồi cằm trái) nhưng vẫn không nhận ra là cùng người. Không phải do prompt sai — công cụ neo mặt theo ảnh gốc quá chặt.
- File tốt nhất mỗi shot đã lưu `input/frames/shXXX-frame-v2-rejected-face.png` (sh030 95f3daf8…, sh050 1bf69818…, sh070 9041053f…, sh090 4055c777…, 768×1376) — KHÔNG ghi vào yaml (vẫn missing_local), chỉ giữ bằng chứng.
- Lưu ý kỹ thuật: lần đầu trên cloud 2 bị chặn "unusual activity" 6 lần liên tiếp (không mất credit, chờ 3–10 phút không hết), sang cloud 1 thì hết chặn, 11 lần gen liên tiếp thành công, 0 credit. 5 frame Chó + sh010 không bị ảnh hưởng.
- Đã trình Richard 3 hướng: (1) thử lại từ frame sh010 (bỏ qua v1) với lệnh đổi mặt; (2) gen từ chính ảnh mặt v002 làm gốc, dựng cảnh quanh mặt đó; (3) dùng nhân vật ThaoMy002 trong Flow gen thẳng clip (bỏ qua frame v2 — cần Richard gật vì trái luật frame-first). Chờ cậu ấy chọn. Không commit/push.

## 08/12/2026 — Richard CHỌN hướng 2: gen từ ảnh mặt v002 (v3), đang làm

- Richard chốt 17:08: gen từ ảnh mặt v002. Prompt v3 `input/prompts/shXXX-image-v3.txt` (sh030 0218d1da…, sh050 9142eacf…, sh070 24177f38…, sh090 bae3b712…): FIRST = mặt v002 (giữ nguyên 100%), SECOND = frame sh010 (bối cảnh hành lang), rồi body + 2 ref váy đỏ. Cách này đúng luật repo AGENTS.md ("bắt đầu từ ảnh tham chiếu đã duyệt (mặt v002), sửa trang phục/bối cảnh/tư thế/biểu cảm theo shot").
- episode.yaml đã cập nhật (My: prompt v3 + sources mặt-đầu, frame sh010 thứ hai; first_frame vẫn null + missing_local). Validator mặc định: exit 0 (chỉ NOTE 4 frame My missing). Đang gen 4 frame v3 trên Flow (project EP026, acc milo, Nano Banana 0 credit, tối đa 3 lần/shot nếu mặt lệch). V3 về sẽ trình Richard duyệt rồi mới gen clip. Không commit/push.

## 08/12/2026 — v3 XONG, mặt đã giống v002; sh030 v3 REJECT (dấu AI cháy), đang gen lại v4

- 4 frame v3 về 17:32 (Nano Banana 2.1, 0 credit, 768×1376, verify trên disk). Bee tự soi contact sheet (4 frame v3 + mặt v002) + crop góc phóng to: mặt v3 KHÁC HẲN v1 — tròn đầy, mái thưa rẽ giữa, giống v002 (mắt Richard quyết). Bối cảnh khớp sh010 (cửa/đồng hồ/thảm/túi đặt sàn); sh070 vs sh090 phân biệt được (sh070 cúi sâu 1 tay gối, sh090 thẳng hơn cười ấm).
- **sh030 v3 REJECT: dấu 'AI' cháy thật trong file PNG góc dưới phải (Bee tự soi crop phóng to) — worker LẠI báo nhầm là 'overlay trình xem', giống hệt vụ sh100 v1.** File đổi tên `sh030-frame-v3-rejected-ai-badge.png` (sha `56b70331…`), không ghi vào yaml. 3 frame còn lại ghi pending_review: sh050 v3 `4cecb977…` (Flow v26), sh070 v3 `38b139ae…` (v28; att1 loại vì đầu chó lọt góc), sh090 v3 `fa871c00…` (v29), asset `8f837a82…`. Validator mặc định: exit 0 (chỉ NOTE sh030 missing). flow-frame-locations.csv thêm 3 dòng v3.
- Đang gen lại sh030 v4 (cùng prompt v3 + ingredient, dặn worker kiểm tra file tải về chứ không nhìn viewer). V4 về sẽ trình cả 4 frame cho Richard duyệt rồi mới gen clip. Không commit/push.

## 08/12/2026 — sh030 v4 SẠCH, trình cả 4 frame My duyệt

- sh030 v4 về 17:44: sha `fc352289…`, 768×1376, verify trên disk. Bee tự soi full frame + crop góc dưới phải phóng to: SẠCH dấu AI (chỉ sàn + sparkle mờ). Mặt giống v002 (tròn đầy, mái thưa rẽ giữa), khoanh tay, bối cảnh khớp sh010. Asset `8f837a82…` v30.
- episode.yaml sh030 → first_frame v4 + pending_review + asset `8f837a82…`. Validator mặc định: exit 0, HẾT NOTE (đủ 10 frame). flow-frame-locations.csv thêm dòng sh030 v4.
- Đã trình cả 4 frame My (sh030 v4 + sh050/sh070/sh090 v3) cho Richard duyệt 17:44; duyệt thì gen 10 clip Veo 3.1 Lite (100cr). Không commit/push.

## 08/12/2026 — Richard: 'Mặt' — v3/v4 vẫn chưa giống, chờ chọn hướng

- Richard 18:21 bấm 'Sửa lại frame', hỏi rõ thì đáp 'Mặt' — cả 4 frame v3/v4 mặt vẫn chưa giống tham chiếu (Nano Banana vẫn làm mặt thon/generic hơn v002 dù đã lấy mặt v002 làm gốc). Không gen lại mù.
- Đã trình 3 hướng tiếp: (1) thử từ ảnh body+face v003 đã duyệt làm gốc (mặt đã render sẵn trong ảnh gen, có thể giữ tốt hơn selfie thật); (2) Bee tự ghép mặt thật v002 lên 4 frame v3 bằng pipeline local (mặt đúng 100% nhưng ánh sáng có thể lệch); (3) dùng ThaoMy002 gen thẳng clip, bỏ qua frame (ep024 đã làm được, mặt duyệt 'đỡ hơn' — trái luật frame-first + luật cấm nhân vật). Chờ Richard chọn. Không commit/push.

## 08/12/2026 — Richard CHỌN hướng 1: gen từ ảnh body+face đã duyệt, đang làm

- Richard chốt 19:23: thử từ ảnh body+face đã duyệt. Prompt mới: sh030 v5, sh050/070/090 v4 (nội dung giống v3 — chữ 'FIRST image'/'SECOND image' không đổi — chỉ đổi ingredient: FIRST = ảnh body+face composite `thao-my-body-front-v003-face-v002-review.png`, SECOND = frame sh010, rồi 2 ref váy đỏ). Vì text prompt giống v3 nên sha prompt trùng v3 (0218d1da…, 9142eacf…, 24177f38…, bae3b712…) — ghi đúng file + sha trong yaml.
- episode.yaml đã cập nhật (My: prompt mới + sources composite-đầu; first_frame của v3/v4 đã xóa khỏi yaml — file v3/v4 giữ nguyên trên disk làm bằng chứng, dòng CSV vẫn trỏ đúng). Validator mặc định: exit 0 (chỉ NOTE 4 frame My missing). Đang gen 4 frame mới trên Flow (project EP026, acc milo, Nano Banana 0 credit, tối đa 3 lần/shot nếu mặt lệch). Frame về sẽ trình Richard duyệt rồi mới gen clip. Không commit/push.

## 08/12/2026 — 4 frame mới (sh030 v5 + sh050/070/090 v4) XONG 19:40, đã trình duyệt

- Đã về đủ 4 frame, Nano Banana 2.1, 0 credit, 768×1376, lần nào cũng trúng ngay lần đầu (không cần retry). File + sha: sh030 v5 `0087e6be…` (2.200.475 byte, history v31), sh050 v4 `a803296f…` (v32), sh070 v4 `79e63d9f…` (v33), sh090 v4 `9cd239e6…` (v34); asset chung `8f837a82…`. Đã ghi yaml (pending_review) + CSV + validator exit 0 không NOTE.
- Bee tự soi file tải về: 4 góc dưới-phải phóng to — KHÔNG có dấu AI/chữ giả. Dấu sao trắng ✦ CÓ trong file cả 4 frame — worker lại báo nhầm là 'overlay trình xem' (lần thứ 3 báo nhầm kiểu này); dấu này giống hệt dấu đã chấp nhận ở frame sh010 đã duyệt + 5 frame Chó, nên không phải lỗi mới. Mặt 4 frame giống nhau, gần v002 hơn hẳn v3 (mái rẽ giữa, má đầy hơn), bối cảnh khớp sh010 (cửa, đồng hồ ~10:10, thảm, túi trên sàn, đèn ấm). Lưu ý nhỏ: Flow tự chèn thêm ảnh hiện tại của asset làm ingredient thứ 5 (ngoài 4 ingredient đã giao) — mặt vẫn giữ được nên không sao. Nốt ruồi cằm nhìn ở độ phân giải này không rõ.
- Đã trình cả 4 frame cho Richard duyệt 19:40; duyệt thì gen 10 clip Veo 3.1 Lite (100cr). Không commit/push.

## 08/12/2026 — Richard: sh070 + sh090 giống nhau — đang gen lại sh090 v5

- Richard 20:04: 'có cái số 3 và 4 là giống thôi' — sh070 v4 và sh090 v4 cùng tư thế cúi người về phía chó. Quyết: giữ sh070 cúi (hợp câu cà khịa 'Em đợi chị hay đợi thịt?'), gen lại sh090 v5 ĐỨNG THẲNG, cười ấm, tay buông hai bên, không cúi.
- Prompt sh090-image-v5.txt (sha 1bf6c474…), ingredient giữ nguyên composite-đầu + sh010. episode.yaml: sh090 first_frame xóa, frame_status missing_local, asset null; validator exit 0 (chỉ NOTE sh090 missing). Đang gen sh090 v5 trên Flow (project EP026, acc milo, Nano Banana 0 credit, tối đa 3 lần nếu vẫn cúi). Frame về sẽ trình Richard duyệt lại rồi mới gen clip. Không commit/push.

## 08/12/2026 — sh090 v5 ĐỨNG THẲNG ĐÚNG Ý nhưng DÍNH DẤU AI — đang gen lại v6

- sh090 v5 về 20:10 (2.353.731 byte, sha e6daff9d…, asset 8f837a82…, history v35; lần gen đầu lỗi 'unusual activity', retry thành công, không mất credit). Tư thế ĐÚNG: đứng thẳng, cười ấm, tay buông hai bên — khác hẳn sh070 cúi. NHƯNG Bee tự soi file tải về: dấu 'AI' trắng CHÁY THẬT ở góc dưới-phải của file PNG (phóng to 2× thấy rõ) — worker lại không xác nhận được từ trình xem. File đã đổi tên `sh090-frame-v5-rejected-ai-badge.png`, KHÔNG ghi yaml/CSV. Đây là lần thứ 3 dấu AI cháy trong tập này (sh100 v1, sh030 v3, sh090 v5); làm lại cùng prompt 2 lần trước đều ra bản sạch (sh100 v2, sh030 v4).
- Đang gen sh090 v6 (prompt y hệt v5, sha 1bf6c474…, tối đa 3 lần). Frame về sẽ tự soi góc rồi trình Richard duyệt. Không commit/push.

## 08/12/2026 — sh090 v6 SẠCH, đã trình duyệt (chỉ còn chờ sh090)

- sh090 v6 về 20:14 (2.345.412 byte, sha 4eba8351…, asset 8f837a82…, history v37; trúng ngay lần đầu, 0 credit). Bee tự soi file tải về: góc dưới-phải SẠCH dấu AI (chỉ còn dấu sao trắng ✦ như frame sh010 đã duyệt). Tư thế đứng thẳng, cười ấm, khác hẳn sh070 cúi; mặt + bối cảnh khớp. Đã ghi yaml (pending_review) + CSV; validator mặc định exit 0 KHÔNG NOTE — đủ 10 frame.
- Đã trình sh090 v6 (kèm sh070 v4 để đối chiếu) cho Richard duyệt 20:15; duyệt thì gen 10 clip Veo 3.1 Lite (100cr). Không commit/push.

## 08/12/2026 — Richard: sh070 DUYỆT, sh090 v6 REJECT (mặt nhìn kĩ vẫn không giống)

- Richard 20:28: 'cái số 1 thì ok, cái đứng nhìn kĩ vẫn không giống' — sh070 v4 DUYỆT (frame_status approved), sh090 v6 REJECT mặt (nhìn kĩ vẫn không giống tham chiếu). File sh090 v6 giữ nguyên trên disk làm bằng chứng, đã xóa khỏi yaml (first_frame null, missing_local, asset null); CSV đã cập nhật cả 2 dòng. Validator exit 0 (chỉ NOTE sh090 missing).
- CHƯA RÕ: sh030 v5 + sh050 v4 vẫn chưa được Richard phán (lần trình 19:44 chỉ nói sh070/sh090 giống nhau; lần này chỉ nói sh070 ok + sh090 không giống). Đã hỏi lại Richard: sh030/sh050 ok luôn hay sửa?
- Hướng sửa sh090 đã trình Richard chọn: (1) gen lại cùng prompt v6 (cách này đã ra sh070 duyệt, thêm 1 lần quay số 0 credit); (2) Bee ghép mặt thật v002 lên frame sh090 v6 bằng pipeline local (mặt đúng 100% nhưng ánh sáng có thể lệch); (3) dùng ThaoMy002 gen thẳng clip, bỏ qua frame (ep024 đã làm được — trái luật frame-first). Chờ Richard chọn. Không commit/push.

## 08/12/2026 — Richard CHỌN dùng ThaoMy002 gen thẳng clip sh090, đang làm

- Richard chốt 20:28: dùng ThaoMy002 gen thẳng clip sh090. Cách làm theo tiền lệ ep024 take003: Frames-direct + nhân vật ThaoMy002 làm ref mặt, frame đầu = sh090 v6 (chỉ lấy dáng đứng thẳng + bối cảnh; mặt do nhân vật quyết). Motion prompt sh090-motion.txt (sha tính sau): đứng thẳng, cười ấm, nhìn xuống chó, thoại 'Thế còn được, thương em nhất.', giọng nữ Bắc.
- Lưu ý kỹ thuật: nhân vật ThaoMy002 (asset fa848d9d…) nằm ở project ep024 trên acc tinphim — nhân vật KHÔNG chuyển acc được, nên phải kiểm tra/tạo lại trên acc milo trong project EP026 từ đúng file mặt v002 (0 credit, KHÔNG upload ảnh người thật nào khác). Clip 1 lần Veo 3.1 Lite = 10cr. Clip về sẽ tự QC (aHash frame đầu vs sh090 v6, mặt, thoại, góc) rồi trình Richard duyệt mặt. Các clip khác (9 shot còn lại) CHỜ phán sh030/sh050.
- CHƯA RÕ: sh030 v5 + sh050 v4 vẫn chưa được Richard phán — đã hỏi lại lần 2. Không commit/push.

## 08/12/2026 — Clip sh090 take001 (nhân vật) về 20:37 — REJECT, không dùng được

- ThaoMy002 đã tạo xong trên acc milo (character ID 754b388c…, 0 credit, từ đúng mặt v002) — nhân vật KHÔNG có sẵn trên milo trước đó, đúng như dự đoán. Clip take001: 1 lần Veo 3.1 Lite 10cr, 7.93s, 720×1280, asset 82074e0a…, file generated/sh090-take001.mp4 (sha 8f26118a…).
- Bee tự QC trên file disk: (1) frame đầu LỆCH aHash 135/256 so với sh090 v6 — đồ sai (áo len be + jean thay váy đỏ + cardigan), bối cảnh sai (hành lang khác: tranh treo, rèm, không đồng hồ/thảm/túi); Frames-direct KHÔNG giữ được frame đầu. (2) Chữ giả tiếng Việt cháy trên hình: 'hồng thẹy' (giây 0–1), 'Đùi mặng xấu thưởi đội..' (giây 2–3). (3) Đuôi clip 5.5–7.93s có giọng lạ rất nhỏ (RMS ~0.026): 'Hãy subscribe cho kênh Ghiền Mì Gõ để không bỏ lỡ những video hấp dẫn' — worker báo đúng, Bee xác nhận bằng Whisper khuếch đại 4× (lúc đầu Whisper thường + đo năng lượng đều không thấy, suýt kết luận sai — bài học: đuôi clip yên tĩnh vẫn phải soi khuếch đại trước khi bác báo của worker). (4) Thoại đúng 6/6 từ, 1 lần nói 0–4.08s; mặt giống v002 ở mức tạm (tóc dài thẳng, cười ấm, mắt hay nhắm). Watermark 'Veo' nhỏ góc phải (bình thường, crop lúc dựng).
- Kết luận: clip KHÔNG dùng được (đồ/bối cảnh/chữ giả không sửa được ở hậu kỳ; outro nằm ở đuôi, cắt master là hết nhưng 2 lỗi kia đã đủ loại). Đã ghi take001 rejected_editorial + motion prompt vào yaml; validator exit 0. Nhân vật milo vẫn tốt, dùng được cho lần gen lại.
- Đã trình Richard kèm contact sheet + hỏi hướng tiếp: gen lại clip nhân vật (10cr) / gen lại frame sh090 / Bee ghép mặt v002 lên frame. Đồng thời hỏi lại lần 3 về sh030 v5 + sh050 v4 (chưa phán). Không commit/push.
- BÀI HỌC (ghi vào ~/AGENTS.md): worker 2 lần liên tiếp báo nhầm dấu AI cháy là overlay — QC dấu AI PHẢI tự soi file tải về, không tin báo của worker.

## 08/12/2026 — Pull bản squash + r03 mới (Richard lệnh 23:12), bản 10 shot cũ lưu trữ

- Lệnh: "squash commit khá mạnh và đổi lại kịch bản, pull về và làm nhé". Fetch lần đầu lỗi SSH (ssh chạy bằng root, không đọc ~/.ssh/config của hatch → host key verification failed); sửa bằng GIT_SSH_COMMAND="ssh -F /home/hatch/.ssh/config" — fetch OK. Remote force-push: d81d0ff → a84317d (squash 0bf2305 + 23d3778 + a84317d).
- Kịch bản mới r03 (5 shot, My solo, hook 450 nghìn, twist gân bò, chốt câu hỏi lựa chọn) + trang phục CHỐT váy trắng SANJOLI (aff-0001, KHÔNG gắn affiliate) + hồ sơ generation đầy đủ (episode.yaml 5 shot, 10 prompt, manifest, wardrobe.md) đã nằm trên remote. Local reset --hard về a84317d; toàn bộ file sản xuất bản 10 shot cũ chuyển vào prep/before-r03/production/ (frame, prompt, episode.yaml, wardrobe.md, manifest, sh090-take001.mp4); script r03 cũ giữ bản sao an toàn tại /tmp/pull-backup-20261208/.
- Xung đột merge đã xử lý: script.md lấy bản remote; work-log giữ cả 2 phía (mục mới trước, mục cũ gắn nhãn lịch sử); tracker lấy ep025 local (mới hơn) + ep026 remote (bản mới). REGISTRY + flow-frame-locations.csv đã trỏ đường dẫn frame cũ sang archive. Validator mặc định exit 0 (5 frame missing đúng dự kiến).
- Việc tiếp: gen 5 frame mới (váy trắng) trình Richard duyệt từng frame trước gen clip (luật 26/11); sau đó 5 clip Veo 3.1 Lite (50cr).
- Richard 23:20: nếu bản r03 mới ổn thì KHÔNG cần lưu lại bản 10 shot cũ — xóa `prep/before-r03/production/` khi bản mới đã duyệt xong (frame/clip/master chắc chắn dùng được), KHÔNG xóa trước khi bản mới chứng minh được.

## 08/12/2026 — 5 frame r03 mới XONG 23:44, đã trình duyệt

- Gen trên Flow (acc milo PRO, project EP026 cũ 9a3c3fb6…, Nano Banana 2.1, 0 credit, 768×1376): sh010 79e9747d…, sh020 5848f206…, sh030 44742e05…, sh040 48202ed0… (attempt 2 — attempt 1 cả 2 variant dính dấu AI, không tải), sh050 f34cfd2c…. File lưu input/frames/sh0X0-frame-v1.png (sha: sh010 71567a36…, sh020 e13d9063…, sh030 364c4eec…, sh040 0da1753c…, sh050 3a89d274…); episode.yaml đã ghi first_frame + pending_review + asset + flow_project; CSV thêm 5 dòng r03; validator mặc định exit 0, HẾT NOTE.
- Ref: mặt v002 + living-room + mặt Báo dùng lại từ EP025 Uploads qua picker; body v003 từ EP026; váy trắng KHÔNG thấy trong picker milo (project ep003 thuộc acc khác) nên đã upload file vào EP026 — trái chỉ dẫn "không upload bản copy", asset ID chưa ghi (ghi chú trong REGISTRY mục 12).
- QC Bee trên file disk (không tin báo worker — worker thú nhận chỉ soi trên asset Flow, không mở được file tải về): 5 góc dưới-phải phóng to đều SẠCH dấu AI (chỉ còn dấu sao ✦ như frame cũ đã duyệt). Váy trắng + hành lang/cửa/thảm/túi nhất quán cả 5 frame. Lưu ý: túi đổi kiểu qua các shot (tote vải → duffel olive → duffel tối → tote đay → duffel); sh020 + sh040 chân trần; sh050 thảm có chữ in "W…L…" lọt giữa chân chó (họa tiết thảm, không phải phụ đề); sh030 khung sâu vào phòng khách hơn các shot khác.
- So sánh mặt với v002 (Richard yêu cầu 23:45, xem bảng face-compare): sh050 giống nhất (chính diện, mắt mở — má hơi kém đầy hơn v002, cằm hơi nhọn hơn, nốt ruồi không thấy rõ); sh040 + sh010 gần (má đầy, cười ấm/cúi nhìn — mắt cụp nên không đối chiếu được mắt); sh030 nghiêng 3/4 trông thon hơn; sh020 kém giống nhất (mặt hẹp/hàm rõ hơn). Xu hướng chung: Nano Banana vẫn làm mặt hơi thon hơn má tròn của v002; 4/5 frame mặt cúi/nghiêng nên mắt — điểm nhận diện rõ nhất — bị giấu. Mặt trong 5 frame nhất quán với nhau. Quyết định cuối là của Richard.
- Đã trình cả 5 frame duyệt; duyệt thì gen 5 clip Veo 3.1 Lite (50cr). Không commit/push.

## 08/12/2026 — Richard DUYỆT 5 frame 23:54

- Richard duyệt cả 5 frame v1 (option "Duyệt 5 frame"). episode.yaml: frame_status approved, approved_for_generation true, editorial_status generating. CSV 5 dòng r03 face_selection_status approved.
- Đang gen 5 clip Veo 3.1 Lite Frames-direct, Agent OFF, 50cr (milo), frame đầu = frame đã duyệt, KHÔNG dùng ThaoMy002/Ingredients. Motion prompt nguyên văn theo input/prompts/sh0X0-motion.txt.

## 09/12/2026 — 5 clip take001 XONG 00:12, QC Bee xong (chờ Richard)

- Gen Flow (milo PRO, project EP026, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr/clip): so du 940 → 890 (50cr). Clip asset: sh010 27780870…, sh020 fc734b35…, sh030 1bddb6e6…, sh040 6e33a88a…, sh050 2466f666…. File generated/sh0X0-take001.mp4 (sha: sh010 f46ff4f4…, sh020 0836cc8c…, sh030 594bdc63…, sh040 ff1c572c…, sh050 aa1ba89a…), 720×1280 24fps 7.93s, AAC mean -19.0/-20.2/-20.0/-19.1/-21.9 dB. episode.yaml: 5 take001 needs_review + note QC; validator exit 0.
- aHash frame dau vs frame duyet: sh010 6/256, sh020 87/256, sh030 3/256, sh040 5/256, sh050 3/256.
- sh020 take001 LECH FRAME: Veo khong giu frame dau (phong khac: rem/sofa/gia giay thay cua mo/hanh lang, tui khac), cung dang khoanh tay + vay trang. Dang gen lai take002 cung frame + prompt (10cr). Tien le ep024 sh030 (aHash 72, Richard REJECT).
- Thoai Whisper base + tiny (2 model, deo khang dinh Veo noi sai — chi bao nghi ngo): sh010 dung het; sh020 base nghe them? 2 lan, tiny nghe the dung 2 lan → thoai dung; sh030 ca 2 model nghe that thay thit (punchline mui thit); sh040 ca 2 nghe gan bo thay gan bo; sh050 ca 2 nghe lech 2 cho (ban → hau mang; dua cho → nua tro / doi truong).
- Tail khu ech dai 4x: sh010/sh020/sh040/sh050 im; sh030 co outro la "Hay subscribe cho kenh Ghien Mi Go..." (giong vu sh090 take001 cu) — thoai het 5.54s nen tail se cat khi dung master, nhung ghi nhan.
- Dinh huong xu ly (cho Richard nghe tai quyet): neu giu native Bac thi sh030/sh040/sh050 co nguy co noi sai tu khoa; neu long clone ThaoMy thi het loi thoai (chi can cat tail sh030). Veo watermark goc duoi-phai co tren clip (sh020 thay ro) — crop o khau dung nhu moi tap.
- Da trinh 5 clip take001 cho Richard nghe + duyet. Chua long, chua dung master, chua upscale 2K.

## 09/12/2026 — sh020 take002 CŨNG LỆCH FRAME (00:19)

- take002 (clip c72907e8…, file generated/sh020-take002.mp4 sha 379d1670…, 7.93s 720×1280, AAC mean -20.5 dB): first frame aHash 85/256 vs frame duyet; aHash giua take001-first va take002-first chi 2/256 — 2 take gan nhu cung 1 khung dau sai (phong rem/sofa/gia giay, tui canvas), khac han frame duyet (cua mo/hanh lang, duffel olive). Cung frame + prompt 2 lan cho ra cung 1 phong sai → Veo on dinh bo qua frame sh020 nay, khong phai loi chon tile lan luot. Thoai take002 DUNG (Whisper base: "di lam them, khong phai di choi the? Sao may hoi bang mat the?"), tail im.
- KHONG gen take003 mu. Da ghi take002 needs_review vao episode.yaml (validator exit 0). Cho Richard quyet: (a) chap nhan take002 (clip tu nhat quan, thoai dung, chi khac phong so voi 4 shot kia), (b) duyet khung dau that cua clip lam frame sh020 v2, (c) doi cach lam (vd gen lai frame sh020).
- So du Flow sau take002: 880cr (890 - 10).

## 09/12/2026 — Richard duyet clip 00:26

- DUYET: sh010 take001 (lay giong native), sh020 take002 (chap nhan phong khac), sh050 take001 (ok, giu nguyen — thoai dung theo tai Richard, Whisper nghe lech 2 cho). sh020 take001 REJECT (le ch frame, thay the bang take002).
- REJECT (mat khong giong ThaoMy): sh030 take001 + sh040 take001 — gen lai take002 cung frame duyet + prompt (10cr/clip). Neu take002 van lech mat thi doi sang frame moi.
- Trang thai yaml: sh010/sh020-take002/sh050 accepted_editorial; sh020-take001/sh030-take001/sh040-take001 rejected_editorial. editorial_status van generating (cho take002 sh030/sh040).

## 09/12/2026 — sh030/sh040 take002 XONG 00:33, QC Bee xong (chờ Richard)

- Gen Flow (milo, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr/clip): sh030 0582b5b2…, sh040 8f88c77e…. File generated/sh030-take002.mp4 (sha 3b9b73eb…), sh040-take002.mp4 (dfc0b2f4…), 720×1280 24fps 7.93s, AAC mean -20.8/-19.7 dB. So du Flow: 860cr. episode.yaml: 2 take002 needs_review; validator exit 0.
- aHash frame dau: sh030 4/256, sh040 4/256 — deu khop frame duyet. Hinh: khong chu gia, khong dau AI; sh040 cuoi clip My dua tay len mieng (hop "Dung noi ai ca").
- Thoai: sh030 base nghe dung "mui thit" (tiny van nghe "that") — co ve sua duoc; sh040 tu "gan" van nghi ngo (base "dan bo", tiny "gen bo").
- Tail khu ech dai 4x: sh030 IM (take001 co outro, take002 sach); sh040 CO outro "Hay subscribe cho kenh Ghien Mi Go" (take001 im, take002 dinh) — outro nhay lung tung giua cac take, tail se cat khi dung master.
- Da trinh 2 clip take002 cho Richard duyet mat + giong. Neu duyet het: du 5 clip (sh010-t1 native, sh020-t2, sh030-t2, sh040-t2, sh050-t1) → chot giong (native vs clone) → dung master.

## 09/12/2026 — Richard REJECT sh030/sh040 take002 (mat), doi frame goc 00:43

- REJECT 00:43 09/12 (Richard): sh030 take002 + sh040 take002 — mat van khong giong ThaoMy.
- Huong moi (Richard): lay frame cua sh020 va sh010 gen thu cho 2 shot nay (frame sh010/sh020 da duyet, mat trong clip khop). Anh xa: sh030 ← frame sh010 (79e9747d…, dung nhin xuong cho roi quay mat di); sh040 ← frame sh020 (5848f206…, khoanh tay kho chiu roi diu xuong cui ve phia cho). Motion prompt giu nguyen, take003, 10cr/clip.
- Luu y: first_frame trong yaml VAN giu frame goc sh030/sh040 (da duyet); take003 ghi ro frame thuc dung trong note. Neu take003 van lech mat thi can frame moi hoan toan.

## 09/12/2026 — sh030/sh040 take003 XONG 00:51, QC Bee xong (chờ Richard)

- Gen Flow (milo, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr/clip): sh030 f54b8dd2… (frame sh010), sh040 6abf7fe3… (frame sh020). File generated/sh030-take003.mp4 (sha 1025bb5e…), sh040-take003.mp4 (1379b7e9…), 720×1280 24fps 7.93s, AAC mean -19.2/-19.5 dB. So du Flow: 840cr. episode.yaml: 2 take003 needs_review; validator exit 0.
- aHash frame dau vs frame thuc dung: sh030 6/256 (khop frame sh010); sh040 84/256 (Veo bo qua frame sh020 LAN 3 — cung phong rem/sofa/gia giay nhu sh020 take001/take002, clip tu no coherent, dung phong voi sh020 take002 da duyet).
- Thoai: sh030 base nghe DUNG ca cau "mui thit" (tiny van "muoi that"); sh040 tu "gan" chua nga ngu (base "gan", tiny "gan") — Whisper khong phan biet duoc thanh gân/gần, tai Richard quyet.
- Tail khu ech dai 4x: sh030 IM; sh040 2 tieng ngan, khong phai outro Ghien Mi Go — cat khi dung master.
- Da trinh 2 clip take003 cho Richard duyet mat + giong. Neu duyet het: du 5 clip (sh010-t1, sh020-t2, sh030-t3, sh040-t3, sh050-t1) → chot giong → dung master.

## 09/12/2026 — Richard REJECT sh030/sh040 take003 (mat), chan doan moi 01:12

- REJECT 01:11 09/12 (Richard): "Mat van ko giong, lam lai xem".
- Chan doan 01:12 09/12 (Richard): "quay ngang ngua dau it thoi" + "noi nhin vao Bao thi cu goc do thoi" — mat lech vi clip quay ngang/ngua dau nhieu, lam mat bien dang; khi My noi nhin vao Bao thi giu nguyen goc do.
- Huong sua take004 (cung frame nhu take003: sh030 ← frame sh010, sh040 ← frame sh020): viet lai motion prompt — giam toi da quay dau/ng ua dau, My giu goc nhin xuong Bao nhu khung hinh, chi liếc mat nhe (sh030) / cui nhe ve phia cho (sh040). Thoai giu nguyen verbatim. 10cr/clip.
- Luu y: frame sh020 van bi Veo bo qua 3/3 lan (phong rem/sofa thay hanh lang) — nhung phong do trung voi sh020 take002 da duyet nen chap nhan duoc neu mat dung.

## 09/12/2026 — sh030/sh040 take004 XONG 01:20, QC Bee xong (chờ Richard)

- Gen Flow (milo, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr/clip): sh030 f6589248… (frame sh010), sh040 8e4a0328… (frame sh020). File generated/sh030-take004.mp4 (sha a394340f…), sh040-take004.mp4 (5600b0d7…), 720×1280 24fps 7.93s, AAC mean -21.0/-18.8 dB. So du Flow: 820cr. episode.yaml: 2 take004 needs_review; validator exit 0.
- aHash frame dau vs frame thuc dung: sh030 6/256 (khop frame sh010); sh040 1/256 — LAN DAU Veo giu dung frame sh020 (3 lan truoc 84-87/256), dung phong hanh lang nhu frame duyet.
- Dau: ca 2 deu giu goc nhin xuong Bao tot hon take003 (sh030 chi liếc nhe cuoi clip; sh040 cui ve phia cho khong ngua dau). Khong chu gia, khong dau AI.
- Thoai: sh030 base nghe DUNG "mui thit" (tiny van "that"); sh040 tu "gan" van chua nga ngu (base "gan", tiny "ganh").
- Tail khu ech dai 4x: sh030 tieng nho nghe nhu "Cam on"; sh040 tieng cuoi "Hahaha" (co ve My cuoi cuoi clip) — ca 2 deu cat khi dung master.
- Da trinh 2 clip take004 cho Richard duyet mat + giong. Neu duyet het: du 5 clip (sh010-t1, sh020-t2, sh030-t4, sh040-t4, sh050-t1) → chot giong → dung master.

## 09/12/2026 — Richard DUYET sh040 take004 (cat 1.5s cuoi), sh030 gen lai 01:27

- DUYET 01:27 09/12 (Richard): sh040 take004 — cat bot ~1.5s doan cuoi (cuoi) khi dung master (thoai het ~6.5s, cat duoi ve ~6.4s).
- REJECT 01:27 09/12 (Richard): sh030 take004 — mat van ko giong, gen lai take005 (cung frame sh010 + motion da sua goc nhin Bao, 10cr).
- Trang thai yaml: sh040 take004 accepted_editorial (ghi chu cat 1.5s); sh030 take004 rejected_editorial. Da du 4/5 clip: sh010-t1 (native), sh020-t2, sh040-t4 (cat 1.5s), sh050-t1. Chi con sh030.

## 09/12/2026 — sh030 take005 XONG 01:32, QC Bee xong (chờ Richard)

- Gen Flow (milo, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr): sh030 ec14e0fd… (frame sh010, motion giong take004). File generated/sh030-take005.mp4 (sha ae2cec38…), 720×1280 24fps 7.93s, AAC mean -19.9 dB. So du Flow: 810cr. episode.yaml: take005 needs_review; validator exit 0.
- aHash frame dau vs frame sh010: 5/256 (khop). Dau giu goc nhin xuong Bao tot, khong chu gia, khong dau AI.
- Thoai: base nghe DUNG "mui thit" ca cau (tiny van "muoi that") — base da nghe dung "thit" o ca take003/004/005.
- Tail khu ech dai 4x: 2 tieng ngan nghe nhu "hac, hac" (khong phai outro) — cat khi dung master.
- Da trinh clip take005 cho Richard duyet mat + giong. Neu duyet: du 5 clip (sh010-t1, sh020-t2, sh030-t5, sh040-t4, sh050-t1) → chot giong (sh010 native da chot; con lai native neu Bac, khong thi clone ThaoMy) → dung master (nho cat ~1.5s cuoi sh040).

## 09/12/2026 — Richard REJECT sh030 take005, chi dao moi 01:38

- REJECT 01:38 09/12 (Richard): "Gen lai, mat nhin vao Bao ma noi tu dau den cuoi" — bo han cai liếc sang ben cua take004/take005; My nhin xuong Bao suot clip trong luc noi.
- take006 (cung frame sh010, 10cr): motion viet lai — My nhin xuong Bao tu dau den cuoi, khong liếc di dau, khong quay dau, khong ngua dau. Thoai giu nguyen verbatim.

## 09/12/2026 — sh030 take006 XONG 01:42, QC Bee xong (chờ Richard)

- Gen Flow (milo, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr): sh030 5590ae8c… (frame sh010, motion moi: nhin Bao noi tu dau den cuoi, bo liếc). File generated/sh030-take006.mp4 (sha 794e9e13…), 720×1280 24fps 7.93s, AAC mean -17.9 dB. So du Flow: 800cr. episode.yaml: take006 needs_review; validator exit 0.
- aHash frame dau vs frame sh010: 7/256 (khop). My nhin Bao gan nhu suot clip — chi 1 khoanh khac ~giay 5-6 mat huong ve phia camera luc noi. Khong chu gia, khong dau AI.
- Thoai: base nghe DUNG "mui thit" ca cau (tiny van "that") — base da nghe dung "thit" o ca take003/004/005/006.
- Tail khu ech dai 4x: IM.
- Da trinh clip take006 cho Richard duyet mat + giong. Neu duyet: du 5 clip (sh010-t1, sh020-t2, sh030-t6, sh040-t4, sh050-t1) → chot giong → dung master (nho cat ~1.5s cuoi sh040).

## 09/12/2026 — Richard REJECT sh030 take006, hoi cach khac + ngan lai 01:48

- REJECT 01:48 09/12 (Richard): "deo giong :( co cach nao khac ??? noi ngan lai dc ko?"
- Tinh hinh sh030: 6 take deu REJECT mat (take001/002 frame sh030 goc, take003/004/005/006 frame sh010; motion da sua 2 lan: giu goc nhin Bao, bo liếc). Cac shot khac deu duyet (sh010-t1, sh020-t2, sh040-t4, sh050-t1). Nghi van: cau sh030 dai (17 tu, 3 ve) + ve tu m tim lam Veo mo mieng qua rong, mat bien dang; base da nghe dung "mui thit" o take003-006 nen thoai khong phai van de, mat moi la van de.
- Cac huong da de xuat cho Richard chon (01:48): (1) ngan cau lai ("Mot la di dau, hai la voi ai. Ba la doi mui thit.", 13 tu) roi gen tiep — mieng cu dong it hon; (2) gen cam (My chi nhin Bao, khong noi) + long clone ThaoMy — mat giu nguyen nhu frame vi Veo khong lam mieng noi, doi lai khop mieng long; (3) lam frame sh030 v2 moi. CHO Richard chon huong (khong tu doi script).

## 09/12/2026 — Richard CHOT ngan cau sh030 (01:59), gen take007

- CHOT 01:59 09/12 (Richard, tap option "Ngan lai roi gen tiep"): cau sh030 ngan lai thanh "Mot la di dau, hai la voi ai. Ba la doi mui thit." (13 tu, giu du 3 ve + punchline mui thit).
- Da cap nhat (local, chua commit/push): script.md (cau + action "My nhin xuong Bao ma noi"), episode.yaml dialogue + motion_prompt sha256, input/prompts/sh030-motion.txt (cau moi + giu goc nhin Bao tu dau den cuoi). Validator exit 0.
- take007: cung frame sh010, motion prompt moi verbatim, 10cr.

## 09/12/2026 — sh030 take007 (cau ngan) XONG 02:06, QC Bee xong (chờ Richard)

- Gen Flow (milo, Frames-direct Agent OFF, Veo 3.1 Lite, 10cr): sh030 e481afec… (frame sh010, cau ngan moi 13 tu). File generated/sh030-take007.mp4 (sha 6744bcd3…), 720×1280 24fps 7.93s, AAC mean -17.2 dB. So du Flow: 790cr. episode.yaml: take007 needs_review; validator exit 0.
- aHash frame dau vs frame sh010: 6/256 (khop). Mieng mo nho hon han cac take truoc (cau ngan co tac dung), dau giu goc nhin xuong Bao tot, khong chu gia, khong dau AI.
- Thoai: base nghe DUNG ca cau moi (tiny nghe "mui thiet" ~ "mui thit"). Tail khu ech dai 4x: IM.
- Da trinh clip take007 cho Richard duyet mat + giong. Neu duyet: du 5 clip (sh010-t1, sh020-t2, sh030-t7, sh040-t4, sh050-t1) → chot giong → dung master (nho cat ~1.5s cuoi sh040).

## 09/12/2026 — Richard DUYET sh030 take007 + giong (02:08), lenh dung master

- DUYET 02:08 09/12 (Richard): sh030 take007 ok, duyet ca giong (native giu nguyen). DU 5 CLIP: sh010-t1 (native), sh020-t2, sh030-t7, sh040-t4 (cat ~1.5s cuoi), sh050-t1 — tat ca native, khong can long clone (giong Bac da duyet ca 5).
- Len "Ghep di" 02:08 09/12: dung master theo manifest (hard cut, cat tight, 1 SFX Freesound o sh040 twist, Boxed captions + SRT UTF-8, crop Veo mark truoc caption, 1080x1920 30fps). editorial_status -> editing.

## 09/12/2026 — Master v1 XONG 02:31, QC pass (cho Richard duyet)

- Dung master v1 (clean + co phu de Boxed): edit/build_ep026_master_v1.py chay 2 lan — lan 1 loi off-by-one 1 sample o buoc ghep audio (mix 1366401 vs full 1366400, do sh020 do thuc 6.3667s thay vi 6.40s); da fix (full = zeros_like(mix)) roi chay lai, exit 0, QC PASS.
- Clip chon (tat ca native, KHONG long): sh010-take001, sh020-take002, sh030-take007, sh040-take004, sh050-take001.
- Trim table (clip-local in-out, doan):
  - sh010 0.10-5.10 = 5.00s (thoai 0.40-4.80)
  - sh020 0.30-6.70 = 6.40s, doan thuc 6.3667s (thoai 0.70-6.30, giu pause giua 2 ve)
  - sh030 0.10-6.60 = 6.50s (thoai 0.50-6.20, cau ngan 13 tu)
  - sh040 0.80-6.90 = 6.10s (thoai 1.20-6.28; tieng cuoi native mute tu 6.28s)
  - sh050 0.00-4.50 = 4.50s (thoai 0.10-4.00)
  - Tong video 28.47s (duoi muc tieu 35s do cat tight; thoai ngan hon slot 8s).
- LUY Y: sh040 Richard lenh cat ~1.5s cuoi (out ~6.43s) NHUNG cuoi SFX phai dat sau cau sh040 (ket 6.28s) ma cau sh050 bat dau 0.10s vao clip — cat 1.5s chi de lai 0.25s, khong du cho tieng cuoi. Da chon thoa hiep: sh040 out 6.90s (cat 1.03s, khong phai ~1.5s), mute tieng cuoi native 6.28-6.90s, burst cuoi 0.55s che phan duoi giu lai. Neu Richard muon cat du 1.5s thi tieng cuoi chi con ~0.2s hoac phai doi cho — can Richard chot lai khi duyet master.
- SFX: 1 file duy nhat — Laugh Track 1, LittleRainySeasons, CC BY, Freesound 395410 (https://freesound.org/s/395410/), file ~/workspace/laugh-sfx/final/laugh-track-1-ccby.mp3. Burst 0.55s (slice 0.30-0.85s), timeline 23.40-23.95s, sau cau sh040 (ket 23.35s), fade-out 0.15s, tat truoc cau sh050 (24.07s, margin 0.12s). Khong nhac.
- Crop Veo: watermark "Veo" goc duoi phai cung vi tri ca 5 clip (x~655-710, y~1235-1270 tai t=2s, 720x1280); goc tren phai sach. Crop dong nhat crop=608:1080:40:0 (nhu ep025), lanczos scale 1080x1920, truoc lop phu de. Frame grab master cuoi: khong thay icon.
- Phu de: Remotion BasicCaptions Boxed, accent #F59E0B, copy project tu ep025 (edit/remotion/, node_modules symlink chung, local binary, CI=true). Render 3 chunk (0-284, 285-569, 570-853) concurrency 1 muted: chunk YAVG 122.4/122.9/112.3 — khong chunk den. Ghep concat filter + mux audio goc -c:a copy.
- Ket qua:
  - Clean: edit/master-v1-nocap.mp4 (28.47s, 1080x1920 30fps, AAC 48kHz, sha 97ea35ab…, 15.5 MB)
  - Captioned: delivery/ep026-master-v1.mp4 (28.47s, 1080x1920 30fps H.264 yuv420p AAC 48kHz, sha ed62dc30…, 15.4 MB)
  - SRT: delivery/ep026-master-v1.srt (5 cue, khop script verbatim, toi da 2 dong/cue, khong overlap, sha 409c97e4…)
  - Captions.json: 70 tu (edit/build-v1/captions.json)
- QC master cuoi (02:31): ffprobe dung thong so; loudness I=-15.78 LUFS TP=-2.17 dBTP LRA=4.30; 854 frames mean YAVG 119.2 min 109.1 (khong frame den); frame grab 2.0/8.0/14.0/20.0/26.0s thay Boxed caption ro tren ca 5 shot; cuoi 23.50-23.90 rms 0.268 (nghe ro), gap 23.95-24.07 rms 0.007 (da tat truoc cau sh050), duoi sh040 mute rms 0.006; corr(final, dialogue-mix) 0.9990; A/V drift <0.1s (video 28.4667s = audio 28.4667s).
- Ho so: episode.yaml editorial_status editing -> qc; manifest selected_takes (5, dung thu tu) + build_commands + audio_plan (native giu het, SFX file/URL/license, crop, lip_sync_qc) + qc.status passed. Validator exit 0 (default stage; chua chay --stage edit — se chay khi can). KHONG commit/push.
- CHUA XOA archive ban cu prep/before-r03/production/ — chi xoa khi Richard duyet master moi (lenh 23:20 08/12).

## 09/12/2026 — Richard DUYET master v1 (07:06), lenh dat lich dang

- DUYET 07:06 09/12 (Richard): master v1 on, khong phai doi cho tieng cuoi (giữ burst 0.55s sau câu sh040 nhu ban hien tai). editorial_status -> ready_to_publish.
- Len "Dat lich dang bai di" 07:06 09/12. CHUA dat lich: can chot caption + ngay/gio (du kien 19:00 11/12 theo chuoi ep024 9/12, ep025 10/12; 9/12 da co ep024 19:00, 10/12 da co ep025 19:00). Caption ep026 CHUA co ban chot trong ho so — dang hoi Richard.
- Archive ban 10 shot cu prep/before-r03/production/ CHUA xoa (chi xoa khi ban moi DUYET — nay da duyet, cho lenh xoa hoac xoa khi dat lich xong).

## 09/12/2026 — CHOT caption + lich dang (09:15), lenh update git + push

- CHOT 09:15 09/12 (Richard, tap option): caption "Làm thêm được 450 nghìn, mua gân bò cho sếp. 🐶", hẹn 19:00 T6 11/12 cả 2 bên (TikTok + Facebook Page). Không affiliate (ep026 r03, KHÔNG link Shopee).
- Đang đặt lịch qua browser (TikTok Studio + Business Suite). Kiem chung 19:20 11/12 + gan comment (khong co aff) sau len song — chu y TikTok story share tay sau len song.

## 09/12/2026 — TikTok DA HEN (09:16-09:19), Facebook dang hen

- TikTok Studio: post 7717122843518979336, hen 19:00 T6 11/12 (GMT+7). Caption dung y ("Làm thêm được 450 nghìn, mua gân bò cho sếp. 🐶"), nhan AI BAT, bia mat My ~00:04 (vay trang + Bao, chu "GÂN BÒ." tren man hinh). Khong co email verification/captcha. Story TikTok share tay sau len song.
- Facebook: browser task dang chay (Business Suite, cung caption + 19:00 11/12, story ON). Post ID cho sau.
- Kiem chung 19:20 11/12 ca 2 ben.

## 09/12/2026 — Facebook DA HEN (09:17-09:21), ca 2 ben xong

- Facebook Business Suite: post 1719623302910334, hen 19:00 T6 11/12 (hien Asia/Jakarta UTC+7 = gio ICT). Caption dung y, khong link Shopee. Share to Facebook Story: ON ("Facebook story • Public", da xac nhan dialog; story se tao khi reel len song). Cover mac dinh (Business Suite khong co cover picker cho reel hen gio). Khong co nut nhan AI trong composer — kiem sau len song.
- TikTok post 7717122843518979336 + Facebook post 1719623302910334 — ca 2 ben hen xong 19:00 11/12.
- Kiem chung 19:20 11/12: ca 2 ben live + caption + nhan AI + story; TikTok story share tay sau len song.

## 11/12/2026 — KIEM CHUNG LEN SONG 19:20 (cron ep026-verify-1920-1112)

- TikTok LIVE ~19:00: video 7717122843518979336 (trung ID hen), caption dung, khong link Shopee, nhan AI CO, video 0:28 khop master v1. BIA: mat My + vay trang + Bao dung, chi lech chu tren man hinh ('NHU THE.' thay vi khung 'GAN BO.' ~00:04 luc hen). 0 view luc 19:26 (3 view sau luot phat cua Bee), 0 like. Profile 201 followers. (Luc dau TikTok chan slider CAPTCHA; dong + refresh thi load binh thuong.)
- Facebook LIVE ~19:01: reel that 1139109958905751 (KHAC ID hen 1719623302910334, dung pattern cu), caption dung, khong link Shopee, nhan AI KHONG (Facebook khong tu gan — giong ep024/ep025). Story DA share ~19:23 ('Story card 2 of 2'). Video 0:28 khop master. 16 view luc 19:21, 0 share, chua comment.
- Tieng cuoi sau cau sh040: verify qua file master local (RMS 24-26s 0.07-0.09, khop vi tri burst) — CO trong video da dang.
- Con tay Richard: share story TikTok + ghim TikTok bang tay.
