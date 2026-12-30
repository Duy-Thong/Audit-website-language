# Handoff: Quy Trình Review Bổ Sung (Bài Mới / Ngôn Ngữ Mới — Không Chạy Lại Phần Đã Xong)

Tài liệu này giúp phiên AGY tiếp theo **chỉ review đúng phần dữ liệu mới hoặc ngôn ngữ mới**, không tốn token đọc lại các bài/ngôn ngữ đã hoàn tất.

---

## 1. Kiểm tra dữ liệu mới & trạng thái đã review
Chạy lệnh sau từ thư mục gốc repo:
```bash
python scripts/agy/sync_status.py --save
```
Mở `data/crawl_and_review_status.json` (hoặc xem stdout) để biết chính xác:
- `i18n_pending_locales`: các ngôn ngữ mới chưa review trong `data/i18n/`
- `functional_pending`: từng trang chức năng và danh sách `locales` mới chưa review
- `articles.pending_items`: danh sách `{"file": "<slug>.json", "locales": [...]}` **chỉ gồm các bài mới hoặc các ngôn ngữ mới trên bài cũ** (đã đối chiếu với `scripts/agy/review_state.json`).

---

## 2. Tạo batch chỉ cho phần chưa review
```bash
python scripts/agy/make_batches.py --only-new
```
`scripts/agy/batches.json` sẽ có dạng mỗi phần tử là:
```json
{"file": "<slug>.json", "locales": ["th"]}
```
- Nếu là **bài mới** (đủ 7 ngôn ngữ mới): `locales` sẽ chứa cả 7 ngôn ngữ chưa review.
- Nếu là **ngôn ngữ mới** (vd `th`) thêm vào `scripts/config.py`: `locales` trên các bài cũ **chỉ chứa `["th"]`** — subagent tuyệt đối bỏ qua các ngôn ngữ cũ đã review.

---

## 3. Prompt chuẩn cho `self` subagent (tiết kiệm token, chỉ chấm `locales` được giao)
Chia mỗi batch 20 bài thành các phần 4–5 bài giao cho `self` subagent song song (không dùng `research` vì `research` không ghi được file):

```text
Bạn review chất lượng dịch cho website Deep Culture (văn hóa Việt Nam).
Đọc danh sách item được giao từ `scripts/agy/batches.json` (mỗi item có `file` và `locales`).
QUY TẮC BẮT BUỘC:
1. KHÔNG dùng Python hay script tự dịch. Dùng `read_file` đọc `data/articles/by-slug/<file>`.
2. CHỈ đối chiếu bản `vi` với ĐÚNG các ngôn ngữ liệt kê trong `item["locales"]`; BỎ QUA mọi ngôn ngữ khác để tránh trùng lặp và tốn token.
3. BỎ QUA phần thẻ đề xuất cuối trang (từ mốc "ĐỊA ĐIỂM GẦN ĐÂY", "CÁC ĐỊA ĐIỂM KHÁC", "BÀI VIẾT LIÊN QUAN" trở về cuối).
4. BỎ QUA `description` nếu bản `vi` bị cắt cụt kết thúc bằng `...` hoặc `…`.
5. `suggestion` CHỈ ghi chuỗi bản dịch thay thế trực tiếp (không câu hướng dẫn, không cắt `...`, không NO-OP, không sót chữ Việt có dấu trong ja/ko/zh, không sót Hanzi ngoài ngoặc trong ko).
6. Ghi kết quả ra file JSON trong thư mục scratch của hội thoại dạng `{"articles": {"<slug>": [issues]}}` (bài không lỗi để `[]`).
```

---

## 4. Đánh dấu đã review, xuất riêng đợt mới & gộp `all-bugs/`
1. Xuất kết quả **riêng của lần chạy mới** vào thư mục `audit-reports/agy_<run_id>/all-bugs/` (cập nhật `OUT_DIR` trong `scripts/config.py` trước khi xuất):
```bash
python scripts/agy/mark_reviewed.py --from-batches
python scripts/agy/render_articles.py
python scripts/agy/export_consolidated_json.py
python scripts/agy/validate_all_bugs.py --dir audit-reports/agy_<run_id>/all-bugs
```
2. Sau khi đã review & validate xong lần chạy mới, gộp toàn bộ các đợt `agy_*/all-bugs/` ra thư mục tổng `audit-reports/all-bugs/` cho Dev:
```bash
python scripts/agy/merge_all_bugs.py --dry-run
python scripts/agy/merge_all_bugs.py
python scripts/agy/validate_all_bugs.py --dir audit-reports/all-bugs
```
- `mark_reviewed.py --from-batches` cập nhật `scripts/agy/review_state.json` để các bài/ngôn ngữ vừa xong **không bao giờ bị chạy lại** ở các lần sau.
- `validate_all_bugs.py --dir ...` xác nhận 100% file trong `all-bugs/*.json` đạt chuẩn (`total_issues`, `1` item = `1` `locale`, `0` lỗi `suggestion`).
