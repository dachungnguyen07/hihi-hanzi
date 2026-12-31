# Ghi chú cho Claude Code — dự án hihi hanzi

Web đọc chữ Hán cho người Việt. **Toàn bộ app nằm trong một file `index.html`**
(HTML + CSS + JS thuần, không framework, không build step cho phần web). Dữ liệu là
3 file JSON tĩnh + font tách sẵn.

## Nguyên tắc khi sửa
- Giữ mọi thứ trong `index.html`; không thêm framework/bundler cho phần web.
- Web tĩnh: luôn test qua server tĩnh (`python3 -m http.server`), không mở `file://`.
- Thư viện ngoài chỉ dùng: JSZip (đọc EPUB), qrcode-generator (vẽ VietQR). Nạp qua CDN.
- Lưu trạng thái người dùng: localStorage (cài đặt, kho chữ) + IndexedDB (sách đã nạp).
  Không có backend, không tài khoản.
- Donate: mã VietQR tự dựng theo chuẩn EMVCo/napas trong hàm `vietqr()`; sửa tài khoản
  ở hằng `DONATE` (bank = mã BIN napas).

## Dữ liệu (tools/)
- `tools/build.py` dựng `chars.json`/`parts.json`/`words.json` từ các bộ dữ liệu mở
  (Make Me a Hanzi, cjkvi-ids, CVDICT, hanviet-pinyin-wordlist, vietnamese-wordlist,
  hsk30, chinese-hanviet-cognates). Các bộ này tải về lúc build, không commit.
- `tools/src/` chứa phần viết tay: tên bộ phận tiếng Việt (`comp.txt`), chiết tự
  viết tay (`notes.txt`), cảnh báo từ Hán Việt khác nghĩa (`false.txt`), danh sách
  cặp ghép sai cần loại (`drop.txt`).
- Khi sửa chiết tự/nghĩa: ưu tiên sửa trong `tools/src/*` rồi chạy lại build, thay vì
  sửa tay trong JSON.

## Việc còn dang dở / định hướng
- Phát hành miễn phí cho cộng đồng (GitHub Pages). Quảng bá bằng clip ngắn (YouTube/Reels/TikTok).
- Còn ~557 chữ HSK chưa có chiết tự viết tay (phần lớn HSK1-4); nên bổ sung dần.
- Rà lại độ chính xác của chiết tự tự sinh (gắn nhãn hình thanh/hội ý/mẹo nhớ).
- Có thể thêm: nhiều bài "văn án" mẫu hơn; chế độ ôn tập; đồng bộ kho chữ (nếu sau này cần).

## Người dùng
Đắc Hùng — người Việt, giỏi tiếng Trung (HSK5). Trả lời bằng tiếng Việt, ngắn gọn.
