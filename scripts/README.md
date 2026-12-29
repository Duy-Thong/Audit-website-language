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
| 5 | `extract_articles.py` | Bóc tách nội dung sạch (`url`, `title`, `description`, `h1`, `headings`, `blocks`) từ thẻ `<main>` của toàn bộ `666` bài viết (`/van-hoa/*` và `/ke-chuyen/bai-viet/*`) trên cả 8 ngôn ngữ. | `data/pages/<locale>/...`, `data/routes.json` | `data/articles/by-locale/<locale>.json` (8 files) và `data/articles/by-slug/<slug>.json` (666 files) |
| 6 | `audit_languages.py` | Đối chiếu từ điển i18n (`vi` vs `<locale>`), kiểm tra metadata (`<html lang>`, `<title>`, `<meta description>`), phát hiện text tiếng Việt bị sót trên cả trang chức năng lẫn `/van-hoa/*`, và xuất báo cáo Markdown chi tiết kèm URL thực tế. | `data/i18n/*.json`, `data/pages/`, `data/routes.json`, `data/hardcoded_js_strings.json`, `data/download_manifest.json` | `reports/summary.md` và 8 file `reports/<locale>.md` |
| 7 | `colab_llm_audit_articles.py` | Chạy trên Google Colab (GPU) kết hợp Ollama Local LLM để audit sâu chất lượng bản dịch từng bài viết (`vi` vs 7 ngôn ngữ): tự chọn model theo VRAM (`qwen2.5:32b` / `14b` / `7b`), xử lý lệch số block bằng `segments` có overlap, **tự động commit & push trực tiếp lên Git bằng token** (không cần Drive). | `data/articles/by-slug/*.json` (tự động `git sparse-checkout` từ repo) | `reports/articles_llm/<slug>.md` và `reports/articles_llm/INDEX.md` (push thẳng lên Git) |
| 8 | `colab_llm_audit_articles_gemini.py` | Chạy trên Google Colab (CPU thường) dùng Gemini API (`gemini-3.5-flash-lite` → auto fallback `gemini-3.1-flash-lite`), gom cả 7 ngôn ngữ vào 1 request/bài, giới hạn 12 RPM + backoff, **tự động commit & push trực tiếp lên Git bằng token** (không cần Drive). | `data/articles/by-slug/*.json` (tự động `git sparse-checkout` từ repo) | `reports/articles_gemini/<slug>.md` và `reports/articles_gemini/INDEX.md` (push thẳng lên Git) |

---

## Chạy Audit sâu trên Google Colab & Push thẳng lên Git (không dùng Google Drive)

Cả hai script Colab (`colab_llm_audit_articles.py` và `colab_llm_audit_articles_gemini.py`) đều hỗ trợ token GitLab/GitHub qua `--git-token` hoặc biến môi trường `GIT_TOKEN` / `GITLAB_TOKEN` / `GITHUB_TOKEN`, tự động `git sparse-checkout` cả `data/articles/by-slug` và `reports` (nên chạy lại trên session mới tự động **resume từ Git**), định kỳ commit & push sau mỗi `--push-every` bài và khi dừng/hoàn tất.

### Cách 1: Dùng Gemini API (CPU thường, khuyên dùng) — `colab_llm_audit_articles_gemini.py`

```bash
# 1. Cài thư viện
!pip -q install -U google-genai

# 2. Đặt API key & Git token (khuyên dùng Colab Secrets)
import os
os.environ["GEMINI_API_KEY"] = "YOUR_GEMINI_API_KEY"
os.environ["GIT_TOKEN"] = "YOUR_GITLAB_OR_GITHUB_TOKEN"  # hoặc GITLAB_TOKEN / GITHUB_TOKEN

# 3. Chạy thử 5 bài đầu và push thẳng lên Git
!python3 scripts/colab_llm_audit_articles_gemini.py --limit 5

# 4. Chạy full (tự resume từ Git, tự push mỗi 10 bài; thêm --repo-url nếu dùng GitLab)
!python3 scripts/colab_llm_audit_articles_gemini.py --push-every 10
```

### Cách 2: Dùng Ollama Local LLM (GPU T4 / L4 / A100) — `colab_llm_audit_articles.py`

```bash
# 1. Cài & bật Ollama trong cell Colab
!curl -fsSL https://ollama.com/install.sh | sh
!nohup ollama serve > /tmp/ollama.log 2>&1 &
!sleep 3

# 2. Đặt Git token
import os
os.environ["GIT_TOKEN"] = "YOUR_GITLAB_OR_GITHUB_TOKEN"

# 3. Chạy thử 5 bài đầu (tự chọn qwen2.5:14b trên T4/L4, qwen2.5:32b trên A100)
!python3 scripts/colab_llm_audit_articles.py --limit 5

# 4. Chạy full (tự resume từ Git, tự push mỗi 5 bài)
!python3 scripts/colab_llm_audit_articles.py --push-every 5
```

