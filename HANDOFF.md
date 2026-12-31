# Bàn giao dự án hihi hanzi (để tiếp tục ở phiên/tài khoản mới)

Đọc file này + `CLAUDE.md` là nắm toàn bộ. Dự án đã chạy thật, code nằm hết trên GitHub.

## 1. Dự án là gì
Web **đọc sách tiếng Trung cho người Việt**, miễn phí. Chạm vào chữ chưa biết → hiện:
từ ghép + pinyin, âm Hán Việt (+ cảnh báo từ "khác nghĩa"), chữ dễ hơn có cùng bộ phận
(để so sánh/tránh nhầm), và chiết tự. Máy tự ghi "kho chữ chưa biết" để ôn.
Mọi thứ lưu trong trình duyệt người dùng (localStorage + IndexedDB), **không backend, không tài khoản**.

Tên: **hihi hanzi**. Icon: chữ 读 trắng trên nền đen.

## 2. Bối cảnh (vì sao có dự án này)
- Ban đầu Đắc Hùng muốn jailbreak **Kindle Paperwhite 4 (firmware 5.18.1.1.1)** + KOReader +
  plugin tra cứu để đọc sách tiếng Trung. (Phương pháp jailbreak phù hợp: **Sanctuary**,
  xem kindlemodding.org. Việc này **tạm gác lại**, chưa làm.)
- Sau đó pivot: biến ý tưởng đọc-để-học đó thành **web app công khai miễn phí** cho mọi người,
  kiếm tiền bằng **donate** (không bán), quảng bá bằng **clip ngắn** (YouTube/Reels/TikTok).

## 3. Trạng thái hiện tại — ĐÃ XONG
- Thư viện dữ liệu: `chars.json` (~5.500 chữ, phủ đủ HSK 3.0 3.000 chữ), `parts.json`
  (tên bộ phận tiếng Việt), `words.json` (~52.000 từ ghép). Dựng từ `tools/build.py`.
- App `index.html` (một file). Tính năng: đọc phân trang, chạm chữ tra cứu, pinyin hiện
  trên chữ đã chạm, kho chữ (chưa biết/đã thuộc, gặp lại 4 trang không chạm → thuộc),
  cặp chữ hay nhầm, nạp EPUB/TXT/dán đoạn, 15 bài "văn án" mẫu động lực.
- Font **Khải thể** (LXGW WenKai) + chọn Hắc/Tống; **nền đọc**: Trắng/Vàng giấy/Xám/Đêm.
- **Giao diện kiểu app đọc sách**: thanh tab dưới (📚 Thư viện · Aa Chữ & nền · ☆ Kho chữ ·
  ♥ Ủng hộ), chạm giữa ẩn/hiện thanh (đọc toàn màn hình), chạm mép lật trang.
- **Donate**: mã **VietQR tự vẽ** (hàm `vietqr()` + qrcode-generator), mức 10k/20k/
  **1 tỷ (troll: hiện mặt cười "Lậy bố!!! Không dám nhận!")**/tuỳ ý; nút **Lưu ảnh QR** +
  **Chép STK** + hướng dẫn "quét từ thư viện" cho người đọc cùng điện thoại.
  Tài khoản nhận: **Techcombank (BIN 970407) · 9901579088 · NGUYEN DAC HUNG** (sửa ở hằng `DONATE`).
- **PWA**: có `manifest.webmanifest` + icon → cài ra màn hình chính, chạy toàn màn hình.
- **Đã deploy**: GitHub Pages. Link: **https://dachungnguyen07.github.io/hihi-hanzi/**
  (repo `dachungnguyen07/hihi-hanzi`, Pages từ nhánh `main` / thư mục gốc).

## 4. Việc CÒN LẠI (ưu tiên từ trên xuống)
1. **100 kịch bản clip ngắn** (chưa làm) — xuất ra Excel từ dữ liệu cặp chữ dễ nhầm +
   từ Hán Việt khác nghĩa trong `words.json`/`chars.json`. Format đã chốt (xem mục 5).
   Mục tiêu: quay clip kéo người về web.
2. **Rút gọn / tên miền**: tạm dùng tinyurl.com/hihihanzi; sau có thể mua tên miền riêng
   (vd hihihanzi.com ~250k/năm) → thêm file `CNAME` + trỏ DNS về GitHub Pages.
3. **Bổ sung chiết tự**: còn ~557 chữ HSK chưa có chiết tự viết tay (phần lớn HSK1-4) —
   thêm vào `tools/src/notes.txt` rồi build lại.
4. **Rà độ chính xác** chiết tự tự sinh (nhãn hình thanh/hội ý/mẹo nhớ).
5. (Tuỳ) chế độ ôn tập; thêm văn án; đồng bộ kho chữ.
6. **Quét thử mã QR donate** một lần để chắc đúng tên + số tiền (chưa xác nhận).

## 5. Format 100 kịch bản clip (đã chốt với người dùng)
Mỗi dòng Excel = 1 clip, cột: **# | Loại | Hook (3s đầu) | Lời đọc | Chữ hiện trên màn hình | Caption + hashtag**.
Các loại: "Khác nghĩa" (博士 ≠ bác sĩ, nghĩa là tiến sĩ...), "Dễ nhầm" (辨/辩/辫...),
"Chiết tự" (vì sao 休 = người tựa cây...), "Hán Việt mở khoá" (biết 海 là hải → hải quân, hải đảo...).
Nguồn nội dung: lọc từ `chars.json` (trường chữ dễ nhầm `s`, chiết tự `e`, Hán Việt `v`) và
`words.json` (từ có cờ "khác nghĩa"). Giọng nhẹ nhàng, ngắn, cho người mới.

## 6. Cách tiếp tục (phiên/tài khoản mới)
```
git clone https://github.com/dachungnguyen07/hihi-hanzi
```
Mở thư mục bằng Claude Code → nó đọc `CLAUDE.md` + file này. Chạy thử:
`python3 -m http.server 8000` rồi mở http://localhost:8000.
Sửa giao diện/logic: trong `index.html`. Sửa dữ liệu chữ: trong `tools/src/*` rồi chạy
`tools/build.py` (cần tải các bộ dữ liệu nguồn — xem README mục Nguồn).

## 7. Sở thích người dùng
Đắc Hùng, người Việt, giỏi tiếng Trung (HSK5). Trả lời **tiếng Việt, ngắn gọn, thẳng thắn**.
Thích lặp nhanh: làm thử → chụp màn hình/đưa link → chỉnh. Hay nhờ "nghiên cứu cho hợp lý".
