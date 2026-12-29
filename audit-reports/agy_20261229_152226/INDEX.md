# Báo cáo Audit AGY — Đợt `agy_20261229_152226` (Giai đoạn 1: i18n)

- **Thời gian tạo:** 2026-12-29 15:22:26 (UTC+7)
- **Phạm vi:** Giai đoạn 1 — 7 nhóm `i18n` (`723` UI keys × `7` ngôn ngữ)

| Nhóm i18n | Số keys | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW | Chi tiết |
|---|---:|---:|---:|---:|---:|---:|---|
| `common` | 171 | 16 | 0 | 9 | 7 | 0 | [i18n/common.md](i18n/common.md) |
| `home` | 75 | 21 | 0 | 21 | 0 | 0 | [i18n/home.md](i18n/home.md) |
| `vanHoa` | 162 | 5 | 0 | 0 | 3 | 2 | [i18n/vanHoa.md](i18n/vanHoa.md) |
| `restore` | 159 | 116 | 0 | 113 | 3 | 0 | [i18n/restore.md](i18n/restore.md) |
| `keChuyen` | 44 | 0 | 0 | 0 | 0 | 0 | [i18n/keChuyen.md](i18n/keChuyen.md) |
| `chatbot` | 94 | 3 | 0 | 3 | 0 | 0 | [i18n/chatbot.md](i18n/chatbot.md) |
| `heritage` | 18 | 0 | 0 | 0 | 0 | 0 | [i18n/heritage.md](i18n/heritage.md) |
| **Tổng cộng** | **723** | **161** | **0** | **146** | **13** | **2** | |

### Phát hiện chính ở Giai đoạn 1 (`i18n`)
1. **Lỗi hệ thống ở `fr`, `de`, `es` (nhóm `restore`, `home`, `common`, `chatbot`):** Các bản dịch tiếng Pháp, Đức, Tây Ban Nha vẫn giữ thuật ngữ cũ (*Restauration / Restaurierung / Restauración* — "phục chế bằng AI") trong khi bản gốc tiếng Việt (cùng `en`, `ja`, `ko`, `zh`) đã chuyển sang **"Dòng chảy thời gian / Đối chiếu ảnh xưa - nay"**.
2. **`common.header.languageSoon` lệch nghĩa trên cả 7 ngôn ngữ:** Bản `vi` ghi *"Phiên bản V3 đang ưu tiên tiếng Việt, đa ngôn ngữ sẽ mở lại sớm"*, nhưng cả 7 ngôn ngữ ngoại lại dịch thành *"Đã hỗ trợ đa ngôn ngữ qua bộ chuyển ngôn ngữ"*.
3. **`vanHoa.detail.introPlaceHeading` (`fr`, `de`, `es`) & 2 `aria-label` (`ja`):** Thiếu đồng nhất nhẹ (`À propos de {name}` / `Über {name}` / `Acerca de {name}` so với `{name}` ở 5 ngôn ngữ còn lại).
