# Phòng khách căn hộ Thảo My — v001

- Ngày tạo: 2026-11-15; công cụ image_gen tích hợp.
- Trạng thái: chờ người dùng duyệt, chưa phải location master.
- Yêu cầu: phòng khách chung cư Thảo My ở, căn hộ 50 m², theo ảnh người dùng gửi.
- Diễn giải thiết kế: 50 m² là tổng căn hộ; phòng khách nhỏ khoảng 10–12 m² là đề xuất, không phải số đo đã xác minh.
- Ảnh nguồn: `source/user-reference.png`.
- Đầu ra: `review/thao-my-living-room-v001.png` (1536×1024).
- Không người; sofa be trái, ban công cuối phòng, nội thất gỗ và rèm nâu theo tham chiếu. Chưa dùng làm frame tập nào; khung ngang dùng để duyệt bối cảnh, frame sản xuất dọc cần dựng riêng.

## Dùng lại cho các tập Ghost — ghi 2026-11-29 (Richard)

- Project Flow ep016 "CNTM · EP016 · Last Christmas": https://flow.google.com/project/32a1fa8f-d196-4f03-95db-decbfa184f07 (acc tinphim2016@gmail.com, PLUS). 4 frame đã duyệt của ep016 nằm trong project này — dùng lại qua picker **"Chọn dự án"** trong Flow, KHÔNG upload lại, KHÔNG gen lại.
- 4 frame (bản byte-identical trong repo, `05_episodes/ep016-last-christmas/input/frames/`):
  - `sh010-frame-v1.png` — sha `392ab83e…` — My nằm sofa, tai nghe đen, cây thông nhỏ sau lưng, đèn ấm.
  - `sh020-frame-v1.png` — sha `2f67c7fa…` — CU mặt, nhắm mắt, nền phòng khách mờ.
  - `sh030-frame-v1.png` — sha `9ff409bb…` — My ngồi sofa cầm giày cao gót đen.
  - `sh040-frame-v1.png` — sha `79de02ee…` — My ngồi dậy cầm điện thoại, cây thông + quà góc phải.
- Lưu ý: 4 frame này CÓ người (My) — dùng làm ref bối cảnh phòng khách + cây thông Noel, không phải location trống. Location trống v001 (`review/thao-my-living-room-v001.png`) vẫn chưa duyệt, chưa dùng cho tập nào.
- Frame sh010 có Flow edit URL: https://flow.google.com/project/32a1fa8f-d196-4f03-95db-decbfa184f07/edit/1f8d9059-c578-4e7b-a051-451a1fb581e4 (ghi trong work-log ep016). Flow trả cùng URL này cho các lần sửa frame khác trong project — chưa xác minh là asset ID riêng từng frame, nên 3 frame còn lại để `flow_image_asset_id: null` trong episode.yaml. Đường dẫn dùng lại chắc chắn là URL project + picker.
- Mục đích: các tập Ghost xuất hiện (ep026–ep028, draft) lấy lại phòng khách + cây thông Noel này làm bối cảnh, tránh upload/gen lại.

## Prompt

Use case: photorealistic-natural. Create one photorealistic location reference photograph for Thao My's modest Vietnamese apartment, using the supplied interior photo as the primary layout and design reference. The ENTIRE APARTMENT is approximately 50 square meters; this is its compact living room, roughly 10–12 square meters, not a 50-square-meter living room. Faithfully retain the reference's narrow rectangular proportions and arrangement: small beige fabric two-seat sofa against the LEFT wall, two pastel abstract prints above it, beige cushions and casually draped cream knitted throw; small pale wood rounded rectangular coffee table centered on cream rug with a small ceramic flower vase and a couple of books; dark warm wood floor; large sliding balcony glass doors straight ahead with white sheer curtains and floor-to-ceiling taupe brown curtains; low wood cabinet along RIGHT wall; closed wood interior door on right, small Vietnamese household worship shelf high on right wall, partial rounded wall mirror and slim wood console at near right edge. Cozy lived-in contemporary Vietnamese home, affordable tasteful furniture, warm off-white walls, believable compact furniture scale and circulation. Keep the floor space in front of sofa usable for filming an actor. Soft natural late-morning daylight through the balcony, realistic exposure retaining interior details, subtle texture, cinematic but natural. Landscape 3:2 establishing photograph from entrance at eye height, approximately 28–35mm lens, straight vertical walls, no fisheye or exaggerated spaciousness. No people, no text, no logos, no watermarks, no luxurious penthouse styling, no extra rooms or duplicate furniture. One coherent room, no collage.
