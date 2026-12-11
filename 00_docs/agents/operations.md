# Điều phối Muse, đo lường, affiliate và lưu trữ

Tách từ `AGENTS.md` ngày 2026-12-10; bản gốc: [archive/AGENTS-full-2026-12-10.md](archive/AGENTS-full-2026-12-10.md).

## Muse Spark và tracker — chốt 2026-11-16

- `00_docs/production-workflow.md` là tài liệu giao việc cho Muse Spark. Chủ dự án dùng nhiều tài khoản Muse, mỗi tài khoản một tập. Tài khoản Muse ≠ tài khoản Google Flow.
- Trước khi làm: đọc/cập nhật `00_docs/production-tracker.csv` (mã tài khoản, tập, trạng thái, URL Flow, thời điểm, nguồn phân công). Không tự nhận tập khác/ghi đè người phụ trách; mã tài khoản không chứa secret. Ghi tiến độ vào `work-log.md` của tập, cập nhật repository sau từng mốc.
- Chốt hướng dẫn ≠ đã tạo Schedule hay đã biết phân công/trạng thái đăng. Giữ trạng thái chưa xác minh tới khi có bằng chứng.

## Đăng bài và đo lường

- `07_analytics/publications.csv`: từng bài theo nền tảng, URL, ngày đăng, revision, bằng chứng. Sản xuất xong ≠ đã đăng; `unknown` = chưa xác minh.
- Schedule hằng tuần theo `07_analytics/weekly-review-instructions.md`: đo số liệu thật, review nội dung/phản hồi trong phạm vi truy cập, lưu snapshot/báo cáo, đánh dấu lần chạy, cập nhật ngược repository. Chỉ báo đã đồng bộ remote sau push kiểm chứng; thiếu quyền thì báo rõ, giữ local/patch.
- Mục tiêu Facebook (2026-12-07): từ 186,5 views/video (người dùng cung cấp, chưa đối soát) lên gần 1.000, ≥3 bình luận/video, có share đầu tiên. Không ghi mục tiêu thành kết quả.
- Lịch/giờ đăng và mục tiêu số lượng trong tài liệu là giả thuyết thử nghiệm. Mốc “14 ngày chưa affiliate” là gợi ý cũ, không ràng buộc.

## Affiliate — chốt 2026-11-16

- Chỉ lưu link được cung cấp trong `04_products/affiliate-links.csv`; đề xuất tập/ngữ cảnh trong `affiliate-suggestions.csv`. Chưa có link thật thì không tự tạo URL.
- Gợi ý ≠ đã duyệt/đã gắn; không tự sửa kịch bản/gen media vì gợi ý. Chưa đo click/đơn/hoa hồng khi chưa triển khai. `affiliate-placements.csv` chỉ dùng khi có kế hoạch gắn cụ thể hoặc bằng chứng.
- Thử nội dung có ngữ cảnh sản phẩm từ sớm; chỉ bật affiliate khi có quyền, sản phẩm và tư liệu xác thực.

## Lưu trữ và dọn backup — chốt 2026-12-02

- Chỉ giữ tư liệu đã dùng và ảnh/nguồn váy đã chọn hoặc sẽ dùng: nguồn nhận diện đã duyệt, frame đã dùng, clip nguồn của take được chọn, hồ sơ chữ (kịch bản, prompt, episode.yaml, manifest, SRT, nguồn/license, work-log, URL Flow và bài đăng).
- Sau khi đối chiếu bản đã chọn: xóa take bị loại, version không dùng, bản sao dư, render/preview trung gian, media QC/thử. Trước khi xóa kiểm tra tài sản có được tập khác dùng hoặc là trang phục sẽ dùng lại; chưa rõ thì giữ và ghi chú.
- Video cuối dùng để upload, không backup lâu dài; sau khi xác minh đã đăng hoặc có yêu cầu xóa thì dọn bản local. Không xóa bản duy nhất còn cần; không suy ra đã đăng từ việc có master/đã xóa file.
- Trong lúc dựng vẫn giữ nguồn và master tốt cho đến khi bản thay thế đạt QC.
- Ghi file đã dọn vào work-log của tập. Lịch sử: `00_docs/cleanup-*.json`; chính sách: `00_docs/backup-policy.md`. Đối chiếu danh sách dọn trước khi kết luận file thất lạc.
- Không viết lại lịch sử Git, force-push, hay coi xóa file local là đã giảm dung lượng Git/đã đồng bộ remote.
