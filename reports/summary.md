# Tổng hợp Kiểm thử Ngôn ngữ (i18n) — `v3-deepculture.vercel.app`

## 1. Bảng Tổng kết 8 Ngôn ngữ

| Báo cáo | Keys | i18n Critical | i18n Major | i18n Minor | Trang chức năng lỗi | `/van-hoa/*` lẫn tiếng Việt | `/van-hoa/*` `<title>` tiếng Việt | Redirect (307/308) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [vi.md](./vi.md) | 723 | 0 | 0 | 0 | 0/16 | 0/659 | 0/659 | 0 |
| [en.md](./en.md) | 723 | 0 | 0 | 0 | 15/16 | 643/659 | 250/659 | 0 |
| [ja.md](./ja.md) | 723 | 0 | 0 | 1 | 15/16 | 639/659 | 71/659 | 0 |
| [ko.md](./ko.md) | 723 | 0 | 0 | 1 | 15/16 | 639/659 | 71/659 | 0 |
| [zh.md](./zh.md) | 723 | 0 | 0 | 1 | 15/16 | 641/659 | 74/659 | 0 |
| [fr.md](./fr.md) | 723 | 0 | 17 | 13 | 16/16 | 658/659 | 533/659 | 0 |
| [de.md](./de.md) | 723 | 0 | 0 | 16 | 15/16 | 657/659 | 530/659 | 0 |
| [es.md](./es.md) | 723 | 0 | 0 | 8 | 15/16 | 657/659 | 404/659 | 0 |

## 2. Chuỗi Tiếng Việt Hardcode trong App JS Chunks (theo Route)

- **Route `/chat`** (`_next__static__chunks__app__[locale]__chat__page-5a3c572a978de7a3.js`): **109** chuỗi tiếng Việt hardcode
- **Route `/cong-dong/khoanh-khac`** (`_next__static__chunks__app__[locale]__cong-dong__khoanh-khac__page-e64da2af4fc602a7.js`): **3** chuỗi tiếng Việt hardcode
- **Route `/cong-dong`** (`_next__static__chunks__app__[locale]__cong-dong__page-7451d715dc2da7c0.js`): **38** chuỗi tiếng Việt hardcode
- **Route `/dong-chay-thoi-gian`** (`_next__static__chunks__app__[locale]__dong-chay-thoi-gian__page-064475d3e5de515d.js`): **34** chuỗi tiếng Việt hardcode
- **Route `/ke-chuyen/bai-viet/[slug]`** (`_next__static__chunks__app__[locale]__ke-chuyen__bai-viet__[slug]__page-eaf3e810eec8c2f0.js`): **2** chuỗi tiếng Việt hardcode
- **Route `(layout dùng chung mọi trang)`** (`_next__static__chunks__app__[locale]__layout-4d2c4110a1cfc96b.js`): **4** chuỗi tiếng Việt hardcode
- **Route `(trang 404)`** (`_next__static__chunks__app__[locale]__not-found-8d340d1b1ce84934.js`): **23** chuỗi tiếng Việt hardcode
- **Route `/`** (`_next__static__chunks__app__[locale]__page-04ba7700f5bb24e9.js`): **25** chuỗi tiếng Việt hardcode
- **Route `/tet-viet-2027`** (`_next__static__chunks__app__[locale]__tet-viet-2027__page-4c0acadcd99cf701.js`): **16** chuỗi tiếng Việt hardcode

Xem chi tiết đầy đủ từng chuỗi trong `data/hardcoded_js_strings.json` và từng file báo cáo ngôn ngữ ở bảng trên.
