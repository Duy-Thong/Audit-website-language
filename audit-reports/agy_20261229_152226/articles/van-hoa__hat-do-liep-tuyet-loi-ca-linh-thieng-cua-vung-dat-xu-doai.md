# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai`

- **Route:** `/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 4 | 2 | 0 | 2 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 2 | 2 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-do-liep-tuyet-loi-ca-linh-thieng-cua-vung-dat-xu-doai | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to 'Ursprung im Glauben an die Verehrung des Tản Viên Sơn Thánh'] | `array_mismatch` | de blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the German translation of vi blocks[4] at blocks[4]. |
| `en` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to 'Origins in the worship of Tản Viên Sơn Thánh'] | `array_mismatch` | en blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the English translation of vi blocks[4] at blocks[4]. |
| `es` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to 'Origen de la creencia en el culto a Tản Viên Sơn Thánh'] | `array_mismatch` | es blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the Spanish translation of vi blocks[4] at blocks[4]. |
| `fr` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to 'Aux origines du culte de Tản Viên Sơn Thánh'] | `array_mismatch` | fr blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the French translation of vi blocks[4] at blocks[4]. |
| `ja` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to 'Tản Viên Sơn Thánh 信仰に由来する'] | `array_mismatch` | ja blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the Japanese translation of vi blocks[4] at blocks[4]. |
| `ko` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to '떤비엔선타인(Tản Viên Sơn Thánh) 신앙에서 비롯된 기원'] | `array_mismatch` | ko blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the Korean translation of vi blocks[4] at blocks[4]. |
| `ko` | 🟠 HIGH | `blocks[5]` | Bà Nguyễn Thị Lan kể rằng xưa Thánh Tản đi qua vùng ven sông Tích, đến đất Lạp Hạ... | 응우옌 티 란(Nguyễn Thị Lan) 할머니는 옛날 떤비엔선타인(Tản Viên Sơn Thánh)이 락(Tích) 강변 지역을 지나... | `wrong_place_name` | 'sông Tích' (Tích River) is wrongly transliterated as '락(Tích)' (Lạc) instead of '띡(Tích)' / '틱(Tích)' (also in description). | ...띡(Tích) 강변 지역을 지나... |
| `zh` | 🟠 HIGH | `blocks` | Hát dô là loại hình diễn xướng nghi lễ của người Việt ở Liệp Tuyết, nay thuộc xã Kiều Phú, Hà Nội... | [blocks[4] jumps directly to '源于对伞圆山圣的信仰'] | `array_mismatch` | zh blocks has 23 items vs 24 in vi: the intro paragraph vi blocks[4] ('Hát dô là loại hình diễn xướng nghi lễ...') is completely omitted, shifting all subsequent blocks by 1. | Insert the Chinese translation of vi blocks[4] at blocks[4]. |
| `zh` | 🟠 HIGH | `blocks[22]` | Mỗi lần chiếc quạt mở ra trước đền Khánh Xuân, lời cầu mùa lại có thêm một dịp đến với người nghe... | 每当扇子在庆春祠前展开，祈 season 的歌声又多了一次抵达听众的机会，并继续走向未来的一个个春天。 | `mixed_script` | Untranslated English word 'season' appears inside the Chinese sentence ('祈 season 的歌声') for 'lời cầu mùa' (prayer for a good harvest). | 每当扇子在庆春祠前展开，祈求丰收的歌声又多了一次抵达听众的机会... |
| `ja` | 🟡 MEDIUM | `blocks[12]` | ...hát dô có ba lối: hát thờ trong đền, hát chúc và hát múa bỏ bộ ngoài sân. | ...hát dô には三つの様式がある。祠の中での hát thờ、hát chúc、そして庭での hát múa bỏ bộ である。 | `untranslated_term` | Vietnamese singing mode names 'hát thờ' (ritual worship singing) and 'hát chúc' (congratulatory singing) are left untranslated in Japanese. | ...祠の中での祭祀歌唱（hát thờ）、祝賀歌唱（hát chúc）、そして庭での歌と舞（hát múa bỏ bộ）である。 |
| `ko` | 🔵 LOW | `blocks[18]` | Trước đó, năm 1977, hai tác giả Trần Bảo Hưng và Nguyễn Đăng Hòe đã xuất bản sách... | 그 전에, 1977년에 짜언 바오 흥(Trần Bảo Hưng)과 응우옌 당 호에(Nguyễn Đăng Hòe) 두 저자가... | `typo` | Surname 'Trần' is mistransliterated as '짜언' instead of '쩐'. | ...쩐 바오 흥(Trần Bảo Hưng)과... |
| `ko` | 🔵 LOW | `blocks[8]` | Theo Báo Đại biểu Nhân dân, hội được tổ chức lần cuối năm 1926. | 인민대표보(Dại biểu Nhân dân)에 따르면, 축제는 1926년에 마지막으로 열렸다. | `typo` | Vietnamese name 'Đại biểu Nhân dân' misspelled as 'Dại biểu Nhân dân' (missing crossbar on Đ). | 인민대표보(Đại biểu Nhân dân)에 따르면... |
