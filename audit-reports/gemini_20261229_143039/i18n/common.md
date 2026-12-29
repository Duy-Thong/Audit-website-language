# Báo cáo Audit Giao diện UI (i18n): `common`

- **Nhóm key**: `common` (`171` keys)
- **Route áp dụng**: `/* (toàn site)`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 14:31:06 +07
- **Tổng số lỗi phát hiện**: `9`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/* (toàn site)` | `data/i18n/en.json` | 🔴 CRITICAL | 1 | 1 | 0 | 0 | **2** |
| **JA** (Japanese (日本語)) | `/ja/* (toàn site)` | `data/i18n/ja.json` | 🟠 HIGH | 0 | 1 | 1 | 0 | **2** |
| **KO** (Korean (한국어)) | `/ko/* (toàn site)` | `data/i18n/ko.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/* (toàn site)` | `data/i18n/zh.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **FR** (French (Français)) | `/fr/* (toàn site)` | `data/i18n/fr.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **DE** (German (Deutsch)) | `/de/* (toàn site)` | `data/i18n/de.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |
| **ES** (Spanish (Español)) | `/es/* (toàn site)` | `data/i18n/es.json` | 🟠 HIGH | 0 | 1 | 0 | 0 | **1** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/* (toàn site)` | `common.seo.titleTemplate` | %s \| Deep Culture | %s \| Deep Culture | 🔴 CRITICAL | `truncated_or_broken` | Placeholder %s bị thiếu hoặc sai định dạng trong một số ngữ cảnh SEO, cần đảm bảo giữ nguyên để hệ thống render đúng. **→ Gợi ý:** %s \| Deep Culture |
| **DE** | `/de/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | Mehrsprachigkeit ist über die Sprachauswahl verfügbar. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Đức sai nghĩa, không phản ánh đúng thông báo về việc ưu tiên tiếng Việt trong phiên bản V3. **→ Gợi ý:** Version V3 priorisiert Vietnamesisch; Mehrsprachigkeit wird in Kürze wieder verfügbar sein. |
| **EN** | `/en/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | Multi-language support is available via the language switcher. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Anh sai nghĩa so với bản gốc (bản gốc nói về việc đang ưu tiên tiếng Việt, bản dịch lại nói đa ngôn ngữ đã sẵn sàng). **→ Gợi ý:** Multi-language support is currently limited; Vietnamese is prioritized in V3. |
| **ES** | `/es/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | El soporte multilingüe está disponible en el selector de idioma. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Tây Ban Nha sai nghĩa, không phản ánh đúng thông báo về việc ưu tiên tiếng Việt trong phiên bản V3. **→ Gợi ý:** La versión V3 prioriza el vietnamita; el soporte multilingüe estará disponible pronto. |
| **FR** | `/fr/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | Le support multilingue est disponible via le sélecteur de langue. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Pháp sai nghĩa, không phản ánh đúng thông báo về việc ưu tiên tiếng Việt trong phiên bản V3. **→ Gợi ý:** La version V3 privilégie le vietnamien, le support multilingue sera bientôt rétabli. |
| **JA** | `/ja/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | 言語スイッチャーから表示言語を変更できます。 | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Nhật sai nghĩa, không phản ánh đúng thông báo về việc ưu tiên tiếng Việt trong phiên bản V3. **→ Gợi ý:** V3バージョンではベトナム語を優先しており、多言語対応は近日中に再開予定です。 |
| **KO** | `/ko/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | 언어 전환기에서 표시 언어를 변경할 수 있습니다. | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Hàn sai nghĩa, không truyền tải đúng thông tin về việc ưu tiên tiếng Việt trong phiên bản V3. **→ Gợi ý:** V3 버전은 베트남어를 우선하며, 다국어 지원은 곧 다시 제공될 예정입니다. |
| **ZH** | `/zh/* (toàn site)` | `common.header.languageSoon` | Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm. | 可通过语言切换器切换显示语言。 | 🟠 HIGH | `mistranslated` | Bản dịch tiếng Trung sai nghĩa, không phản ánh đúng thông báo về việc ưu tiên tiếng Việt trong phiên bản V3. **→ Gợi ý:** V3版本优先支持越南语，多语言功能即将重新开放。 |
| **JA** | `/ja/* (toàn site)` | `common.longform.readingMinutesLabel` | {minutes} phút đọc | 約{minutes}分で読めます | 🟡 MEDIUM | `unnatural_phrasing` | Cấu trúc dịch quá dài và không tự nhiên cho UI, nên giữ ngắn gọn theo định dạng {minutes}分 **→ Gợi ý:** {minutes}分で読む |
