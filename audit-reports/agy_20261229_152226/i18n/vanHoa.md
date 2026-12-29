# Báo cáo Audit UI i18n — Nhóm `vanHoa`

- **Route / Nguồn:** `data/i18n/{vi,en,ja,ko,zh,fr,de,es}.json` → nhóm `vanHoa` (`162` UI keys)
- **Người đánh giá:** AGY (Giai đoạn 1 — i18n)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | Mức độ cao nhất | Tổng lỗi | CRITICAL | HIGH | MEDIUM | LOW |
|---|---|---:|---:|---:|---:|---:|
| `en` (English) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | 🔵 LOW | 2 | 0 | 0 | 0 | 2 |
| `ko` (Korean (한국어)) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | 🟢 OK | 0 | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | 🟡 MEDIUM | 1 | 0 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | 🟡 MEDIUM | 1 | 0 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | 🟡 MEDIUM | 1 | 0 | 0 | 1 | 0 |

## Chi tiết lỗi cần rà soát

| Locale | Mức độ | Key i18n | Vị trí / Route | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `vanHoa.detail.introPlaceHeading` | Trang chi tiết `/van-hoa/<slug>` | {name} | Über {name} | `inconsistent_ui` | Thiếu đồng nhất UI: VI/EN/JA/KO/ZH chỉ hiển thị {name}, riêng DE thêm 'Über'. **→ Gợi ý:** {name} |
| `es` | 🟡 MEDIUM | `vanHoa.detail.introPlaceHeading` | Trang chi tiết `/van-hoa/<slug>` | {name} | Acerca de {name} | `inconsistent_ui` | Thiếu đồng nhất UI: VI/EN/JA/KO/ZH chỉ hiển thị {name}, riêng ES thêm 'Acerca de'. **→ Gợi ý:** {name} |
| `fr` | 🟡 MEDIUM | `vanHoa.detail.introPlaceHeading` | Trang chi tiết `/van-hoa/<slug>` | {name} | À propos de {name} | `inconsistent_ui` | Thiếu đồng nhất UI: VI/EN/JA/KO/ZH chỉ hiển thị {name}, riêng FR thêm 'À propos de'. **→ Gợi ý:** {name} |
| `ja` | 🔵 LOW | `vanHoa.explorer.collapseFiltersAria` | Trang `/van-hoa` (thanh bộ lọc) | Thu gọn bộ lọc | フィルターを閉じる | `unnatural_phrasing` | Dùng '閉じる' (đóng) thay vì '折りたたむ' (thu gọn). **→ Gợi ý:** フィルターを折りたたむ |
| `ja` | 🔵 LOW | `vanHoa.explorer.expandFiltersAria` | Trang `/van-hoa` (thanh bộ lọc) | Mở rộng bộ lọc chủ đề và địa phương | フィルターを開く | `unnatural_phrasing` | Aria-label hơi ngắn, thiếu ý 'chủ đề và địa phương'. **→ Gợi ý:** トピックと地域のフィルターを展開 |
