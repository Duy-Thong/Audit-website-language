# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo`

- **Route:** `/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟢 OK | 0 | 0 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟢 OK | 0 | 0 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟢 OK | 0 | 0 | 0 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟢 OK | 0 | 0 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟡 MEDIUM | 2 | 0 | 1 | 1 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/tieng-trong-dong-giua-dai-ngan-hanh-trinh-kham-pha-dan-toc-lo-lo | 🟢 OK | 0 | 0 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `en, ja, ko, zh, fr, de, es` | 🟠 HIGH | `blocks` | Giữa những dãy núi đá trùng điệp nơi địa đầu cực Bắc Tổ quốc, cộng đồng người Lô Lô đã bền bỉ gây dựng cuộc sống... | (Thiếu blocks[4] — đoạn mở đầu của bài) | `array_mismatch` | Tất cả 7 bản dịch đều có 56 phần tử trong blocks thay vì 57 như bản vi do bỏ sót hoàn toàn đoạn văn mở đầu (vi.blocks[4]). | Bổ sung bản dịch của vi.blocks[4] vào vị trí blocks[4] cho cả 7 ngôn ngữ. |
| `de` | 🟡 MEDIUM | `blocks[5]` | đặc biệt là các nhóm cư dân sinh sống tại khu vực Vân Nam. | insbesondere zu den Bevölkerungsgruppen in der Region Vân Nam. | `untranslated_place_name` | Địa danh 'Vân Nam' (Trung Quốc) bị giữ nguyên dạng tiếng Việt trong câu tiếng Đức thay vì 'Yunnan'. | Sửa 'Vân Nam' thành 'Yunnan'. |
| `en, ja, ko, zh, fr, de, es` | 🟡 MEDIUM | `title, h1, headings[0], blocks[2]` | Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc Lô Lô | Tiếng trống đồng giữa đại ngàn: Hành trình khám phá dân tộc Lô Lô | `untranslated_title` | Toàn bộ thân bài đã được dịch nhưng tiêu đề (title, h1, headings[0], blocks[2]) vẫn giữ nguyên tiếng Việt ở cả 7 ngôn ngữ. | Dịch tiêu đề bài viết sang 7 ngôn ngữ tương ứng. |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Cộng đồng này có mối quan hệ lịch sử và văn hóa gần gũi với người Di ở Trung Quốc | 这个群体与中国境内的 Di 人，尤其是居住在云南地区的居民群体，有着密切的历史和文化联系。 | `untranslated_term` | Tên dân tộc Di (người Di ở Trung Quốc) không được dịch sang tiếng Trung là '彝族' mà để chữ Latin 'Di 人'. | Sửa 'Di 人' thành '彝族'. |
| `de` | 🔵 LOW | `blocks[16]` | nhà ở truyền thống có thể là nhà nền đất, nhà sàn hoặc nhà nửa sàn nửa đất. | kann die traditionelle Behausung ein Erdhäusern, ein Pfahlhaus oder ein halbes Pfahl- und halbes Erdhäusern sein. | `grammar_error` | Sai ngữ pháp tiếng Đức: dùng mạo từ số ít 'ein' với danh từ số nhiều 'Erdhäusern' (đúng phải là 'Erdhaus'). | Sửa 'Erdhäusern' thành 'Erdhaus' ở cả hai chỗ. |
