# ep022 — Lau Quanh

Series: **Thảo My và chó Báo**. Bản r01 · 05/12/2026 · **CHỐT 05/12 — Richard duyệt kịch bản** (review 14:20 verdict CẦN SỬA, đã sửa lỗi giọng Báo + chốt 4 quyết định, xem "Quyết định CHỐT 05/12"). Hồ sơ generation đã lập (episode.yaml + prompts + manifest), chưa tạo frame/clip.

Nguồn: https://chatgpt.com/share/6b13684f-b2b4-83ec-9c6e-a9c24e39d75e — đã đọc hội thoại chia sẻ ngày 05/12/2026, gồm 17 concept Grok, các concept bổ sung và bản “TẬP 06 – BÁO CẢN TRỞ DỌN NHÀ”. Số Tập 06 thuộc nguồn, chuyển vào slot ep022 của repository theo yêu cầu Richard; không coi năm tập trước trong hội thoại là video đã sản xuất.

## Nội dung

My lau nhà, còn đúng chỗ Báo nằm. Chị nhắc nhường đường; Báo đáp đúng hai từ: **“Lau quanh.”** My đành làm thật. Góc từ trên xuống cho thấy sàn sạch trừ một “hòn đảo” khô mang hình dáng Báo.

Giữ chất hài bằng tư thế chó thật và vẻ tỉnh bơ, không thêm bài diễn văn hoặc tiết lộ nguồn gốc Báo. Điểm khác ep021 chiếm sofa: My đang làm việc, Báo đưa giải pháp có lợi cho mình; cú chốt nằm ở hình ảnh sàn nhà.

## Storyboard

Mục tiêu dựng **18–20 giây**, cho phép ngắn hơn chuẩn 25–40s để giữ nhịp của tập mẫu. Ba clip Flow nguồn khoảng 8s/clip; shot cuối là ảnh tĩnh dựng riêng. Thời lượng dưới đây là dự kiến, chưa thử giọng hoặc render.

| Shot | Người nói và thoại nguyên văn | Một hành động chính | Góc máy | Thời lượng dựng dự kiến | Tham chiếu dựng frame |
|---|---|---|---|---|---|
| sh010 | My ngoài hình: “Báo, dịch ra chị lau cái nào.” | Báo nằm giữa sàn, vẫy đuôi một lần; đầu lau dừng cạnh nó | Toàn vừa thấp, máy tĩnh, chỉ thấy Báo và đầu lau | 0–4s | Ref Báo + bối cảnh phòng khách kế thừa ep021, đổi ánh sáng ban ngày; chưa có frame duyệt |
| sh020 | Báo: “Lau quanh.” | Báo liếc sang My, thân vẫn nằm nguyên | Cận ngang tầm mắt Báo, máy tĩnh | 4–8s | Cùng ref Báo, cùng hướng đầu và ánh sáng sh010 |
| sh030 | Không thoại | My nhìn xuống, thở dài | Cận vừa My cầm cán lau, không có Báo trong khung | 8–12s | Mặt/body My + thử 2 bộ cherry (A pijama trắng / B váy lụa cherry) + cùng phòng khách |
| sh040 | Không thoại | Ảnh tĩnh: Báo nằm giữa khoảng sàn khô, xung quanh hơi ẩm sau lau | Từ trên xuống, toàn thân Báo, không có người | 12–18/20s | Cùng ref Báo và sàn sh010, frame riêng chờ duyệt |

Hook: ngay frame đầu, Báo chắn đường đầu lau; nghe My nhắc trong 3 giây đầu. Không cần title mở đầu.

Cú chốt: cắt từ mặt My sang góc cao thấy chị đã “lau quanh” thật. Chỉ cần tương phản độ ẩm tự nhiên, không vũng nước hay sàn trơn bóng quá mức. Nếu ảnh không thể hiện được rõ, dùng đường viền nét đứt mảnh và chữ **“Dọn nhà: 99%”** ở hậu kỳ như đề xuất trong nguồn; đây là phương án chờ duyệt, không mặc định thêm đồ họa.

