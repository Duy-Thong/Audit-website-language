# Hướng dẫn Sử dụng Bộ Script Audit Ngôn ngữ (`scripts/`)

Thư mục này chứa toàn bộ các script Python phục vụ việc trinh sát, thu thập dữ liệu, bóc tách nội dung và kiểm thử ngôn ngữ tự động cho `https://v3-deepculture.vercel.app/` (không cần thao tác trình duyệt).

> **Yêu cầu môi trường**: Python 3.10+ (chỉ dùng thư viện chuẩn và `urllib3` cho tải song song tốc độ cao). Chạy tất cả lệnh từ thư mục gốc của repo.

---

## Thứ tự chạy toàn bộ Pipeline

```bash
python3 scripts/extract_i18n.py
python3 scripts/discover_and_chunks.py
python3 scripts/download_all_pages.py
python3 scripts/scan_js_chunks.py
python3 scripts/extract_articles.py
python3 scripts/audit_languages.py
```

---

## Chi tiết từng Script

| # | Script | Mục đích | Đầu vào | Đầu ra |
|---|---|---|---|---|
| 1 | `extract_i18n.py` | Fetch HTML của 8 locale (`/vi`, `/en`, `/ja`, `/ko`, `/zh`, `/fr`, `/de`, `/es`), parse luồng RSC `self.__next_f.push(...)` truyền vào `LanguageProvider` để tách bộ từ điển `messages` JSON. | `https://v3-deepculture.vercel.app/<locale>` | `data/i18n/<locale>.json` (8 files, `723` keys/file) |
| 2 | `discover_and_chunks.py` | Đọc `sitemap.xml`, crawl các liên kết nội bộ từ các trang chức năng chính, tổng hợp danh sách toàn bộ route duy nhất và tải các file JS chunks tĩnh (`/_next/static/chunks/*.js`). | `sitemap.xml` + HTML các trang chức năng | `data/routes.json`, `data/chunks/*.js` |
| 3 | `download_all_pages.py` | Tải toàn bộ `675` routes × `8` locales = `5.400` trang HTML bằng `urllib3` connection pooling (hỗ trợ resume nếu file đã tồn tại). | `data/routes.json` | `data/pages/<locale>/**/*.html`, `data/download_manifest.json` |
| 4 | `scan_js_chunks.py` | Quét toàn bộ JS chunks để tìm các chuỗi tiếng Việt bị **hardcode** trực tiếp trong code frontend mà không đi qua `messages` JSON. | `data/chunks/*.js`, `data/i18n/vi.json` | `data/hardcoded_js_strings.json` |
| 5 | `extract_articles.py` | Bóc tách nội dung sạch (`url`, `title`, `description`, `h1`, `headings`, `blocks`) từ thẻ `<main>` của toàn bộ `666` bài viết **và `9` trang chức năng chính** trên cả 8 ngôn ngữ. | `data/pages/<locale>/...`, `data/routes.json` | `data/articles/by-locale/*.json`, `data/articles/by-slug/*.json` (666), `data/functional/by-slug/*.json` (9) |
| 6 | `audit_languages.py` | Đối chiếu từ điển i18n (`vi` vs `<locale>`), kiểm tra metadata (`<html lang>`, `<title>`, `<meta description>`), phát hiện text tiếng Việt bị sót trên cả trang chức năng lẫn `/van-hoa/*`, và xuất báo cáo Markdown chi tiết kèm URL thực tế. | `data/i18n/*.json`, `data/pages/`, `data/routes.json`, `data/hardcoded_js_strings.json`, `data/download_manifest.json` | `reports/summary.md` và 8 file `reports/<locale>.md` |
| 7 | `colab_llm_audit_articles.py` | Chạy trên Google Colab (GPU) kết hợp Ollama Local LLM để audit sâu **toàn website** (`--scope all`: 7 nhóm UI `i18n` + 9 trang chức năng + 666 bài viết), tự chọn model theo VRAM (`qwen2.5:32b`/`14b`/`7b`), **tự động commit & push thẳng lên GitHub** vào subfolder theo thời gian chạy. | `data/i18n/`, `data/functional/by-slug/`, `data/articles/by-slug/` (sparse-checkout) | `audit-reports/ollama_YYYYMMDD_HHMMSS/` (`INDEX.md`, `i18n/`, `functional/`, `articles/`) |
| 8 | `colab_llm_audit_articles_gemini.py` | Chạy trên Google Colab (CPU thường) dùng Gemini API (`gemini-3.5-flash-lite` → auto fallback `gemini-3.1-flash-lite`) để audit sâu **toàn website** (`--scope all`: 7 nhóm UI `i18n` + 9 trang chức năng + 666 bài viết), gom 7 ngôn ngữ/request, **tự động commit & push thẳng lên GitHub**. | `data/i18n/`, `data/functional/by-slug/`, `data/articles/by-slug/` (sparse-checkout) | `audit-reports/gemini_YYYYMMDD_HHMMSS/` (`INDEX.md`, `i18n/`, `functional/`, `articles/`) |
| 9 | `colab_audit_gemini.ipynb` | **Notebook Colab 1-click (Form UI)** cho bản Gemini API — chọn `SCOPE = all` (hoặc từng phần), điền token, bấm **Run all**, không cần gõ lệnh. | Tự tải `colab_llm_audit_articles_gemini.py` từ GitHub | `audit-reports/gemini_YYYYMMDD_HHMMSS/` trên GitHub |
| 10 | `colab_audit_ollama.ipynb` | **Notebook Colab 1-click (Form UI)** cho bản Ollama GPU — chọn `SCOPE` & `MODEL`, bấm **Run all**, không cần gõ lệnh. | Tự tải `colab_llm_audit_articles.py` từ GitHub | `audit-reports/ollama_YYYYMMDD_HHMMSS/` trên GitHub |

---

## Chạy Audit sâu trên Google Colab (1-Click, không cần gõ lệnh, không dùng Drive)

Mở trực tiếp notebook trên Colab bằng nút bên dưới, điền token vào Form (hoặc lưu trong **Colab Secrets**) rồi bấm **Runtime → Run all** (`Ctrl + F9`):

- **Bản Gemini API (CPU thường, khuyên dùng):**
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Duy-Thong/Audit-website-language/blob/main/scripts/colab_audit_gemini.ipynb)
- **Bản Ollama Local LLM (GPU T4 / L4 / A100):**
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Duy-Thong/Audit-website-language/blob/main/scripts/colab_audit_ollama.ipynb)

Kết quả tự động commit & push lên GitHub vào thư mục riêng `audit-reports/` với **subfolder theo thời gian chạy (giờ VN UTC+7)**:
- Gemini: `audit-reports/gemini_YYYYMMDD_HHMMSS/`
- Ollama: `audit-reports/ollama_YYYYMMDD_HHMMSS/`

Nếu bị tạm dừng giữa chừng (hết quota / ngắt Colab), chỉ cần đổi `MODE` trên Form sang `resume_latest` rồi bấm **Run all** để chạy tiếp vào đúng subfolder gần nhất.

