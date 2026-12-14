# ep043 — Cướp Đẹp Trai

Bản sửa `r03` ngày 14/12/2026 (làm lại mở đầu `sh010` vào thẳng xung đột *"Khoan giật túi đã anh cướp..."* ngay trong 2 giây đầu + bổ sung **hộp câu hỏi kết 2 vế kiểu bài ảnh** ở 3 giây đóng băng cuối `sh060` + lập đủ 12 prompt ảnh/motion và ghi rõ checklist sửa lỗi continuity của 6 frame `v1` trước khi gen). Giữ nguyên toàn bộ 6 file ảnh `input/frames/sh010..sh060-frame-v1.jpg` không ghi đè.

**Title trên video (pill vàng #FFD400, 2s đầu + bìa):** "Bị cướp nhưng cướp cao 1m8"
**Caption đăng bài (1 dòng ngắn, luật 12/12):** "Bị giật túi giữa phố nhưng tên cướp cao 1m8 chưa có người yêu. 🐶"

## Mở đầu 2 giây, twist và câu hỏi kết

- **Hook 2 giây đầu (`sh010`):** Bỏ cụm rào đón *"Anh ơi, trước khi..."*, đập thẳng hành động + danh xưng vào giây đầu tiên: *"Khoan giật túi đã anh cướp, cho em hỏi nhanh một câu được không?"* (14 từ).
- **Twist (`sh060`):** *"Còn em nữa, anh lấy em đi!"* *(Phương án twist lật kèo phũ/mất dạy hơn nếu Richard muốn đổi khi sửa lại frame `sh060`: "Cao mét tám mà đi giật túi lẻ thảo nào ế, cầm hai chục ăn sáng rồi đi xin việc đi anh!")*.
- **Câu hỏi kết 2 vế (hộp chữ trắng nền đen ~3s cuối trên frame đóng băng `sh060` — giữ đúng hướng nhìn ngước lên tay cướp của `sh060`, không lệch eye-line):**
  > *"Gặp tên cướp đẹp trai cao mét tám — bạn hô hoán chạy ngay hay đứng lại xin số?"*
- **Gợi ý kích share (comment ghim):** *"Tag con bạn mê trai bất chấp nguy hiểm của bạn vào đây."*

## Storyboard (`r03` — 6 shot, mục tiêu dựng ~34–38s)

| Shot | Người nói | Thoại nguyên văn (1 câu ≤15 từ) | Từ | Một hành động chính | Góc máy | Ghi chú |
|---|---|---|---|---|---|---|
| sh010 | Thảo My | "Khoan giật túi đã anh cướp, cho em hỏi nhanh một câu được không?" | 14 | Tay cướp chìa tới túi, My quay lại giơ tay xin dừng | Cận vừa My + tay cướp | **Hook 2s** ("Khoan giật túi đã anh cướp") |
| sh020 | Thảo My | "Anh có người yêu chưa ạ?" | 6 | Ngước nhìn lên mỉm cười tò mò | Cận vừa My | Ngước mắt gợi chiều cao 1m8 |
| sh030 | Anh cướp | "Chưa." | 1 | Tay cướp khựng lại lúng túng giữa không trung | POV tay cướp + My | Beat lúng túng đầu tiên |
| sh040 | Thảo My | "Đẹp trai cao mét tám thế này mà đi cướp, phí của giời anh ạ!" | 15 | Ngước nhìn lên tủm tỉm cười khen thẳng | Cận vừa My | Khớp tư thế ngước cười `sh040` |
| sh050 | Thảo My | "Thế anh lấy điện thoại em đi, chìa khóa xe trong túi này luôn." | 14 | Tỉnh bơ chìa iPhone ốp trong MagSafe (`aff-0003`) + túi có chìa khóa | Cận vừa My + đạo cụ | Khoe rõ vòng MagSafe trắng `aff-0003` |
| sh060 | Thảo My | "Còn em nữa, anh lấy em đi!" | 7 | Cười tươi chìa tay ra, tay cướp khựng hẳn; đóng băng ~3s hiện hộp câu hỏi kết | Cận vừa My + tay cướp | **Twist + SFX** → **Hộp câu hỏi 2 vế 3s** |

## Cảnh báo QC trên 6 frame `v1` hiện có (cần Richard quyết trước khi gen clip)

6 file `input/frames/sh010..sh060-frame-v1.jpg` (`frame_status: pending_review`) được giữ nguyên byte, nhưng qua kiểm tra mắt có **3 lỗi continuity cần lưu ý trước khi tốn 60 credit gen clip**:
1. **Tay áo tên cướp nhảy 4 kiểu:** vest đen (`sh010`) → tay trần không áo (`sh030`) → áo khoác xám rêu cài cúc (`sh050`) → áo gió đen bo chun (`sh060`).
2. **Túi hồng nhảy kiểu & nhảy vai:** nắp gập dây xích (`sh010`–`sh040`, `sh060`, nhảy vai trái ↔ phải) biến thành túi hộp quai xách cứng ở `sh050`.
3. **Biển chữ giả AI lộ rõ sát đầu My:** `sh040` (*"TRÁ HỊNH / KHẤC"*) và `sh060` (*"BƠI THỊ TẾ HÀNH"*).
*(Bộ 12 prompt mới trong `input/prompts/` đã khóa sẵn "cánh tay áo khoác đen đồng nhất + túi hồng đeo vai trái + nền phố mờ sạch không biển chữ giả" để sửa Nano Banana 0 credit ngay khi Richard lệnh).*

## Hậu kỳ & Affiliate

- My giữ native nữ miền Bắc (lệch thì lồng clone `ThaoMy`); giọng cướp `sh030` ("Chưa.") giữ native nam.
- Title pill vàng `#FFD400` 2s đầu + bìa; BasicCaptions boxed + `.srt` rời; hộp câu hỏi kết 3s cuối trên frame đóng băng; 1 SFX tại `sh060`.
- Affiliate `aff-0003` (ốp Slimcase MagSafe): chỉ gắn ở comment sau khi lên sóng khi kênh đủ mốc hoặc có lệnh riêng của Richard.
