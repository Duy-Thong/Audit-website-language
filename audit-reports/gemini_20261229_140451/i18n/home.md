# Báo cáo Audit Giao diện UI (i18n): `home`

- **Nhóm key**: `home` (`75` keys)
- **Route áp dụng**: `/`
- **Nguồn dữ liệu**: `data/i18n/<locale>.json`
- **Model kiểm tra**: `gemini-3.1-flash-lite`
- **Thời gian kiểm tra**: 2026-12-29 14:06:55 +07
- **Tổng số lỗi phát hiện**: `12`

## 1. Tổng quan theo ngôn ngữ

| Ngôn ngữ | Route áp dụng | File i18n | Trạng thái | CRITICAL | HIGH | MEDIUM | LOW | Tổng lỗi |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **EN** (English) | `/en` | `data/i18n/en.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **JA** (Japanese (日本語)) | `/ja` | `data/i18n/ja.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **KO** (Korean (한국어)) | `/ko` | `data/i18n/ko.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **ZH** (Chinese Simplified (中文)) | `/zh` | `data/i18n/zh.json` | 🟢 OK | 0 | 0 | 0 | 0 | **0** |
| **FR** (French (Français)) | `/fr` | `data/i18n/fr.json` | 🟠 HIGH | 0 | 4 | 0 | 0 | **4** |
| **DE** (German (Deutsch)) | `/de` | `data/i18n/de.json` | 🟠 HIGH | 0 | 4 | 0 | 0 | **4** |
| **ES** (Spanish (Español)) | `/es` | `data/i18n/es.json` | 🟠 HIGH | 0 | 4 | 0 | 0 | **4** |

## 2. Bảng chi tiết lỗi dịch UI cần sửa

| Ngôn ngữ | Route áp dụng | Key i18n | Tiếng Việt (Gốc) | Bản dịch hiện tại | Mức độ sai | Loại lỗi | Lý do & Đề xuất sửa |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **DE** | `/de` | `home.timeline.afterLabel` | Ảnh nay | Nach der Restaurierung | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Ảnh nay' là ảnh hiện tại, không nhất thiết là 'sau khi phục chế'. **→ Gợi ý:** Aktuelles Foto |
| **DE** | `/de` | `home.timeline.beforeLabel` | Ảnh xưa | Vor der Restaurierung | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Ảnh xưa' là ảnh cũ, không nhất thiết là 'trước khi phục chế'. **→ Gợi ý:** Historisches Foto |
| **DE** | `/de` | `home.timeline.switchToVideoAria` | Xem video chuyển cảnh xưa - nay của {name} | Restaurierungsvideo von {name} ansehen | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Chuyển cảnh xưa - nay' không phải là 'phục chế'. **→ Gợi ý:** Video zum zeitlichen Verlauf von {name} ansehen |
| **DE** | `/de` | `home.timeline.videoAria` | Video dòng chảy thời gian {name} | Restaurierungsvideo zu {name} | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Dòng chảy thời gian' không phải là 'phục chế'. **→ Gợi ý:** Video zum zeitlichen Verlauf von {name} |
| **ES** | `/es` | `home.timeline.afterLabel` | Ảnh nay | Después de la restauración | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Ảnh nay' là ảnh hiện tại, không nhất thiết là 'sau khi phục chế'. **→ Gợi ý:** Foto actual |
| **ES** | `/es` | `home.timeline.beforeLabel` | Ảnh xưa | Antes de la restauración | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Ảnh xưa' là ảnh cũ, không nhất thiết là 'trước khi phục chế'. **→ Gợi ý:** Foto antigua |
| **ES** | `/es` | `home.timeline.switchToVideoAria` | Xem video chuyển cảnh xưa - nay của {name} | Ver video de restauración de {name} | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Chuyển cảnh xưa - nay' không phải là 'phục chế'. **→ Gợi ý:** Ver video de la evolución temporal de {name} |
| **ES** | `/es` | `home.timeline.videoAria` | Video dòng chảy thời gian {name} | Video de restauración de {name} | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Dòng chảy thời gian' không phải là 'phục chế'. **→ Gợi ý:** Video de la evolución temporal de {name} |
| **FR** | `/fr` | `home.timeline.afterLabel` | Ảnh nay | Après restauration | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Ảnh nay' là ảnh hiện tại, không nhất thiết là 'sau khi phục chế'. **→ Gợi ý:** Photo actuelle |
| **FR** | `/fr` | `home.timeline.beforeLabel` | Ảnh xưa | Avant restauration | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Ảnh xưa' là ảnh cũ/lịch sử, không nhất thiết là 'trước khi phục chế'. **→ Gợi ý:** Photo ancienne |
| **FR** | `/fr` | `home.timeline.switchToVideoAria` | Xem video chuyển cảnh xưa - nay của {name} | Regarder la vidéo de restauration de {name} | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Chuyển cảnh xưa - nay' không phải là 'phục chế'. **→ Gợi ý:** Regarder la vidéo de l'évolution temporelle de {name} |
| **FR** | `/fr` | `home.timeline.videoAria` | Video dòng chảy thời gian {name} | Vidéo de restauration de {name} | 🟠 HIGH | `mistranslated` | Dịch sai nghĩa. 'Dòng chảy thời gian' không phải là 'phục chế'. **→ Gợi ý:** Vidéo de l'évolution temporelle de {name} |