## Khóa nhân vật, giọng và continuity

- My: mặt/tóc từ `02_characters/thao-my/approved/thao-my-face-front-v002.png`; body `02_characters/thao-my/approved/thao-my-body-front-v003-face-v002-review.png`. Son đỏ, móng tự nhiên. Trang phục theo `wardrobe.md` — thử 2 bộ cherry, chưa chốt.
- Báo: `02_characters/ghost/approved/ghost-golden-front-v001.webp`; Golden Retriever trưởng thành, lông vàng mật ong, hình thể chó thật, không đồ mặc hoặc động tác tay người. Giữ nguyên đường dẫn `ghost`, dùng tên Báo trong nội dung.
- Bối cảnh: đề xuất dùng lại bố cục phòng khách ep021, ban ngày vào buổi khác. Chưa chọn frame/location đã duyệt cho ep022; không tự nâng trạng thái nguồn phòng khách.
- sh010: clip không thoại; câu My ngoài hình ghép clone ThaoMy ở hậu kỳ. sh020: chỉ Báo nói — **CHỐT 05/12: tắt hẳn tiếng Veo gốc, lồng clone Báo (preset BaoClone, mẫu ep019 sh050, đã dùng ep020/ep021 và được Richard duyệt)**; quyết định native 02/12 đã bị thay bằng lồng clone từ 04/12. Motion prompt sh020 vẫn giữ câu thoại để khẩu hình khớp khi lồng (theo mẫu ep021). Không áp dụng prompt “no dialogue/no mouth movement” của nguồn vào shot có thoại.
- Không cho My và Báo nói chung một lượt Flow. Duy trì đúng một frame đầu đã được Richard xem và duyệt trước từng lần gen.

## Quyết định CHỐT 05/12 (Richard, sau review r01)

- Thời lượng **18–20s** chấp nhận — tập gag ngắn, phá chuẩn 25–40s có chủ đích.
- Wardrobe: **THỬ 2 bộ cherry** (thay quyết định áo thun xanh nhạt + quần kem lúc 14:27) — A: bộ pijama trắng họa tiết cherry đỏ (ảnh 11/12); B: váy lụa trắng họa tiết cherry xanh (ảnh 01/12). Chưa chốt bộ nào — dựng 2 frame sh030, Richard chọn sau khi xem.
- Text **"Dọn nhà: 99%"** duyệt làm fallback ở hậu kỳ nếu ảnh không thể hiện rõ tương phản khô/ướt — KHÔNG đưa vào prompt Flow.
- Location: phòng khách ep021, ban ngày; frame duyệt trước khi gen theo luật frame-first.
- Hook giữ như bản nháp (chỉ Báo + đầu lau, My ngoài hình).
- sh040 là ảnh tĩnh: dựng bằng Nano Banana sửa từ frame sh010 đã duyệt, trình frame cho Richard duyệt trước khi dùng; generation gate chỉ áp cho sh010–sh030.

## Hậu kỳ dự kiến

Hard cut; crop icon Veo khi có trước lớp chữ. Remotion BasicCaptions boxed cho hai câu thoại, kèm SRT. Không dùng CapCut theo hướng dẫn nguồn làm quy trình mặc định. Không nhạc nền, không tiếng thông báo giữa tập; một SFX Freesound phù hợp ở cú lộ toàn cảnh sh040, chọn và ghi license khi thực sự dựng. Không lấy ảnh web minh họa trong hội thoại làm nguồn nhận diện hoặc asset sản xuất.

Không chỉ định affiliate/chổi lau cụ thể, chưa gắn link. Project Flow chưa có (tạo khi chuẩn bị frame). Hồ sơ generation đã lập 05/12 (episode.yaml + prompts + manifest.yaml), validator mặc định pass; generation gate chưa chạy (chờ frame duyệt + project). Thời lượng khóa chưa có — chốt khi dựng master.

## Caption đề xuất

Dọn nhà gần xong rồi. Còn mỗi sếp chưa duyệt mặt bằng. 🐶

#ChuyenNhaThaoMy #Bao #GoldenRetriever #LauQuanh
