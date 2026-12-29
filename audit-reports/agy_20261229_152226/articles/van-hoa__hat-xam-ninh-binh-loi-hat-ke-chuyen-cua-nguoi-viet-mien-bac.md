# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac`

- **Route:** `/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 2 | 1 | 1 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/hat-xam-ninh-binh-loi-hat-ke-chuyen-cua-nguoi-viet-mien-bac | 🟠 HIGH | 1 | 1 | 0 | 0 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do & Gợi ý sửa |
|---|---|---|---|---|---|---|
| `de` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(de.blocks)=28: In Yên Từ klopft ein kleines Paar Hände den Phách nach der Anleitung e | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `en` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(en.blocks)=28: In Yên Từ, a pair of small hands taps the phách to the guidance of an | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `es` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(es.blocks)=28: En Yên Từ, un par de manos pequeñas golpea el phách siguiendo las indi | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `fr` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(fr.blocks)=28: À Yên Từ, une petite main frappe le phách au rythme indiqué par un art | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ja` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(ja.blocks)=28: イエントゥでは、小さな手が年配の芸術家の指導に従って拍子木を打つ。その拍子は、新たなシンの歌への道を開いている。いつの日か、若い世代は、先人 | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(ko.blocks)=28: 옌뜨에서는 작은 손이 연로한 예술인의 지도에 따라 박자를 두드린다. 그 박자 소리는 새로운 쌤 가사로 가는 길을 열고 있다. | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `zh` | 🟠 HIGH | `blocks` | len(vi.blocks)=29: Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi | len(zh.blocks)=28: 在Yên Từ，一双小手随着年长艺人的指点敲击着拍板。那拍板的节奏正为新的盲人曲句子开辟道路。将来，年轻一代会有更多属于自己时代的故事可讲， | `index_shift` | Số phần tử mảng blocks lệch (28 so với 29 của vi), gây lệch chỉ mục các đoạn cuối. **→ Gợi ý:** Đồng bộ lại số phần tử mảng blocks khớp 1-1 với bản tiếng Việt. |
| `ko` | 🟡 MEDIUM | `blocks[27]` | Ở Yên Từ, một đôi tay nhỏ gõ phách theo lời chỉ của nghệ nhân cao tuổi. | 옌뜨에서는 작은 손이 연로한 예술인의 지도에 따라 박자를 두드린다. | `place_name_error` | Nhầm địa danh Yên Từ (Ninh Bình) thành Yên Tử (옌뜨, Quảng Ninh). **→ Gợi ý:** Sửa thành 옌뜨 (Yên Từ) để phân biệt với Yên Tử. |
