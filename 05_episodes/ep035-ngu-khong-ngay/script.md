# ep035 — Ngủ Không Ngáy

> [!WARNING]
> **ĐỀ XUẤT BỎ TẬP NÀY (review 2026-12-01):** Kịch bản quá nhạt và dài dòng (7 shot = 56s) chỉ để dẫn tới một câu đùa cũ ("em ngủ không ngáy, mấy cô kia ngáy to lắm"), lặp lại cú chốt `"Cút."` của `ep001`, nhân vật bạn trai kể chuyện ngủ với "mấy cô kia" vừa vô duyên vừa sượng, lại có rủi ro Veo không sinh được tiếng ngáy ở sh060 (nguồn gốc chỉ có 22 likes). Đã tạm hạ `editorial_status` về `draft` trong `episode.yaml` để tránh gen nhầm; giữ nguyên thư mục và file gốc chờ Richard xác nhận xóa hẳn (theo tiền lệ `2db16d5`).

Trạng thái: **đề xuất bỏ** (trước đây từng `script_approved` ngày 22/11/2026, chưa làm frame, chưa gen clip).

## Ý tưởng và twist

Thảo My nằm gối đầu lên đùi bạn trai trên sofa phòng khách buổi tối, anh vuốt tóc cô. My hỏi: "Anh ơi, ngày xưa anh nhiều người theo đuổi thế. Sao anh lại chọn em?" Anh hỏi lại sao em so sánh mình với người ta, My bảo chỉ tò mò, anh đáp vì em khác biệt, My hỏi khác biệt như nào — anh chốt: "Em ngủ không ngáy, còn mấy cô kia ngủ ngáy to lắm." Rồi anh bắt chước tiếng ngáy to ngay trên đùi cô. **Twist cuối:** My bật dậy, hất đầu anh ra khỏi đùi, gọn một chữ: "Cút."

**Nguồn ý tưởng:** reel của Chuyện đời daily, caption "Lý do vợ chọn chồng vì ngủ không ngáy 😂😂😂 #giaitri #chuyendoidaily #vochong #xuhuong #viral", 29,95 giây, 1440×2560, đăng 2026-11-20, 22 likes / 1 comment lúc xem qua Facebook. Link Richard gửi: https://www.facebook.com/share/r/19bG9Zep7h/?mibextid=wwXIfr — reel gốc (id 1687774499562746). Video gốc đã lưu tại `input/references/source-reel-chuyen-doi-daily-ngu-khong-ngay.mp4` (1440×2560, 29,95s, sha256 `a5c04b23d8766ba37abc8acc21474b3f28be4ef681a756d95bcec562a5d5cc16`). Toàn bộ thoại dưới đây viết lại hoàn toàn sang giọng Bắc, đổi chiều hỏi đáp theo lệnh Richard (xem "Lưu ý khi chuyển thể"); không copy thoại gốc.

**Cơ chế hài:** leo thang hỏi dồn — 3 câu hỏi liên tiếp ("sao chọn em?" → "sao so sánh?" → "khác biệt như nào?") đẩy anh vào thế phải nêu lý do cụ thể, rồi lý do đó lại là một lời so sánh với "mấy cô kia" — đúng thứ My vừa cấm. Cú chốt nằm ở chữ "Cút.": cô không tranh luận, đuổi luôn.

**Điểm khác lớn nhất so với reel gốc — THEO LỆNH RICHARD 22/11:**

- **Đổi chiều hỏi (15:23):** reel gốc là **chồng hỏi vợ** ("Sao vợ lại chọn chồng?"). Draft đổi thành **My hỏi Nam** ("Sao anh lại chọn em?"). Đổi luôn vị trí vật lý cho khớp: gốc chồng nằm gối đầu lên đùi vợ → draft **My nằm gối đầu lên đùi Nam**, Nam ngồi vuốt tóc My. Người hỏi là người nằm, người trả lời là người ngồi — giữ đúng cấu trúc gốc, chỉ đổi vai.
- **Kết "Cút." (15:23):** reel gốc kết bằng reaction câm — chồng bật dậy ôm đầu sốc, không thoại. Draft thay bằng My nói **"Cút."** rồi hất đầu anh ra khỏi đùi. Đây là cú chốt kiểu Thảo My (cà khịa, deadpan) thay cho sốc câm của bản gốc.
- **Vợ chồng → bạn trai/bạn gái:** reel gốc là vợ chồng đã cưới. Series đang ở chặng 1 hẹn hò nên draft chuyển thành bạn trai/bạn gái, xưng hô anh/em, "mấy ông kia" → "mấy cô kia". Nếu Richard muốn giữ nguyên vợ chồng thì tập này không thuộc chặng hẹn hò — phải để dành tới chặng cưới, hoặc làm ngoại truyện ngoài series (như đã ghi ở ep022).

