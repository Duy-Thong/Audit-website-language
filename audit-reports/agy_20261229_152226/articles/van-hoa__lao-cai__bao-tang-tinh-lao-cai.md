# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/bao-tang-tinh-lao-cai`

- **Route:** `/van-hoa/lao-cai/bao-tang-tinh-lao-cai`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/bao-tang-tinh-lao-cai
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__bao-tang-tinh-lao-cai.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🔵 LOW | 1 | 0 | 0 | 1 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/bao-tang-tinh-lao-cai | 🟡 MEDIUM | 1 | 0 | 1 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `es` | 🟡 MEDIUM | `blocks[7]` | sau khi tỉnh Lào Cai được tái lập. | tras la restablecimiento de la provincia de Lao Cai. | `GRAMMAR_ERROR` | Sai giống ngữ pháp tiếng Tây Ban Nha: "restablecimiento" là giống đực nên phải dùng "el", không phải "la". | tras el restablecimiento de la provincia de Lao Cai. |
| `zh` | 🟡 MEDIUM | `blocks[10]` | các cộng đồng dân tộc Mông, Dao, Tày, Giáy, Nùng, Hà Nhì, Phù Lá, Xa Phó... | 苗族、瑶族、岱依族、热依族、侬族、哈尼族、夫拉族、拉祜族等民族社区的生活。 | `MISTRANSLATION` | Dịch sai tên dân tộc "Xa Phó" (nhóm địa phương của dân tộc Phù Lá) thành "拉祜族" (dân tộc La Hủ). | 苗族、瑶族、岱依族、热依族、侬族、哈尼族、夫拉族、沙坡族等民族社区的生活。 |
| `fr` | 🔵 LOW | `blocks[7]` | sau khi tỉnh Lào Cai được tái lập. | après la réétablissement de la province de Lào Cai. | `GRAMMAR_ERROR` | Sai giống và chính tả tiếng Pháp: "établissement" là giống đực và viết là "le rétablissement", không phải "la réétablissement". | après le rétablissement de la province de Lào Cai. |
| `zh` | 🔵 LOW | `blocks[7]` | Những ngày đầu, bảo tàng chỉ có hơn mười hiện vật. | 最初，博物馆仅有十餘件文物。 | `MIXED_SCRIPT` | Lẫn chữ Hán phồn thể "餘" trong văn bản tiếng Trung giản thể. | 最初，博物馆仅有十余件文物。 |
