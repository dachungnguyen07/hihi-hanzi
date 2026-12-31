# hihi hanzi

Web đọc sách tiếng Trung cho người Việt, miễn phí. Chạm vào chữ chưa biết để xem:
từ ghép + pinyin, âm Hán Việt, chữ dễ hơn có cùng bộ phận, và chiết tự. Máy tự ghi
lại "kho chữ chưa biết" để ôn. Tất cả lưu trong trình duyệt người dùng, không cần
đăng nhập, không máy chủ.

## Chạy thử
Đây là web tĩnh. Mở bằng một server tĩnh bất kỳ (vì có `fetch` các file JSON):

```bash
python3 -m http.server 8000   # rồi mở http://localhost:8000
```

Mở thẳng `index.html` bằng `file://` sẽ không tải được dữ liệu do trình duyệt chặn fetch.

## Cấu trúc
- `index.html` — toàn bộ app (một file: HTML + CSS + JS).
- `chars.json` — ~5.500 chữ: pinyin, nghĩa Việt, âm Hán Việt, bộ phận, chữ dễ hơn, chiết tự.
- `parts.json` — tên tiếng Việt của các bộ phận/thành phần chữ.
- `words.json` — ~52.000 từ ghép: pinyin, nghĩa Việt, (một số) âm Hán Việt + cảnh báo khác nghĩa.
- `kai.css` + `fonts/` — font Khải thể LXGW WenKai (bản màn hình, OFL), đã tách theo unicode-range.
- `tools/` — pipeline dựng dữ liệu (xem `tools/build.py`). Dữ liệu nguồn tải từ các repo mở
  liệt kê trong phần "Nguồn" bên dưới; không commit vào đây.

## Tính năng chính (trong index.html)
- Đọc cuộn dọc, hết chương bấm Chương sau; chạm chữ để tra (bảng tra thả từ trên xuống).
- Pinyin hiện phía trên đúng những chữ đã chạm; "kho chữ" (chưa biết / đã thuộc),
  gặp lại 4 trang không chạm thì tự chuyển "đã thuộc".
- Nạp sách riêng: EPUB (JSZip) hoặc TXT, hoặc dán đoạn văn. Sách lưu trong IndexedDB.
- Nút **Aa**: đổi font (Khải/Hắc/Tống), cỡ chữ, và nền đọc (Trắng/Vàng giấy/Xám/Đêm).
- 15 bài "văn án" mẫu (động lực, nhẹ nhàng) cho người mới.
- Khối **donate** cố định ở chân trang: mã VietQR tự vẽ (qrcode-generator), mức
  10k/20k/1 tỷ(troll)/tuỳ ý, nút Lưu ảnh QR + Chép STK, đổi màu theo nền.

## Cấu hình donate
Sửa hằng `DONATE` trong `index.html` (bank theo mã BIN napas, vd Techcombank = 970407).

## Nguồn dữ liệu (giấy phép)
- Hán–Việt: CVDICT (CC BY-SA), hanviet-pinyin-wordlist (MIT)
- Chiết tự/bộ phận: Make Me a Hanzi (LGPL), cjkvi-ids (GPLv2)
- Từ tiếng Việt: duyet/vietnamese-wordlist
- Danh sách chữ HSK 3.0: ivankra/hsk30
- Font: LXGW WenKai (OFL)
- Cognate Hán–Việt (đối chiếu): ryanphung/chinese-hanviet-cognates

Phần giải thích chữ do người làm trang viết, có thể có sai sót.

## Deploy
Web tĩnh — host ở GitHub Pages / Netlify / Cloudflare Pages đều được. Phục vụ từ gốc repo.