## Khóa nhân vật và bối cảnh

### Thảo My (sh010, sh030, sh050, sh070)
- Mặt/tóc: `thao-my-face-front-v002.png`; body: `thao-my-body-front-v003-face-v002-review.png`. Nguồn tại `02_characters/thao-my/approved/`.
- Trang phục: **đề xuất theo reel gốc — váy lụa hai dây màu kem, tóc dài xõa** (vợ trong reel gốc). Chưa chốt: giữ đồ này hay đổi sang đồ thường ở nhà; xem `wardrobe.md`.
- Son đỏ + móng tự nhiên (quy tắc QC 19/11: ghi rõ trong mọi image prompt, kiểm tra từng frame).
- Diễn xuất: sh010 tò mò, nằm ngước nhìn anh hỏi; sh030 nũng nịu, chống chế "chỉ tò mò"; sh050 háo hức chờ câu trả lời; sh070 bật dậy, hất đầu anh ra, mặt tỉnh bơ nói "Cút.", giữ mặt My 2s cuối.

### Chàng trai (sh020, sh040, sh060) — CHỐT: Nam ep008 (22/11/2026)
- Mặt: `02_characters/nam/approved/nam-front-v002.jpg` (sha256 `340a246d8119201bc28bd18721fede3cb2a14a44fac1e003efae2ca3b92a0d1f`, đã duyệt 21/11). Nhân vật Flow "Nam" đã tạo xong ở project ep008 (`CNTM · EP008 · Con Nhỏ Đó`, character_id `c759064c-1e4c-4fe7-86ef-54ab519029bc`, reusable) — khi làm frame ep026 thì tải ảnh ref này vào project riêng của ep026, không dùng chung asset giữa các project.
- Reel gốc: chồng trẻ, áo thun be, quần xám, ngồi sofa vuốt tóc vợ.
- Trang phục trong tập: áo thun be + quần xám như reel gốc (buổi hẹn ở nhà My, tối — khác buổi công viên ep025).
- Diễn xuất: sh020 ngạc nhiên, hỏi lại; sh040 tự tin, cười; sh060 đắc ý nói câu chốt, rồi nhắm mắt bắt chước tiếng ngáy to.

### Bối cảnh
- Phòng khách căn hộ hiện đại, buổi tối, đèn vàng ấm, sofa be dài. My nằm gối đầu lên đùi Nam; Nam ngồi vuốt tóc My. Phía sau: tủ rượu gỗ, đèn led, rèm nâu, tranh treo tường.
- Location: phòng khách căn hộ — có trong `03_locations/` (phòng khách căn hộ 50 m², đang chờ duyệt). Chưa chốt: dùng location này hay tạo location mới cho buổi tối.

## Storyboard (draft — 7 shot × 8s = 56s)

7 shot theo đúng 6 câu thoại của reel gốc (đã đổi chiều) + 1 shot chốt "Cút.". Reel gốc 29,95s → 56s vì mỗi shot Flow 8s. 56s vượt chuẩn 40s của series (bằng ep021 rev2, 56s) — phương án cắt ghi ở "Lưu ý khi chuyển thể".

| Shot | Người nói | Thoại tiếng Việt | Từ | Một hành động chính | Góc máy/biểu cảm | Thời lượng |
|---|---|---|---|---|---|---|
| sh010 | Thảo My | "Anh ơi, ngày xưa anh nhiều người theo đuổi thế. Sao anh lại chọn em?" | 15 | Nằm gối đầu lên đùi anh, ngước nhìn hỏi | Cận vừa, sofa | 8s |
| sh020 | Chàng trai | "Sao em lại so sánh mình với người ta thế?" | 10 | Ngồi vuốt tóc My, ngạc nhiên hỏi lại | Cận vừa, sofa | 8s |
| sh030 | Thảo My | "Em tò mò mới hỏi mà." | 6 | Nũng nịu chống chế, cười | Cận vừa, nằm | 8s |
| sh040 | Chàng trai | "Vì em khác biệt so với mọi người?" | 8 | Tự tin, cười, tay vẫn vuốt tóc | Cận vừa, ngồi | 8s |
| sh050 | Thảo My | "Khác biệt như nào hả anh?" | 6 | Háo hức chờ câu trả lời | Cận vừa, nằm | 8s |
| sh060 | Chàng trai | "Em ngủ không ngáy, còn mấy cô kia ngủ ngáy to lắm." | 12 | Đắc ý nói câu chốt, rồi nhắm mắt bắt chước tiếng ngáy to | Cận vừa, ngồi | 8s |
| sh070 | Thảo My | "Cút." | 1 | Bật dậy, hất đầu anh ra khỏi đùi, tỉnh bơ | Cận vừa, giữ mặt My 2s cuối | 8s |

