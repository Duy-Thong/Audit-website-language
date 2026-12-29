# Báo cáo Audit Giao diện UI (i18n): `vanHoa`

- **Nhóm key**: `vanHoa` (`162` keys)
- **Route áp dụng**: `/van-hoa`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 13:23:06 +07
- **Tổng số lỗi phát hiện**: `11`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa` | `data/i18n/en.json` | 🔴 CRITICAL | 1 | 0 | 0 | 1 | **2** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa` | `data/i18n/ja.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa` | `data/i18n/ko.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa` | `data/i18n/zh.json` | 🔵 LOW | 0 | 0 | 0 | 1 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa` | `data/i18n/fr.json` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa` | `data/i18n/de.json` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa` | `data/i18n/es.json` | 🟠 HIGH | 0 | 1 | 0 | 1 | **2** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa` | `vanHoa.seo.countPrefixWithTotal` | Khám phá {count} địa điểm | Explore {count} places of | 🔴 CRITICAL | `truncated_or_broken` | Thừa từ 'of' ở cuối gây cụm từ bị cụt nghĩa. **→ Gợi ý:** Explore {count} places |
| **DE** | `/de/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | Über {name} | 🟠 HIGH | `mistranslated` | Bản gốc chỉ là tên địa điểm, bản dịch thêm chữ Über gây sai lệch mục đích hiển thị tiêu đề. **→ Gợi ý:** {name} |
| **ES** | `/es/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | Acerca de {name} | 🟠 HIGH | `mistranslated` | Bản gốc chỉ là tên biến {name}, thêm chữ Acerca de làm sai cấu trúc UI heading. **→ Gợi ý:** {name} |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | À propos de {name} | 🟠 HIGH | `mistranslated` | Bản gốc chỉ là tên địa điểm, bản dịch thêm cụm từ dẫn gây lệch cấu trúc UI tiêu đề. **→ Gợi ý:** {name} |
| **DE** | `/de/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không tự nhiên trong giao diện tiếng Đức. **→ Gợi ý:** Podcast |
| **EN** | `/en/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết và không tự nhiên trong giao diện tiếng Anh. **→ Gợi ý:** Podcast |
| **ES** | `/es/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không tự nhiên trong giao diện tiếng Tây Ban Nha. **→ Gợi ý:** Podcast |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không tự nhiên trong giao diện tiếng Pháp. **→ Gợi ý:** Podcast |
| **JA** | `/ja/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không tự nhiên cho tab tiếng Nhật. **→ Gợi ý:** ポッドキャスト |
| **KO** | `/ko/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không phù hợp trong giao diện tiếng Hàn. **→ Gợi ý:** 팟캐스트 |
| **ZH** | `/zh/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🔵 LOW | `unnatural_phrasing` | Thêm hậu tố (VI) không phù hợp trong giao diện tiếng Trung. **→ Gợi ý:** 播客 |
