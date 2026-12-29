# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/dong-nai/chua-ong-that-phu-co-mieu`

- **Route:** `/van-hoa/dong-nai/chua-ong-that-phu-co-mieu`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/dong-nai/chua-ong-that-phu-co-mieu
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__dong-nai__chua-ong-that-phu-co-mieu.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟡 MEDIUM | 3 | 0 | 3 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟠 HIGH | 3 | 1 | 2 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/dong-nai/chua-ong-that-phu-co-mieu | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[12]` | trong đó phần tiền sảnh bằng đá xanh Bửu Long là một trong những đặc điểm nổi bật | 其中宝玉（Bửu Long）青石建造的前厅是该建筑的突出特点之一。 | `wrong_name` | Dịch sai tên địa danh: 'Bửu Long' (Bảo Long / 宝龙) bị dịch nhầm thành '宝玉' (Bửu Ngọc). **→ Gợi ý:** 宝龙（Bửu Long）青石 |
| `en` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. **→ Gợi ý:** Nguyễn Hữu Cảnh Temple |
| `en` | 🟡 MEDIUM | `blocks[5]` | nằm tại khu vực Cù lao Phố, phường Trấn Biên, tỉnh Đồng Nai. | is located in the Cù lao Phố area, phường Trấn Biên, tỉnh Đồng Nai. | `leftover_vi` | Sót từ hành chính tiếng Việt 'phường' và 'tỉnh' chưa dịch giữa câu tiếng Anh. **→ Gợi ý:** Trấn Biên Ward, Đồng Nai Province |
| `en` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh Temple | `leftover_vi` | Sót từ tiếng Việt 'thờ' trong tên địa danh tiếng Anh khi thay 'Đền' bằng 'Temple'. **→ Gợi ý:** Nguyễn Hữu Cảnh Temple |
| `ja` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. **→ Gợi ý:** グエン・フー・カイン祠 |
| `ja` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh祠 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '祠'. **→ Gợi ý:** グエン・フー・カイン祠 |
| `ko` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. **→ Gợi ý:** 응우옌 흐우 까인 사당 |
| `ko` | 🟡 MEDIUM | `blocks[5]` | nằm tại khu vực Cù lao Phố, phường Trấn Biên, tỉnh Đồng Nai. | 동나이성 쩐비엔坊 꾸라오포 지역에 위치해 있습니다. | `mixed_script` | Trộn chữ Hán (坊) trực tiếp vào từ tiếng Hàn (쩐비엔坊) thay vì dịch/phiên âm thống nhất sang Hangul. **→ Gợi ý:** 쩐비엔 프엉 |
| `ko` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh 사당 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '사당'. **→ Gợi ý:** 응우옌 흐우 까인 사당 |
| `zh` | 🟡 MEDIUM | `blocks[16]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. **→ Gợi ý:** 阮有镜庙 |
| `zh` | 🟡 MEDIUM | `headings[7]` | Đền thờ Nguyễn Hữu Cảnh | thờ Nguyễn Hữu Cảnh庙 | `leftover_vi` | Sót từ tiếng Việt 'thờ' trước tên nhân vật khi dịch 'Đền' thành '庙'. **→ Gợi ý:** 阮有镜庙 |
