# Báo cáo Audit Ngữ Nghĩa Bài Viết — `/van-hoa/ninh-binh/chua-co-le`

- **Route:** `/van-hoa/ninh-binh/chua-co-le`
- **URL gốc:** https://v3-deepculture.vercel.app/vi/van-hoa/ninh-binh/chua-co-le
- **Nguồn dữ liệu:** `data/articles/by-slug/van-hoa__ninh-binh__chua-co-le.json`
- **Người đánh giá:** AGY (Giai đoạn 3b — Semantic Review)

## Tổng quan theo ngôn ngữ

| Ngôn ngữ | URL | Mức độ cao nhất | Tổng lỗi | HIGH | MEDIUM | LOW |
|---|---|---|---:|---:|---:|---:|
| `en` (English) | https://v3-deepculture.vercel.app/en/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ja` (Japanese (日本語)) | https://v3-deepculture.vercel.app/ja/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `ko` (Korean (한국어)) | https://v3-deepculture.vercel.app/ko/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 2 | 0 | 2 | 0 |
| `zh` (Chinese Simplified (中文)) | https://v3-deepculture.vercel.app/zh/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `fr` (French (Français)) | https://v3-deepculture.vercel.app/fr/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `de` (German (Deutsch)) | https://v3-deepculture.vercel.app/de/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 1 | 0 | 1 | 0 |
| `es` (Spanish (Español)) | https://v3-deepculture.vercel.app/es/van-hoa/ninh-binh/chua-co-le | 🟡 MEDIUM | 2 | 0 | 1 | 1 |

## Chi tiết lỗi ngữ nghĩa & thuật ngữ

| Locale | Mức độ | Trường (`field`) | Tiếng Việt (`vi`) | Bản dịch hiện tại | Loại lỗi | Lý do | Gợi ý sửa |
|---|---|---|---|---|---|---|---|
| `de` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | Die Kuppeldächer, die Rolltüren und die Gestaltung der Fassaden | `mistranslation_architectural_term` | 'Cửa cuốn' (cửa vòm) bị dịch nhầm thành 'Rolltüren' (cửa cuốn). | Die Kuppeldächer, die Bogentüren und die Gestaltung der Fassaden |
| `en` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | The domed roof blocks, rolling doors, and facade organization | `mistranslation_architectural_term` | 'Cửa cuốn' trong ngữ cảnh kiến trúc mái vòm kiểu Tây phương là cửa vòm (arched doors/openings), bị dịch nhầm nghĩa thành 'rolling doors' (cửa cuốn hiện đại). | The domed roof blocks, arched doorways, and facade organization |
| `es` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | Los bloques de cúpulas, puertas enrollables y la forma de organización de las fachadas | `mistranslation_architectural_term` | 'Cửa cuốn' (cửa vòm) bị dịch nhầm thành 'puertas enrollables' (cửa cuốn). | Los bloques de cúpulas, puertas en arco y la forma de organización de las fachadas |
| `fr` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | Les volumes de toits en voûte, les portes roulantes et l'organisation des façades | `mistranslation_architectural_term` | 'Cửa cuốn' (cửa vòm) bị dịch nhầm thành 'portes roulantes' (cửa cuốn/cửa trượt). | Les volumes de toits en voûte, les portes en arc et l'organisation des façades |
| `ja` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | アーチ型の屋根、巻き上げ扉、ファサードの構成形式は | `mistranslation_architectural_term` | 'Cửa cuốn' (cửa vòm) bị dịch nhầm thành '巻き上げ扉' (cửa cuốn công nghiệp/cửa sập). | アーチ型の屋根、アーチ扉、ファサードの構成形式は |
| `ko` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | 아치형 지붕 블록, 롤러 셔터, 입면 구성 방식은 | `mistranslation_architectural_term` | 'Cửa cuốn' (cửa vòm) bị dịch nhầm thành '롤러 셔터' (cửa cuốn kim loại). | 아치형 지붕 블록, 아치형 문, 입면 구성 방식은 |
| `ko` | 🟡 MEDIUM | `description, blocks[4]` | Chùa Cổ Lễ (Thần Quang Tự) | 꼬레 사원(쩐꽝뜨) | `wrong_name_transliteration` | Tên chữ 'Thần Quang Tự' bị phiên âm nhầm thành '쩐꽝뜨' (Trần Quang Tự) thay vì '턴꽝뜨'. | 꼬레 사원(턴꽝뜨) |
| `zh` | 🟡 MEDIUM | `blocks[5]` | Các khối mái vòm, cửa cuốn và hình thức tổ chức mặt đứng | 拱顶、卷门和立面组织方式 | `mistranslation_architectural_term` | 'Cửa cuốn' (cửa vòm) bị dịch nhầm thành '卷门' (cửa cuốn hiện đại) thay vì '拱门'. | 拱顶、拱门和立面组织方式 |
| `es` | 🔵 LOW | `blocks[10]` | cho 27 tăng ni, trong đó có hai ni cô | para 27 monjes y monjas, incluidos dos monjas | `grammar_gender_agreement` | Sai giống ngữ pháp tiếng Tây Ban Nha: 'dos monjas' là giống cái, phải dùng 'incluidas' thay vì 'incluidos'. | para 27 monjes y monjas, incluidas dos monjas |
