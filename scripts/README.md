# Hướng dẫn Sử dụng Bộ Script (`scripts/`)

Thư mục này chứa 2 nhóm công cụ:
1. **Script cào & extract dữ liệu** từ `https://v3-deepculture.vercel.app/` (chạy local/VM, không cần trình duyệt).
2. **Script & Notebook AI Audit trên Google Colab** (audit sâu toàn website bằng Gemini API hoặc Ollama GPU, tự động push báo cáo lên GitHub).

> **Yêu cầu môi trường (nhóm cào & extract)**: Python 3.10+ (chỉ dùng thư viện chuẩn và `urllib3`). Chạy lệnh từ thư mục gốc của repo.

---

## 1. Nhóm Script Cào & Extract dữ liệu

```bash
python3 scripts/extract_i18n.py
python3 scripts/discover_and_chunks.py
python3 scripts/download_all_pages.py
python3 scripts/scan_js_chunks.py
python3 scripts/extract_articles.py
```

| # | Script | Mục đích | Đầu vào | Đầu ra |
|---|---|---|---|---|
| 1 | `extract_i18n.py` | Fetch HTML của 8 locale (`/vi`, `/en`, `/ja`, `/ko`, `/zh`, `/fr`, `/de`, `/es`), parse luồng RSC `self.__next_f.push(...)` truyền vào `LanguageProvider` để tách bộ từ điển UI `messages` JSON. | `https://v3-deepculture.vercel.app/<locale>` | `data/i18n/<locale>.json` (8 files, `723` keys/file) |
| 2 | `discover_and_chunks.py` | Đọc `sitemap.xml`, crawl các liên kết nội bộ từ các trang chức năng chính, tổng hợp danh sách toàn bộ route duy nhất và tải các file JS chunks tĩnh (`/_next/static/chunks/*.js`). | `sitemap.xml` + HTML các trang chức năng | `data/routes.json`, `data/chunks/*.js` |
| 3 | `download_all_pages.py` | Tải toàn bộ `675` routes × `8` locales = `5.400` trang HTML bằng `urllib3` connection pooling (hỗ trợ resume nếu file đã tồn tại). | `data/routes.json` | `data/pages/<locale>/**/*.html`, `data/download_manifest.json` |
| 4 | `scan_js_chunks.py` | Extract các chuỗi tiếng Việt bị **hardcode** trực tiếp trong JS chunks client-side (những chuỗi không đi qua file `messages` i18n và không hiện trong HTML SSR). | `data/chunks/*.js`, `data/i18n/vi.json` | `data/hardcoded_js_strings.json` |
| 5 | `extract_articles.py` | Bóc tách nội dung sạch (`url`, `title`, `description`, `h1`, `headings`, `blocks`) từ thẻ `<main>` của toàn bộ `666` bài viết **và `9` trang chức năng chính** trên cả 8 ngôn ngữ. | `data/pages/<locale>/...`, `data/routes.json` | `data/articles/by-locale/*.json`, `data/articles/by-slug/*.json` (666), `data/functional/by-slug/*.json` (9) |

---

## 2. Nhóm Script & Notebook AI Audit (1-Click Google Colab, không dùng Drive)

Mở trực tiếp notebook trên Colab bằng nút bên dưới, điền token vào Form (hoặc lưu trong **Colab Secrets**) rồi bấm **Runtime → Run all** (`Ctrl + F9`):

- **Bản Gemini API (CPU thường, khuyên dùng):**
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Duy-Thong/Audit-website-language/blob/main/scripts/colab_audit_gemini.ipynb)
- **Bản Ollama Local LLM (GPU T4 / L4 / A100):**
  [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Duy-Thong/Audit-website-language/blob/main/scripts/colab_audit_ollama.ipynb)

| # | File | Mục đích | Đầu vào | Đầu ra (tự push lên GitHub) |
|---|---|---|---|---|
| 6 | `colab_llm_audit_articles_gemini.py` | Audit sâu **toàn website** (`--scope all`: 7 nhóm UI `i18n` + 9 trang chức năng + 666 bài viết) bằng Gemini API (`gemini-3.5-flash-lite` → auto fallback `gemini-3.1-flash-lite`), gom 7 ngôn ngữ/request, giới hạn 12 RPM + backoff. | `data/i18n/`, `data/functional/by-slug/`, `data/articles/by-slug/` | `audit-reports/gemini_YYYYMMDD_HHMMSS/` (`INDEX.md`, `i18n/`, `functional/`, `articles/`) |
| 7 | `colab_llm_audit_articles.py` | Audit sâu **toàn website** bằng Ollama Local LLM trên GPU Colab (`--model auto` chọn `qwen2.5:32b`/`14b`/`7b` theo VRAM). | `data/i18n/`, `data/functional/by-slug/`, `data/articles/by-slug/` | `audit-reports/ollama_YYYYMMDD_HHMMSS/` (`INDEX.md`, `i18n/`, `functional/`, `articles/`) |
| 8 | `colab_audit_gemini.ipynb` | **Notebook Colab 1-click (Form UI)** cho bản Gemini API — chọn `SCOPE = all`, điền token, bấm **Run all**. | Tự tải `colab_llm_audit_articles_gemini.py` | `audit-reports/gemini_YYYYMMDD_HHMMSS/` |
| 9 | `colab_audit_ollama.ipynb` | **Notebook Colab 1-click (Form UI)** cho bản Ollama GPU — chọn `SCOPE` & `MODEL`, bấm **Run all**. | Tự tải `colab_llm_audit_articles.py` | `audit-reports/ollama_YYYYMMDD_HHMMSS/` |

> Nếu bị tạm dừng giữa chừng (hết quota ngày / ngắt Colab), chỉ cần đổi `MODE` trên Form sang `resume_latest` rồi bấm **Run all** để chạy tiếp vào đúng subfolder gần nhất.
