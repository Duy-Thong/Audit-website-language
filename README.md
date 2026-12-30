# Deep Culture (`v3-deepculture.vercel.app`) — i18n & Full-Site Language Audit

Lưu trữ toàn bộ dữ liệu trích xuất (không thao tác trình duyệt) và báo cáo kiểm thử ngôn ngữ cho **8 ngôn ngữ** (`vi`, `en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`) của `https://v3-deepculture.vercel.app/`.

## Bắt đầu nhanh cho người vận hành (Non-Tech — Chỉ dùng AGY)

Mở hướng dẫn trọn gói tại **[`docs/HUONG_DAN_VAN_HANH_NON_TECH.md`](./docs/HUONG_DAN_VAN_HANH_NON_TECH.md)** (có sẵn câu prompt copy-paste để cài môi trường `requirements.txt`, tự nhận diện ngôn ngữ mới, cào dữ liệu, review phần mới, kiểm tra chuẩn và gộp báo cáo cho Dev — **không cần sửa code**).

## Điểm bắt đầu nhanh cho Dev (Xem lỗi cần fix)

Mở thư mục **[`audit-reports/agy_20261229_152226/all-bugs/`](./audit-reports/agy_20261229_152226/all-bugs/README.md)** — chứa toàn bộ **6 file JSON** đã được làm sạch và khử trùng lặp (**5.874 đầu mục lỗi**):

- `hardcoded_js_issues.json` — `480` chuỗi tiếng Việt hardcode trong JS chunks
- `i18n_issues.json` — `161` lỗi từ điển i18n (7 nhóm)
- `functional_issues.json` — `226` lỗi trên 9 trang chức năng
- `articles_hard_check.json` — `202` bài viết có lỗi cứng (`1` redirect, `72` chưa dịch, `78` sót metadata, `51` sót đoạn)
- `articles_semantic_issues.json` — `2.671` lỗi ngữ nghĩa nội dung chính trên `546` bài viết
- `recommendation_cards_issues.json` — `2.100` lỗi thẻ đề xuất cuối trang (đã lọc FP + chuẩn hóa text thay thế) + `34` lỗi cấu trúc

## Tài liệu quy trình & hướng dẫn

- **[PLAYBOOK.md](./PLAYBOOK.md)** — Hướng dẫn dựng quy trình từ con số 0 (prompt trinh sát web → cào & lưu trữ data → chạy AGY review → prompt phản biện chéo → đóng gói `all-bugs/`).
- **[docs/how_to_review_from_scratch.xlsx](./docs/how_to_review_from_scratch.xlsx)** — Checklist Excel từng bước dựng & audit từ con số 0 (`Quy_Trinh_From_Scratch`, `Rule_Loc_False_Positive`).
- **[docs/how_to_review_incremental.xlsx](./docs/how_to_review_incremental.xlsx)** — Checklist Excel khi có thêm bài viết mới, thêm ngôn ngữ mới, hoặc kiểm chứng sau fix.
- **[scripts/README.md](./scripts/README.md)** — Hướng dẫn chi tiết cách chạy từng script trong `scripts/crawl/` và `scripts/agy/`.

## Cấu trúc thư mục

- `data/i18n/` — 8 file JSON từ điển i18n (`723` keys/ngôn ngữ).
- `data/functional/by-slug/` — 9 trang chức năng chính trên cả 8 ngôn ngữ.
- `data/articles/by-slug/` — `668` bài viết (`/van-hoa/*` và `/ke-chuyen/bai-viet/*`) trên cả 8 ngôn ngữ.
- `data/pages/<locale>/` — Toàn bộ `677` routes × `8` locales = `5.416` file HTML gốc.
- `data/chunks/` — `30` file JS chunks tĩnh từ `/_next/static/chunks/`.
- `data/routes.json`, `data/download_manifest.json`, `data/hardcoded/` — Danh sách routes, manifest HTTP và chuỗi JS hardcode.
- `audit-reports/agy_20261229_152226/` — Báo cáo kiểm thử đợt 1 (8 ngôn ngữ, 677 routes) và thư mục `all-bugs/`.
- `audit-reports/agy_20261230_222000/` — Báo cáo kiểm thử bổ sung (8 ngôn ngữ mới + 59 bài mới) để review/validate độc lập trước khi gộp.
- `audit-reports/all-bugs/` — Thư mục tổng hợp sau khi gộp tất cả các đợt bằng `scripts/agy/merge_all_bugs.py`.
- `scripts/` — Bộ script cào dữ liệu (`scripts/crawl/`) và hậu xử lý AGY Audit (`scripts/agy/`). Xem hướng dẫn chạy lại toàn bộ quy trình tại **[`scripts/README.md`](./scripts/README.md)**.
