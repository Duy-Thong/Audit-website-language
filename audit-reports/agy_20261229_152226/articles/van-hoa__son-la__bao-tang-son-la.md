# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/son-la/bao-tang-son-la`

- **Route:** `/van-hoa/son-la/bao-tang-son-la`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/son-la/bao-tang-son-la
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__son-la__bao-tang-son-la.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/son-la/bao-tang-son-la | 🟡 MEDIUM | 3 | 0 | 2 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/son-la/bao-tang-son-la | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/son-la/bao-tang-son-la | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[9]` | đặc biệt là sách chữ Thái cổ và sách cổ của người Dao. | especialmente libros en escritura tailandesa antigua y libros antiguos del pueblo Dao. | `cultural_term` | Dịch sai tộc người: 'chữ Thái cổ' (dân tộc Thái ở Việt Nam) bị dịch thành 'escritura tailandesa' (tiếng Thái Lan). | Sửa 'tailandesa' thành 'thai' ('escritura thai antigua'). |
| `zh` | 🟡 MEDIUM | `blocks[11]` | Giá trị của bảo tàng còn nằm ở vị trí trong quần thể di tích trên đồi Khau Cả. Sau khi tìm hiểu các bộ sưu tập lịch sử v | 博物馆的价值还在于其位于Khau Cả山丘遗迹群中的位置。在了解历史和文化收藏后，游客可以继续参观山罗监狱、苏孝桃树以及附近的纪念地点。这种连接方式使参观不仅集中于革命历史，还扩展到山罗各民族社区的文化生活、考古和记忆。 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Cả山丘遗迹群中的位置。在了解历史和文化收藏后，游客可以继续参观山罗监狱、苏孝桃树以及附近的纪念地点。这种连接方式使参观不仅集中于革命历史，还扩展到山罗各民族社区的文化生活、考古和记忆。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Bảo tàng Sơn La nằm trên đồi Khau Cả, thuộc phường Tô Hiệu, tỉnh Sơn La, trong không gian liền kề Di tích quốc gia đặc b | 山罗博物馆位于山罗省苏孝坊Khau Cả山丘上，紧邻山罗监狱国家特别遗迹。这里是收藏、研究和介绍数万件资料和实物的地方，这些资料和实物反映了山罗地区各民族社区的历史、考古、生活和文化。博物馆的位置与Khau Cả山丘上的遗迹群相连，是游客在 | `vi_diacritic_in_cjk` | Trộn chữ Việt có dấu thật trong thân bài: Cả山丘上，紧邻山罗监狱国家特别遗迹。这里是收藏、研究和介绍数万件资料和实物的地方，这些资料和实物反映了山罗地区各民族社区的历史、考古、生活和文化。博物馆的位置与Khau, Cả山丘上的遗迹群相连，是游客在继续参观山罗监狱之前了解山罗历史的合适停留点。 | Chuẩn hóa/dịch lại sang đúng ngôn ngữ đích, không sót chữ Hán/tiếng Anh/chữ Việt có dấu. |
| `zh` | 🔵 LOW | `blocks[5], blocks[10]` | trên đồi Khau Cả | Khau Cả山丘上 | `mixed_script` | Trộn tên tiếng Việt có dấu (Khau Cả) trực tiếp với chữ Hán (山丘). | Dùng phiên âm Hán Việt hoặc bỏ dấu như 「考卡山丘」 hoặc 「考卡（Khau Cả）山丘」. |