**Câu chốt quotable:** "Cút."

**Hook 3 giây:** "Sao anh lại chọn em?"

## Lưu ý khi chuyển thể (cần Richard chốt)

- **Đổi chiều hỏi (ĐÃ LỆNH 22/11, 15:23):** "Đổi thành sao anh lại chọn em" — draft đã đổi toàn bộ: My hỏi, Nam đáp; vị trí nằm/ngồi đổi theo. Câu mở đầu giữ cấu trúc gốc ("ngày xưa anh nhiều người theo đuổi thế") chỉ đổi đại từ.
- **Kết "Cút." (ĐÃ LỆNH 22/11, 15:23):** "xong đoạn cuối là ThaoMy nói cút" — sh070 My nói "Cút." + hất đầu anh ra. Thay cho reaction câm của reel gốc (chồng ôm đầu sốc). Nếu Richard muốn giữ cả hai (sốc câm rồi mới "Cút.") thì thêm sh080 câm 8s → tổng 64s, quá dài — không đề xuất.
- **Chàng trai là ai (ĐÃ CHỐT 22/11):** Nam ep008 — Richard gật widget "Duyệt, dùng Nam ep008".
- **sh060 có 2 beat:** thoại chốt (~4s) + bắt chước tiếng ngáy to (~3s) trong cùng 1 shot 8s — đúng nhịp reel gốc (câu chốt 15–18s, ngáy 18–22s). **Rủi ro:** Veo có thể không sinh ra tiếng ngáy thật (chỉ há miệng không tiếng, hoặc đọc thành lời). Fallback: chèn SFX tiếng ngáy ở hậu kỳ (tìm trên Freesound, ghi nguồn/license vào manifest) hoặc giữ hình miệng há + phụ đề, không cần tiếng ngáy thật. Ghi rõ để lúc gen/QC kiểm tra tiếng ngáy có thật không.
- **56s vượt chuẩn 40s:** bằng ep021 rev2 (56s, đã có tiền lệ). Phương án cắt nếu Richard muốn gọn: bỏ sh030 ("Em tò mò mới hỏi mà" — chỉ là nhịp thở) → 6 shot / 48s. Không cắt thêm vì 5 câu còn lại đều mang twist.
- **Giọng:** thoại viết giọng Bắc, mỗi câu ≤18 từ — đúng ngân sách Flow 8s. sh070 chỉ 1 từ "Cút." — đọc dứt khoát, deadpan, không kéo dài.
- **Trang phục My:** váy lụa hai dây màu kem theo reel gốc — chưa chốt, xem `wardrobe.md`. Bộ này không thuộc sản phẩm affiliate hiện có.
- **Không affiliate:** sofa + trang phục ở nhà chưa thuộc sản phẩm affiliate hiện có; chưa gắn link, chưa đăng.
- **Outro kênh gốc bỏ:** reel gốc kết bằng cảnh studio cầm biển "Chuyện đời muôn vẻ / Cười khỏe mỗi ngày" — chỉ là tagline kênh, không đưa vào draft.
- **Phụ đề cháy sẵn:** reel gốc có phụ đề hồng cháy sẵn trong video ("chồng ngủ ko ngáy", "mấy ông kia ngủ ngáy to") — đó là chữ của bản gốc, không phải phụ đề series; khi dựng thì dùng phụ đề Boxed của series như mọi tập.

## Tài sản và prompt

Khai báo trong `episode.yaml`. Chưa có frame, chưa có prompt ảnh/motion — làm sau khi Richard duyệt kịch bản.

## Hậu kỳ

Chưa tới bước này. Dự kiến: giữ tiếng Veo gốc nếu giọng Bắc, lồng clone ThaoMy cho shot My nếu lệch giọng; giữ giọng nam gốc như ep008 (Nam giữ giọng Veo gốc). Laugh Track 1 ở cú chốt sh070 ("Cút.") nếu Richard muốn. SFX tiếng ngáy ở sh060: dùng tiếng Veo nếu có thật, không thì chèn SFX Freesound ở hậu kỳ (ghi nguồn/license vào manifest).
