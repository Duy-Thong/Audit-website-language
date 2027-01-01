# Deep Culture (`v3-deepculture.vercel.app`) — Multilingual Crawl, Translate & Import

Kho lưu trữ dữ liệu trích xuất và bản dịch sạch cho **16 ngôn ngữ** (`vi` nguồn + 15 ngôn ngữ mục tiêu: `en`, `ja`, `ko`, `zh`, `fr`, `de`, `es`, `it`, `ru`, `th`, `id`, `lo`, `ar`, `cs`, `pl`) của `https://v3-deepculture.vercel.app/`.

## Quy trình làm việc hiện tại (4 bước)

Thay vì bắt lỗi trên bản dịch cũ, hệ thống vận hành theo luồng trực tiếp:

```text
[1] Cào & Extract (`scripts/crawl/` → `data/`)
       │
       ▼
[2] Đóng gói `clean-data/` & chia batch (`build_clean_data.py`)
       │
       ▼
[3] Gemini đọc `locales.vi` dịch thẳng ra `.xlsx` (không đọc bản cũ, không bắt lỗi)
       │
       ▼
[4] Import `.xlsx` vào `clean-data/` & Validate (`import_clean_translations.py`, `validate_clean_data.py`)
```

## Điểm bắt đầu nhanh

- **Người vận hành (Non-Tech — copy-paste prompt):** Xem **[`docs/HUONG_DAN_VAN_HANH_NON_TECH.md`](./docs/HUONG_DAN_VAN_HANH_NON_TECH.md)**.
- **Giao việc dịch cho Gemini (Batch prompt & chuẩn Excel):** Xem **[`scripts/agy/HANDOFF_CLEAN_CHECK.md`](./scripts/agy/HANDOFF_CLEAN_CHECK.md)**.
- **Dựng quy trình từ con số 0 cho website mới:** Xem **[`docs/PLAYBOOK.md`](./docs/PLAYBOOK.md)**.
- **Tài liệu kỹ thuật các script:** Xem **[`scripts/README.md`](./scripts/README.md)**.

## Cấu trúc thư mục

- `clean-data/` — **Dữ liệu sạch sau dịch & import** (đích cuối để nạp lại vào web/CMS):
  - `clean-data/articles/` — `727` bài viết (`/van-hoa/*` và `/ke-chuyen/bai-viet/*`), mỗi file chứa `vi` + 15 ngôn ngữ.
  - `clean-data/functional/` — `9` trang chức năng chính trên cả 16 ngôn ngữ.
  - `clean-data/i18n/` — `16` file JSON từ điển UI.
- `data/` — Dữ liệu thô đã cào từ web (`pages/`, `chunks/`, `routes.json`, `download_manifest.json`, `i18n/`, `functional/by-slug/`, `articles/by-slug/`).
- `scripts/` — Bộ script cào (`scripts/crawl/`), build/import/validate `clean-data/` (`scripts/agy/`), và điều phối (`scripts/run_crawl_and_prepare.py`).
- `temp/` — Lưu các file Excel `.xlsx` kết quả dịch từ Gemini theo từng đợt batch.
- `docs/` — Tài liệu hướng dẫn vận hành (`HUONG_DAN_VAN_HANH_NON_TECH.md`, `PLAYBOOK.md`, `requirements.txt`).
