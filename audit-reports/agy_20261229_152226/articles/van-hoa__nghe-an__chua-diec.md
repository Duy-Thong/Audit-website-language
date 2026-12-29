# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/nghe-an/chua-diec`

- **Route:** `/van-hoa/nghe-an/chua-diec`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/nghe-an/chua-diec
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__nghe-an__chua-diec.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/nghe-an/chua-diec | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/nghe-an/chua-diec | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/nghe-an/chua-diec | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/nghe-an/chua-diec | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/nghe-an/chua-diec | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/nghe-an/chua-diec | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/nghe-an/chua-diec | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[8]` | cổng Tam quan và hai tấm bia đá | das Tam-quan-Tor und zwei Steinsteine | `mistranslation` | Lỗi từ vựng/đánh máy: 'hai tấm bia đá' bị dịch thành 'zwei Steinsteine' (hai cục đá-đá) thay vì 'zwei Steinstelen'. | das Tam-quan-Tor und zwei Steinstelen |
| `ja` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Bảo tàng Nghệ An, Đền Hồng Sơn, Chùa Cần Linh | Nghệ An博物館, Hồng Sơn祠, Cần Linh寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Nhật/Hán ở mục địa điểm gần đây. | ゲアン博物館, ホンソン祠, カンリン寺 |
| `ko` | 🟡 MEDIUM | `blocks[7]` | bản gốc Văn Chiêu hồn của Đại thi hào Nguyễn Du | 대시인 응우옌 주의 반혼문 원본 | `mistranslation` | Dịch sai tên tác phẩm 'Văn Chiêu hồn' (招魂文) thành '반혼문' (Văn phản hồn / ghép sai từ). | 대시인 응우옌 주의 초혼문(Văn Chiêu hồn) 원본 |
| `ko` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Bảo tàng Nghệ An, Đền Hồng Sơn, Chùa Cần Linh | Nghệ An 박물관, Hồng Sơn 사당, Cần Linh 사찰 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hangul ở mục địa điểm gần đây. | 응에안 박물관, 홍선 사당, 껀린 사원 |
| `zh` | 🟡 MEDIUM | `headings[8..10], blocks[18..20]` | Bảo tàng Nghệ An, Đền Hồng Sơn, Chùa Cần Linh | Nghệ An博物馆, Hồng Sơn庙, Cần Linh寺 | `mixed_script` | Trộn chữ Latin có dấu tiếng Việt với chữ Hán ở mục địa điểm gần đây. | 乂安博物馆, 鸿山庙, 芹灵寺 |
