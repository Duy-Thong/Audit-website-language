# Báo cáo Audit Giao diện UI (i18n): `vanHoa`

- **Nhóm key**: `vanHoa` (`162` keys)
- **Route áp dụng**: `/van-hoa`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 14:34:56 +07
- **Tổng số lỗi phát hiện**: `16`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en/van-hoa` | `data/i18n/en.json` | 🔴 CRITICAL | 1 | 0 | 1 | 0 | **2** |
| **JA** (Japanese (日本語)) | `/ja/van-hoa` | `data/i18n/ja.json` | 🟡 MEDIUM | 0 | 0 | 2 | 1 | **3** |
| **KO** (Korean (한국어)) | `/ko/van-hoa` | `data/i18n/ko.json` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **ZH** (Chinese Simplified (中文)) | `/zh/van-hoa` | `data/i18n/zh.json` | 🟡 MEDIUM | 0 | 0 | 1 | 0 | **1** |
| **FR** (French (Français)) | `/fr/van-hoa` | `data/i18n/fr.json` | 🟡 MEDIUM | 0 | 0 | 2 | 1 | **3** |
| **DE** (German (Deutsch)) | `/de/van-hoa` | `data/i18n/de.json` | 🟡 MEDIUM | 0 | 0 | 2 | 1 | **3** |
| **ES** (Spanish (Español)) | `/es/van-hoa` | `data/i18n/es.json` | 🟡 MEDIUM | 0 | 0 | 2 | 1 | **3** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **EN** | `/en/van-hoa` | `vanHoa.seo.countPrefixWithTotal` | Khám phá {count} địa điểm | Explore {count} places of | 🔴 CRITICAL | `truncated_or_broken` | Câu bị cụt, thiếu danh từ chính sau 'of' làm mất nghĩa hoàn chỉnh của câu. **→ Gợi ý:** Explore {count} places |
| **DE** | `/de/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | Über {name} | 🟡 MEDIUM | `unnatural_phrasing` | Bản gốc chỉ hiển thị tên, việc thêm 'Über' làm thay đổi cấu trúc UI dự kiến. **→ Gợi ý:** {name} |
| **DE** | `/de/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** Podcast |
| **EN** | `/en/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** Podcast |
| **ES** | `/es/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | Acerca de {name} | 🟡 MEDIUM | `unnatural_phrasing` | Bản gốc chỉ hiển thị tên, việc thêm 'Acerca de' làm thay đổi cấu trúc UI dự kiến. **→ Gợi ý:** {name} |
| **ES** | `/es/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** Podcast |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.introPlaceHeading` | {name} | À propos de {name} | 🟡 MEDIUM | `unnatural_phrasing` | Bản gốc chỉ hiển thị tên, việc thêm 'À propos de' làm thay đổi cấu trúc UI dự kiến. **→ Gợi ý:** {name} |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** Podcast |
| **JA** | `/ja/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** ポッドキャスト |
| **JA** | `/ja/van-hoa` | `vanHoa.explorer.expandFiltersAria` | Mở rộng bộ lọc chủ đề và địa phương | フィルターを開く | 🟡 MEDIUM | `unnatural_phrasing` | Bản dịch quá ngắn, thiếu thông tin về 'chủ đề' và 'địa phương' so với bản gốc. **→ Gợi ý:** トピックと地域のフィルターを展開 |
| **KO** | `/ko/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** 팟캐스트 |
| **ZH** | `/zh/van-hoa` | `vanHoa.detail.tabs.podcast` | Podcast | Podcast (VI) | 🟡 MEDIUM | `unnatural_phrasing` | Việc thêm (VI) vào tên tab không cần thiết và gây mất thẩm mỹ giao diện. **→ Gợi ý:** 播客 |
| **DE** | `/de/van-hoa` | `vanHoa.detail.media.zoomResetLabel` | 100% | 100 % | 🔵 LOW | `unnatural_phrasing` | Theo quy tắc viết tiếng Đức, cần có khoảng trắng giữa con số và ký hiệu phần trăm. **→ Gợi ý:** 100 % |
| **ES** | `/es/van-hoa` | `vanHoa.detail.media.zoomResetLabel` | 100% | 100 % | 🔵 LOW | `unnatural_phrasing` | Theo quy chuẩn RAE, cần có khoảng trắng giữa con số và ký hiệu phần trăm trong tiếng Tây Ban Nha. **→ Gợi ý:** 100 % |
| **FR** | `/fr/van-hoa` | `vanHoa.detail.media.zoomResetLabel` | 100% | 100 % | 🔵 LOW | `unnatural_phrasing` | Trong tiếng Pháp, quy tắc trình bày số liệu yêu cầu khoảng trắng không ngắt (non-breaking space) trước ký hiệu phần trăm. **→ Gợi ý:** 100 % |
| **JA** | `/ja/van-hoa` | `vanHoa.explorer.collapseFiltersAria` | Thu gọn bộ lọc | フィルターを閉じる | 🔵 LOW | `unnatural_phrasing` | Dùng '閉じる' (đóng) thay vì '折りたたむ' (thu gọn) không nhất quán với thuật ngữ UI chuyên nghiệp. **→ Gợi ý:** フィルターを折りたたむ |
