# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/quang-ngai/chua-minh-duc`

- **Route:** `/van-hoa/quang-ngai/chua-minh-duc`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/quang-ngai/chua-minh-duc
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__quang-ngai__chua-minh-duc.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/quang-ngai/chua-minh-duc | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/quang-ngai/chua-minh-duc | 🟠 HIGH | 8 | 3 | 5 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/quang-ngai/chua-minh-duc | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `zh` | 🟠 HIGH | `blocks[5]` | ...tỉnh Quảng Ngãi... cầu Cổ Lũy... cửa biển Cửa Đại... | ...广 Ngãi省... 古 Lũy 桥... 大 Cửa 海口... | `mixed_script` | Sót nhiều từ tiếng Việt có dấu (Ngãi, Lũy, Cửa) giữa đoạn văn tiếng Trung. | ...广义省... 古垒桥... 大岱海口... |
| `zh` | 🟠 HIGH | `blocks[8]` | ...gần cầu Cổ Lũy và cửa biển Cửa Đại... | ...靠近古 Lũy 桥和大 Cửa 海口... | `mixed_script` | Sót từ tiếng Việt có dấu 'Lũy' và 'Cửa' giữa câu tiếng Trung. | ...靠近古垒桥和大岱海口... |
| `zh` | 🟠 HIGH | `headings[3], blocks[6]` | Tượng Quán Thế Âm cao 125m nhìn ra cửa biển Cửa Đại | 高125米、面向大 Cửa 海口的观世音像 | `mixed_script` | Sót từ tiếng Việt có dấu 'Cửa' trong câu tiếng Trung và đảo ngược trật tự tên riêng 'Cửa Đại'. | 高125米、面向大岱海口的观世音像 |
| `ko` | 🟡 MEDIUM | `headings[3], blocks[5], blocks[6], blocks[8]` | cửa biển Cửa Đại | 쩌우다이 해구 | `wrong_name` | Phiên âm sai tên địa danh 'Cửa Đại' thành '쩌우다이' (nhầm với Châu Đại). | 끄어다이 해구 |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Theo Báo Quảng Ngãi... | 据《广 Ngãi报》报道... | `mixed_script` | Sót từ tiếng Việt có dấu 'Ngãi' trong tên tờ báo tiếng Trung. | 据《广义报》报道... |
| `zh` | 🟡 MEDIUM | `blocks[10]` | Theo Báo Quảng Ngãi, khi đặt đá xây dựng năm 2020, chánh điện Chùa Minh Đức được thiết kế với diện tích khoảng 10.800 m² | 据《广 Ngãi报》报道，2020年奠基时，明德寺大殿设计面积约10,800平方米，高37米。整个天马文化区有许多项目，如大殿、广场、宝塔、佛教博物馆、禅堂、龙华园、白马园以及布置佛像的区域。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Ngãi报》报道，2020年奠基时，明德寺大殿设计面积约10,800平方米，高37米。整个天马文化区有许多项目，如大殿、广场、宝塔、佛教博物馆、禅堂、龙华园、白马园以及布置佛像的区域。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[12]` | ...thuộc xã Tịnh Khê, tỉnh Quảng Ngãi. | ...现属广 Ngãi省静溪社。 | `mixed_script` | Sót từ tiếng Việt có dấu 'Ngãi' trong tên tỉnh. | ...现属广义省静溪社。 |
| `zh` | 🟡 MEDIUM | `blocks[12]` | Sau khi địa giới được sắp xếp năm 2025, toàn bộ khu vực Tịnh Long và Tịnh Khê cũ nơi có Chùa Minh Đức hiện thuộc xã Tịnh | 2025年行政区划调整后，明德寺所在的整个旧静隆和静溪地区现属广 Ngãi省静溪社。2026年，该寺继续举办文化、信仰活动，并接待大量民众和游客前来参观、朝拜。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Ngãi省静溪社。2026年，该寺继续举办文化、信仰活动，并接待大量民众和游客前来参观、朝拜。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Chùa Minh Đức tọa lạc trên núi Thiên Mã, xã Tịnh Khê, tỉnh Quảng Ngãi, ở khu vực cuối sông Trà Khúc gần cửa biển Cửa Đại | 明德寺坐落于广 Ngãi省静溪社的天马山上，位于茶曲江末端靠近大 Cửa 海口一带。该寺是天马文化区的中心工程。从山上位置，游客可以眺望茶曲江、古 Lũy 桥、海口区域以及面向东海的方向。整个建筑群中最引人注目的是高达125米的观世音菩萨像 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Ngãi省静溪社的天马山上，位于茶曲江末端靠近大 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
