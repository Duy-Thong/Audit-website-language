# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/lao-cai/chua-tung-lam`

- **Route:** `/van-hoa/lao-cai/chua-tung-lam`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/lao-cai/chua-tung-lam
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__lao-cai__chua-tung-lam.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/lao-cai/chua-tung-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/lao-cai/chua-tung-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/lao-cai/chua-tung-lam | 🔵 LOW | 1 | 0 | 0 | 1 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/lao-cai/chua-tung-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/lao-cai/chua-tung-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/lao-cai/chua-tung-lam | 🟢 OK | 0 | 0 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/lao-cai/chua-tung-lam | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en` | 🔵 LOW | `blocks[7]` | ban đầu chỉ là một am nhỏ làm bằng tre, nứa và lá. | at first only a small hermitage made of bamboo, rattan, and leaves. | `mistranslation` | 'nứa' là một loại tre/trúc thân mỏng (thin bamboo), không phải 'rattan' (cây mây). | at first only a small hermitage made of bamboo, thin bamboo (nứa), and leaves. |
| `ja` | 🔵 LOW | `blocks[7]` | ban đầu chỉ là một am nhỏ làm bằng tre, nứa và lá. | 当初は竹、籐、葉で作られた小さな庵にすぎませんでした。 | `mistranslation` | 'nứa' bị dịch thành '籐' (cây mây) thay vì loại tre nứa thân mỏng. | 当初は竹や葉で作られた小さな庵にすぎませんでした。 |
| `ko` | 🔵 LOW | `blocks[7]` | ban đầu chỉ là một am nhỏ làm bằng tre, nứa và lá. | 처음에는 대나무와 갈대로 만든 작은 암자에 불과했다. | `omission` | Dịch sót yếu tố 'và lá' (나뭇잎) và dịch 'nứa' thành '갈대' (cây sậy). | 처음에는 대나무와 나뭇잎으로 만든 작은 암자에 불과했다. |
