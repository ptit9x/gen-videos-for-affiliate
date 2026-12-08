# Work log — ep014 'Dạy Đời'

## 2026-11-27 — Review + rebuild hồ sơ
- Review 06:30 27/11 verdict CHƯA ĐỦ: episode.yaml rev 1 + 8 prompt vẫn là tập "Mẹ gọi đêm Noel" (khác script r02); 4/4 motion prompt phạm luật cấm chữ; cả 4 shot đều 2 câu; số từ storyboard sai 2/4; Trí nói mà không thấy mặt; manifest mâu thuẫn script (mute_veo_native true + VieNeu-TTS); chưa có wardrobe.md/work-log.md.
- Richard duyệt 27/11 18:48 ("Duyệt") + lệnh gen ảnh trước, gen video sau ("gen hết ảnh các cảnh đưa tao duyệt xong mai chỉ việc gen video").
- Rebuild rev 2 theo script r02 + thoại gộp 1 câu/shot đã duyệt (15/12/15/14 từ): episode.yaml + 8 prompt mới, manifest theo r02 (My giữ native nếu Bắc else clone ThaoMy; Trí giữ native, không preset, không lồng ThaoMy), wardrobe.md + work-log.md mới. Location date-cafe v003-day (đã duyệt 21/11) + áo dài Vân Linh xanh nhạt lấy lại qua ref đã có, không upload mới.
- Trí: người mới (Bee chọn: 28t, tóc đen ngắn, polo xanh đậm + jean đen, quay ngang 3/4 nửa mặt) — Richard duyệt hướng này trong review; chưa có ảnh ref.
- My: áo dài Vân Linh xanh nhạt, son/móng tự nhiên (Bee chọn theo ep008/ep011) — Richard chưa chốt riêng, đổi thì sửa wardrobe.md + prompt sh020/sh040 trước khi làm lại frame.
- **27/11 18:56 — Richard chốt áo polo Trí theo link cậu ấy gửi: polo Falcon xanh nhạt (aff-0008, https://s.shopee.vn/4B1qY76LTw; ảnh ref `input/references/polo-falcon.jpg` sha `cb2325e5…`; shop opaanlp; giá chưa xác minh). Prompt ảnh sh010/sh030 + episode.yaml + wardrobe.md + script.md đã sửa theo (polo xanh đậm → Falcon xanh nhạt).**
- Validator: `python3 06_automation/validate_episode.py 05_episodes/ep014-day-doi` exit 0 — "Episode structure valid". Notes đúng giai đoạn: 4 frame missing + VieNeu voice pending (voice_status decided_by_user, chưa 'locked' — chỉ khóa ở khâu dựng).

## Frame v1 (xong 19:20 27/11)
- 4 frame Nano Banana, 0 credit, project Flow `CNTM · EP014 · Dạy Đời` https://flow.google.com/project/a765ad21-a30f-4f9a-8bef-199e294d671f (acc tinphim PLUS; đăng nhập cần Richard xác minh trên iPhone, bấm Yes + số 60).
- Mặt ThaoMy002: KHÔNG có character ThaoMy002 trên acc tinphim (project ep013 chỉ có nhân vật Nam) — file mặt v002 đã có sẵn trong Images/Uploads của project ep013 nên dùng lại qua picker, không upload trùng. Café + áo dài chưa có trên acc này nên upload mới vào EP014; polo Falcon cũng upload mới.
- sh010 (asset b7955c85, round 1): Trí polo Falcon xanh nhạt + jean đen, 3/4 nửa mặt, ly cà phê đen thấy rõ trên bàn. Nit: vai/tay My lọt ở mép trái; trên bàn còn ly nước + chén kim loại nhỏ từ ảnh gốc.
- sh020 (asset 7b0d7352, round 2): round 1 bị loại (ly sáng màu, cà phê đen không rõ, cười quá to) — round 2 sửa từ mặt master, ly đen + cà phê đen thấy rõ. Nit: 2 vệt sao trắng nhỏ (Gemini star) ở dưới; vai mờ của Trí (màu be) ở tiền cảnh phải.
- sh030 (asset 9e02b6e9, round 2): lần gen đầu bị chặn "unusual activity", chờ 5 phút gen lại được. Framing rộng hơn sh010 (ghế trống nổi bật). **Lỗi: có badge "AI" ở góc phải dưới TRONG ảnh tải về (không phải nhãn viewer) — cần crop khi dựng hoặc gen lại.**
- sh040 (asset fe9a177e, round 1): My đặt ly xuống, nhìn thẳng Trí, mặt bình thản. Nit: ly màu sáng, cà phê trong ly đọc nâu nhạt chứ không đen hẳn; vai tiền cảnh của Trí màu be/kem chứ không phải polo xanh nhạt.
- 4 file đã lưu vào `input/frames/` (768×1376 PNG, sha ghi trong episode.yaml), frame_status pending_review. Trình Richard duyệt ảnh trước rồi mới gen clip (luật 26/11). Gen clip Veo 3.1 Lite 4 × 10cr = 40cr, làm ngày mai theo lệnh Richard.
- **27/11 20:13 — Richard đổi góc Trí: mặt chính diện như My, bỏ góc nghiêng 3/4.** Prompt ảnh sh010/sh030 + script + wardrobe đã sửa. Frame v1 của Trí (3/4) bỏ, làm lại v2 chính diện.
- **27/11 21:09 — Richard DUYỆT frame sh030 v2 cho CẢ HAI cảnh Trí (sh010 + sh030).** episode.yaml: sh010 dùng chung first_frame sh030-frame-v2.png (sha 4c57f2d1…), frame_status approved cả 2; file sh010-frame-v2.png giữ lại trong repo làm lịch sử. Frame My sh020/sh040 v1 vẫn chờ duyệt.
- **27/11 21:11 — Richard DUYỆT cả hai frame My (sh020 + sh040 v1).** Cả 4 frame đã duyệt. Mai gen 4 clip Veo 3.1 Lite (40cr, acc reset 50cr/ngày).

## Gen clip Veo 3.1 Lite (cron 06:00 28/11 — BLOCKED, 0 credit)
- Đăng nhập Flow acc tinphim2016@gmail.com (Richard Youtuber, PLUS) thành công, KHÔNG cần xác minh iPhone lần này. Project EP014 mở sẵn.
- Số dư credit: **0** — banner Flow: "Bạn đã dùng hết tín dụng Google Flow..." Reset theo panel: **09:32 ngày 3/12** (không phải reset hằng ngày như ghi chú trước — cần đính chính: 50cr/ngày đã hết và không làm mới hôm nay; thực tế chỉ còn reset tháng 3/12).
- Cần 40cr (4 clip × 10cr) → thiếu đủ 40cr. KHÔNG gen clip nào, không tải gì, đúng luật dừng khi < 40cr.
- Chờ Richard quyết: (a) nâng cấp gói lấy credit ngay, hoặc (b) chờ reset 09:32 3/12 rồi chạy lại cron gen 4 clip. 4 frame đã duyệt vẫn nguyên, không cần làm lại.

## Gen clip Veo 3.1 Lite (28/11 — 4 take001 XONG, cho Richard duyet)
- 06:04 28/11 cron ep014-gen-clips chay: so du Flow 0 credit, panel ghi reset 09:32 3/12 → dung theo luat <40cr, khong gen clip nao. (Ghi chu cu "50cr/ngay, 28/11 co lai" la sai.)
- 06:31 28/11 kiem tra goi nang cap (browser): Pro 489.000d/thang (1.000cr/thang + 50/ngay), Ultra tu 2.250.000d/thang (10.000cr/thang); mua le credit khong hien gia tren acc Plus (nut +Them dan sang trang nang cap). Upscale 1080p la tinh nang Plus, khong khoa sau Ultra. Trang Google One ghi credit "Lam moi vao ngay mai" (29/11) — kha nang cao co lai 50cr.
- 09:51 28/11 kiem chung live: so du DA VE 50 credit (panel Flow + Google One deu ghi 50) — refresh ngay xay ra trong khoang 06:04-09:42, khong phai cho den 29/11 hay 3/12. Gen luon 4 clip (40cr), so du con 10.
- Gen 28/11 09:52-10:05 (browser, Frames-direct, Agent OFF, Veo 3.1 Lite, 9:16, 8s, 1 output/shot, cach nhau >=1 phut, khong bi chan "unusual activity", khong upscale 2K):
  - sh010 take001 — clip a68ac8e1-d528-4980-acc0-c262307a8f12, file generated/sh010-take001.mp4, sha 30c9a71815e623f38cbf6e06f3c25cc14435fd36d33268b326d463a30031aa23, 7.93s, 720x1280, 24fps.
  - sh020 take001 — clip ab3ea55d-5461-47f3-8c1b-0cb2a8b6e3c9, file generated/sh020-take001.mp4, sha 0202760a6cddad3c4ceb96800d951f6663c6fd7536e98f6c4175ab5d5a387039.
  - sh030 take001 — clip da2a7b2d-a468-44b5-ae2e-a5026fab0c8e, file generated/sh030-take001.mp4, sha ea8cff4d2c0c9f41385151026dd44f3d07de1761f35fdaf70ba22639d9ab6581.
  - sh040 take001 — clip 123d9550-af61-432e-8268-51cee65c8858, file generated/sh040-take001.mp4, sha bce44a479e0d398a40878a96fb98aa0af899af1c7c4e44b484576f99bcef33a4.
- QC local (faster-whisper base + trich frame 1s/4s/7s so voi frame da duyet):
  - sh010: Whisper du 15 tu, cau ca phe/latte dung thu tu (lech thanh dieu ASR). Mat Tri + polo Falcon + ly den khop frame; khong chu gia.
  - sh020: Whisper du 12 tu, cau Parasite dung thu tu. Mat My + ao dai + ly den khop; nit: giua clip cam ly 2 tay (frame goc 1 tay); khong chu gia.
  - sh030: Whisper du 15 tu, dung cau truc cau dao dien. ASR trinh duyet nghe garbled + lan audio clip truoc — do la artifact trinh duyet, khong phai loi clip. Mat Tri + polo + ly den khop; badge AI trong frame goc chi hien nhu watermark AI/Veo chuan; khong chu gia.
  - sh040: Whisper du 14 tu, cau chot dung nguyen van. Mat My + ao dai khop, ly tren ban, ca phe den ro; nit: vai tien canh Tri doc xanh navy dam (khong phai polo xanh nhat), mo nhe; khong chu gia.
  - Ca 4 clip: chi co watermark AI/Veo nho goc phai duoi (crop luc dung theo quy tac repo); khong co phu de/chu gia. Giong: Tri nam Bac, My nu Bac theo browser — My giu tieng goc neu Richard nghe la Bac, Tri giu goc luon (theo manifest).
- Trang thai takes: needs_review ca 4 — CHO Richard duyet take. Chua dung master.

## Duyet take (Richard, 28/11 10:21)
- "cung kha on" — ca 4 take DUYET (accepted_editorial).
- sh020: CAN LONG TIENG (giong native khong phai nu Bac) -> long clone ThaoMy wordalign truoc khi dung.
- sh040: CROP SAU HON bo vai Nam (sai mau ao) luc dung — do vung crop tu frame, giu 9:16, giu mat My + ly + ban.
- sh010 + sh030: giu tieng goc (nam Bac). Tiep theo: dub sh020 + dung master theo manifest.

## Dub sh020 + crop sh040 (28/11)
- Richard 10:21: DUYET ca 4 take ("cung kha on"); sh020 CAN LONG TIENG (giong native khong phai nu Bac); sh040 CROP SAU HON bo vai Nam (sai mau ao); sh010/sh030 giu tieng goc.
- Dub sh020 (clone ThaoMyVeo, VieNeu v3 Turbo, Colab T4, session ep014-dub): TTS v1 "Parasite" Whisper garble 6/12 tu -> v2 phonetic "Pa-ra-sai" nghe 9/12 dung + title dang am tiet VN (script khong doi). Wordalign phrase P1 0.20-2.95 (atempo 1.425), P2 3.20-3.95 (atempo 1.0); native windows do bang energy envelope 48kHz stereo; onset 0.20, gap 3.0-3.1. File generated/sh020-take001-dubbed.mp4, sha 30c20772..., 7.93s, mono 48kHz, native tat han (nang luong ngoai cua so = 0.000). Whisper base tren ban long: du 12 tu dung thu tu (artifact: xem->xin, Pa-ra-sai->va gia xai, anh->em do bias LM — cung audio P2 nghe "anh" dung khi doc rieng). Mieng mo 0.5s, mim cuoi 3.5s khop tieng. QC DAT, chi tiet edit/dub-qc-ep014-sh020.md. Khong dung envelope ducking -20dB/-8dB (de lot giong native bi loai); theo skill + tien le ep008-ep013 tat han.
- Crop sh040: vai Tri do tu frame t=1/4/7 — vai trai nhat x~450-490 tuy y (mem, lech theo chuyen dong); cup x280-439, y861-978; toc My ~y300. Crop chot 440:782:0:270 (giu mat My + ly + ban, giu 9:16; watermark AI/Veo cung bi loai). Xem thu frame crop: khong con vai, mat/ly/ban day du, tay tren ban con nguyen.
- Ghi chu: cau crop cua Richard vo tinh ghi vao note take sh010 trong episode.yaml (parent) — da chuyen sang note take sh040 cho dung.

## Crop sh040 v1 — REJECT (Richard, 28/11 10:46)
- Candidate edit/qc-frames/sh040-crop-candidate.png BI REJECT: "may cat the lam ThaoMy ko vao trung tam roi" + "ko on".
- Van de: mat My nam ~76% chieu rong khung (lech han sang phai), bo cuc mat can bang.
- Lam lai voi rang buoc cung: mat My o 45-55% chieu rong, vai Tri bien mat hoan toan, giu 9:16, giu ly + ban; do bang so tren anh output truoc khi trinh. Chua dung master voi crop moi cho toi khi Richard duyet.

## Crop sh040 v1 REJECTED (28/11)
- Richard: "may cat the lam ThaoMy ko vao trung tam roi" + "ko on" — ban crop
  440:782:0:270 (candidate edit/qc-frames/sh040-crop-candidate.png) dat mat My
  o ~76% chieu rong khung (lech han sang phai), bo cuc mat can bang.
- KHONG dung ban crop nay de dung master. Build master dang chay (da kill
  giua chunk Remotion 0) — dung toan bo, cho crop moi duoc Richard duyet.
- Lam lai crop sh040 voi rang buoc cung: mat My 45-55% chieu rong output,
  vai Tri bien mat hoan toan, giu 9:16, giu ly + ban; do bang so (centroid
  mat) truoc khi chot; neu khong co vung crop 9:16 nao dat thi bao phuong an,
  khong tu chot ban lech.

## Crop sh040 v2 — KHONG CO VUNG CROP 9:16 NAO DAT (28/11)
- Do lai bang so (skin mask YCrCb + doc cheo anh luoi 5%): mat My tam x=331-360
  tuy frame (t=1: 360, t=4: 348, t=7: 332); mep vai Tri nho nhat x=476-491
  (doan duoi y720-1080); dinh toc y~340, day dia y~1010 => nhip dung can giu
  H>=670px => W>=377. Chung minh trong edit/sh040-crop-v2-analysis.md: voi
  W=377 thi mat t=1 muon <=55% doi L>=153 => R>=530 > 476 (mau thuan); de
  R<=476 thi W<=258 => H=458 < 670 (mau thuan). Vung kha thi la tap rong —
  thieu ~11px trong truong hop thuan loi nhat, thuong 25-50px.
- KHONG lam candidate crop moi, KHONG dung master. Trinh Richard 4 phuong an:
  (1) giu vet vai mo (crop mat ve 50% + blur manh vet vai phai),
  (2) crop nhe x0-460 (mat van ~75%, chi la thoa hiep),
  (3) re-frame shot (frame moi chi co My, duyet anh truoc, gen lai take 10cr),
  (4) inpaint AI video (khong co tool local).
- Build master da kill giua chunk Remotion 0 (khong co chunk file nao ra);
  script build con loi merge caption sh020 ("Ba ra sai" thay cho
  "va gia xai" — da them sequence phu vao MERGES, chua chay lai).
  Dub sh020 HOAN THANH, QC DAT (xem edit/dub-qc-ep014-sh020.md).

## Crop sh040 v2 "nhe hon" (Richard, 28/11 11:07)
- Candidate edit/qc-frames/sh040-crop-v2-light.png: crop=460:818:0:192 scale 720x1280 (tu frame t=4s cua sh040-take001).
- Vai Tri het han. Mat My do bang skin mask: tam x=509/720 = 71% (van lech phai, chua ve giua) — dung nhu du bao phuong an 2. Ly + ban du.
- Cho Richard duyet/chon: dung v2 nay, doi sang phuong an 1 (vet vai blur, mat giua), hay phuong an 3 (reframe + gen lai).

## Crop sh040 — CHOT: dung ban goc (Richard, 28/11 11:16)
- "ko on, thoi dung ban goc" — v2 nhe hon (mat 71%) cung REJECT.
- Ket: sh040 giu nguyen take001, KHONG crop vai. Vai Nam (sai mau ao) chap nhan trong ban goc.
- Tiep theo: dung master voi sh040 goc + sh020 da dub + sh010/sh030 tieng goc.

## Master 1080p — DUNG XONG + QC DAT (28/11)
- Build: edit/build_master_ep014.py, chay bang ~/MoneyPrinterTurbo/.venv/bin/python (system python3 khong co faster_whisper). Commit 964d474 (dub + script sua) xong truoc khi build.
- sh040 dung ban goc take001, chi crop watermark chuan 640:1138:40:0 (Richard 11:16 chot); corner check 4 shot sach (khong Veo/AI pill). sh020 ban dubbed; sh010/sh030 tieng goc.
- Master: delivery/ep014-master-1080p.mp4, sha a724a463005e82e2162a4b9a0bdc016d091b2e376a9d03702e626dfed15fa336, 23.50s (KHONG phai 32s — trim theo speech+beat: 5.5+5.5+4.5+7.93; cung mau ep012 master 22.14s), 1080x1920 30fps H.264 yuv420p, AAC 48kHz stereo, 19,398,923 bytes. SRT delivery/ep014-subtitles.srt (4 cue, khop script chinh xac).
- Loudness: -15.04 LUFS integrated, true peak -1.01 dBTP, LRA 7.6.
- Whisper base tren master: 59 tu nghe (script 56) — +3 la 2 tu tach da biet: "latte"->"lat"+"te", "Parasite" (phonetic "Pa-ra-sai")->"ba"+"ra"+"sai"; ca 4 cau dung thu tu, du tu. Merge sh020 ("ba","ra","sai") khop o lan build nay (lan truoc chi co rule "va gia xai" nen loi 14!=12 — da sua).
- Caption: Remotion Boxed accent #F59E0B, 56 tu, 3 chunk (0-286, 287-573, 574-704), concurrency 1, mean frame 118.2/117.7/106.1 (khong den). Chi tiet caption problems: chi co 52 clamped overlap (word-end cham word-start ke tiep, script tu clamp) — khong lech count, khong interpolate.
- Laugh Track 1 (Freesound LittleRainySeasons, CC BY): audible 21.14s, ket ~22.98s, video 23.50s; RMS L=0.1440 R=0.1439 ratio 1.00, envelope corr 0.992 — ca 2 kenh, khong leak 1 kenh.
- Frame means 102-118, khong khung den. Contact sheet (edit/build1080p/qc-contact.png): mat/tay on dinh, khong chu gia, khong watermark; nit: sh020 My cam ly 2 tay giua clip (da biet tu take QC); sh040 vai Tri xanh navy (ban goc, Richard chap nhan); ly nuoc cam lo o mep phai 1 frame cat sh030 (nho, o mep).
- Khong title card, khong end card. Cho Richard duyet master.

## Duyet master + hen dang (Richard, 28/11 13:54)
- Master DUYET. Caption A: "Em khong can thay giao, em can nguoi ngoi an cung thoi. 😌" + #chuyennhathaomy #phimnganai #haiviet. Cover 7.5s (My cuoi, cam ly 2 tay).
- Hen 19:00 Chu nhat 29/11/2026 ca TikTok + Facebook (Facebook gan polo Falcon aff-0008 qua Partnerships > Shopee).
- Dang hen dang qua browser (2 task: Facebook + TikTok). Kiem chung 19:20 29/11 sau khi co post ID.

## Hen dang TikTok XONG (28/11 14:04)
- TikTok @chuyennhathaomy: video 7713114506557263122, hen 19:00 CN 29/11/2026 (GMT+7), Everyone.
- Caption dung chu (co dau) + hashtag. Nhan AI BAT ("Creator labeled as AI-generated").
- Cover: mat My cuoi cam ly (frame 7.5s) — phai upload anh cover rieng vi scrubber cua TikTok Studio hien khung Nam o cac moc 3-9s; thumbnail Posts list xac nhan dung mat My.
- Captcha slider luc mo Upload: Richard giai tay 13:56, tiep tuc hen duoc. Content check: khong van de.
- Facebook van dang chay — cho ket qua roi ghi publications.csv + episode.yaml + tracker chung.

## Hen dang Facebook XONG (28/11 14:04)
- Facebook Page Chuyen Nha Thao My: Reel hen 19:00 CN 29/11/2026, story_id 1242366144789542 (encoded UzpfSTI3MzIyNDU0Mjg1MTY0MjoxMjQyMzY2MTQ0Nzg5NTQy), Planner hien "Reel 7:00 PM" + "shared with EVERYONE".
- Caption dung chu (co dau, xuong dong giu trong textbox; Planner render 1 dong — chi la hien thi).
- San pham aff-0008 chap nhan: "Affiliate product added" (Ao Polo nam HAFOS FALCON), preview "Shop now" + toast "commission eligible label" — xac minh trong composer truoc khi hen. Luu y: tieu de listing cat ngan co chu "mau Do Do" (bien the mau cua listing); link dung dung nhu Richard dua. The san pham KHONG hien trong Planner detail/Edit view sau khi hen — kiem lai luc len song 19:20 29/11.
- Nhan AI BAT (qua facebook.com/reels/create — Business Suite web khong co AI label + khong co flow Affiliate; draft thua o Business Suite da dong, khong hen).
- Preview mo dau la Tri (sh010) — Facebook scheduled Reels khong co chon cover, gioi han da biet.
- Video 0:23, "Safe to publish — no copyright issues detected". Khong xoa/khong mua gi.
- Ca 2 nen tang da hen xong. Cron kiem chung 19:20 29/11: len song + Page like + banner san pham (kiem ca app dien thoai) + caption/co dau + cover.

## Comment affiliate polo Falcon (29/11 19:11-19:12)
- Reel Facebook da len song: ID that 1759514978909699 (story_id hen 1242366144789542), "Shared with Public", 0 views luc kiem, caption dung ep014, the san pham polo Shopee hien kem reel.
- Comment dang voi tu cach Page Chuyen Nha Thao My luc 19:12, dung tung chu: "Ao polo anh Tri mac trong video day nhe: https://s.shopee.vn/4B1qY76LTw" — comment ID 1681980776612884.
- URL comment: https://www.facebook.com/reel/1759514978909699/?comment_id=1681980776612884
- Kiem lai: thay duoi ca sort "Most relevant" va "Newest", kem Shopee link preview, comment count 1; truoc do "No comments yet", khong trung.
- Ghi ho so: placements.csv plc-0020 (plc-0019 da dung cho banner ep013; plc-0018 la comment ep013), status confirmed.

## Kiểm chứng lên sóng (29/11 19:21-19:25)
- TikTok @chuyennhathaomy — ĐÃ LÊN SÓNG: video 7713114506557263122, https://www.tiktok.com/@chuyennhathaomy/video/7713114506557263122 — TikTok Studio: posted Nov 29, 7:00 PM, 0:23, Privacy Everyone. Caption đúng từng chữ + hashtag (#chuyennhathaomy #phimnganai #haiviet). Nhãn AI bật ("Creator labeled as AI-generated"). Cover: My cười cầm ly cà phê đen 2 tay (~0:09, đúng frame 7.5s đã hẹn; brief ghi "ly" — thực tế là ly cà phê nhỏ, không phải ly thủy tinh). 4 views, 0 like, 0 comment lúc 19:22.
- Facebook Page Chuyện Nhà Thảo My — ĐÃ LÊN SÓNG: reel thật 1759514978909699, https://www.facebook.com/reel/1759514978909699 — "Shared with Public", "AI content", "Commission eligible", đăng ~19:00 (hiện "24 minutes ago" lúc 19:24). Caption đúng y chang TikTok. Story_id hẹn 1242366144789542 KHÔNG phải URL reel công khai (là content ID). 5 views, 0 reaction, 1 comment (comment aff-0008 của Page lúc 19:12, plc-0020) trước khi like.
- Banner sản phẩm polo Falcon aff-0008: CÓ HIỆN trên desktop — thẻ sản phẩm Shopee "Áo Polo nam công sở HAFOS FALCON..." hiện trong panel phải của reel + nhãn "Commission eligible". Khác ep012/ep013 (chỉ thấy thẻ panel phải, không nút "Shop now" phủ trên video): lần này thẻ hiện rõ; nút "Shop now" phủ trên video chưa được xác nhận riêng trong lần kiểm này. Lưu ý: tiêu đề listing cắt ngắn có chữ "màu Đỏ Đô" (biến thể màu của listing); Trí mặc polo xanh nhạt trong video. Ghi placements.csv plc-0021 (product_banner, confirmed).
- Page Chuyện Nhà Thảo My ĐÃ LIKE reel lúc ~19:25 (nút đổi thành "Remove Like, 1 reaction"; insights: Like 1). Không comment thêm (comment aff-0008 đã có cron riêng 19:10).
- Hồ sơ: publications.csv +2 dòng ep014 (published), episode.yaml editorial_status published + block publication, placements.csv plc-0021, production-tracker.csv ep014 → published. Validator + commit/push theo sau.
- Nhắc Richard: TikTok Studio không có nút share story cho bài hẹn giờ — share lên story TikTok bằng tay trên điện thoại sau khi reel đã lên sóng (theo mặc định share story chốt 28/11).


## 2026-12-02 — Dọn backup theo yêu cầu Richard

Đã xóa 67 file (69.85 MB): take không chọn, media QC/render/thử hoặc video giao cuối theo danh sách thực tế. Giữ clip nguồn của take đã chọn, tư liệu tham chiếu, trang phục và hồ sơ chữ. Lịch sử đường dẫn/hash trong hồ sơ được giữ để truy vết; file trong danh sách dọn không còn local, không phải thất lạc. Chi tiết: `../../00_docs/cleanup-ep001-ep016-2026-12-02.json`. Không thay trạng thái đăng/QC.

## 07/12/2026 — Dọn backup theo yêu cầu Richard

- Đã xóa 4 file dư (8563354 byte). Danh sách, SHA-256 và lý do từng file tại `00_docs/cleanup-all-episodes-2026-12-07.json`.
- Giữ nguồn/frame đang khai báo, clip nguồn take chọn ở độ phân giải cao và bản lồng cần dùng, hồ sơ chữ và nguồn dùng chung. Phần chưa xác minh giữ lại theo danh sách trong báo cáo.
- Đường dẫn lịch sử ở manifest/lệnh dựng/báo cáo được giữ để truy vết; tài sản đã dọn tra theo inventory, không tự khôi phục.
