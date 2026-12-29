# Báo cáo Audit Giao diện UI (i18n): `vanHoa`

- **Nhóm key**: `vanHoa` (`162` keys)
- **Route áp dụng**: `/van-hoa`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.5-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 14:00:13 +07
- **Tổng số lỗi phát hiện**: `10`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa` | `data/i18n/en.json` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa` | `data/i18n/ja.json` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **KO** (Korean (한국어)) | `/ko/van-hoa` | `data/i18n/ko.json` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa` | `data/i18n/zh.json` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa` | `data/i18n/fr.json` | 🟠 HIGH | 0 | 1 | 1 | 0 | **2** |
| **DE** (German (Deutsch)) | `/de/van-hoa` | `data/i18n/de.json` | 🟠 HIGH | 0 | 1 | 1 | 0 | **2** |
| **ES** (Spanish (Español)) | `/es/van-hoa` | `data/i18n/es.json` | 🟠 HIGH | 0 | 1 | 1 | 0 | **2** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | Über {name} | 🟠 HIGH | `mistranslated` | Bản gốc chỉ là biến tên địa điểm nhưng bản dịch tiếng Đức thêm chữ 'Über'. **→ Gợi ý:** {name} |
| **ES** | `/es/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | Acerca de {name} | 🟠 HIGH | `mistranslated` | Bản gốc chỉ là biến tên địa điểm nhưng bản dịch tiếng Tây Ban Nha thêm 'Acerca de'. **→ Gợi ý:** {name} |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | À propos de {name} | 🟠 HIGH | `mistranslated` | Bản gốc chỉ là biến tên địa điểm nhưng bản dịch tiếng Pháp thêm chữ 'À propos de'. **→ Gợi ý:** {name} |
| **DE** | `/de/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Đức **→ Gợi ý:** Podcast |
| **EN** | `/en/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Anh **→ Gợi ý:** Podcast |
| **ES** | `/es/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Tây Ban Nha **→ Gợi ý:** Podcast |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Pháp **→ Gợi ý:** Podcast |
| **JA** | `/ja/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Nhật **→ Gợi ý:** ポッドキャスト |
| **KO** | `/ko/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Hàn **→ Gợi ý:** 팟캐스트 |
| **ZH** | `/zh/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Thêm hậu tố (VI) không cần thiết cho giao diện tiếng Trung **→ Gợi ý:** 播客 |
