# IGM Infinity

Bản vô hạn của Idle Guild Master web, dựng trên **Circle 2 (C2-0.29)**. Bản này thêm các bản sửa của web 1.2.49–1.3.4 và chế độ vô hạn.

## Triển khai (Cloudflare Pages)

Site tĩnh, không cần build: thư mục gốc của repo là thư mục xuất bản. Gói ảnh `img/sprites-bdb3dfd5.wasm` giống hệt bản gốc.

## Thành phần

- **Circle 2:**
  - Affix dungeon theo ngày, quái Blight, sự kiện và quà khi tìm kiếm.
  - Journal, Report, Collection, Weekly rule, Challenges & records.
  - Rebirth và buff kế thừa từ Circle 1.
  - Tên khu và cốt truyện mới, quái và raid mới của C2.
- **Bỏ khỏi Circle 2:** toàn bộ Automation (tự thu rương, bán, ghép, mặc đồ, uống thuốc, rút đội). Paragon được thay bằng Ascend vô hạn.
- **Thứ tự mở raid:**
  - Sleeping Planet mở ở phòng 150 của Hidden City of Larox (D10).
  - Kaunis mở ở phòng 100 của Lost Lands (D11).
  - The Dire Descent mở ở phòng 150 của Lost Lands.
  - The Tower mở khi hoàn thành The Dire Descent.
- **Bản sửa web 1.2.49–1.3.4:**
  - Elemental Blast cho Elemental Adept/Magus, 4 lựa chọn tier 6 cho Elemental Magus.
  - Sửa 6 công thức ghép.
  - Nhãn loại vũ khí/giáp trong cửa sổ item.
  - Gem store không bán lại unique raid đã mất với giá 1 gem.
  - Sửa cửa sổ: thả hoặc gộp pet vừa nở thì quay về cửa sổ trứng; cú chạm ngay sau CLOSE luôn bị bỏ qua; cửa sổ quay về cửa sổ trước (bán, ghép, dùng thuốc/Geode/trứng, thăng class, pet, công thức) không còn để lại bản sao, một lần CLOSE là thoát.
  - Ô vật phẩm ở Storage, Merchant và cửa sổ Loot nhỏ đi khoảng 24% (52 px), 5 ô một hàng trên điện thoại.
  - Cửa sổ Report: nút cuối (Refresh, Journal, Close) vừa màn hình hẹp.
  - Các phần khác của 1.2.49–1.3.4 (khóa Tavern, Skip, giá trị trait "+") Circle 2 đã có sẵn. Riêng Geode giữ giới hạn mỗi ngày của Circle 2.
- **Doctrine:** 40 ability (cost, mức tăng mỗi cấp, số cấp tối đa, hàng), 6 ability của mỗi doctrine, công thức điểm Doctrine và cách áp từng hiệu ứng đã đối chiếu khớp với APK.
- **College theo bản Android (APK):**
  - Quest College dùng chung cho mỗi doctrine; sao lên cấp College đó (cần 3 × cấp + 4 sao).
  - Mọi hero đã Ascend thuộc doctrine đó nhận LP bằng cấp College (tối đa 10), kể cả ngay sau khi đổi doctrine.
  - Refresh quest: 100 + 10 gem mỗi hero có doctrine, tối đa 250.
  - Save cũ: tiến độ LP riêng từng hero được gộp vào College của doctrine đó (giữ mức cao hơn).
- **Chế độ vô hạn:**
  - D vô hạn theo độ sâu (mỗi 250 phòng, quái +15% mỗi độ sâu, mốc lưu mỗi 5 độ sâu).
  - Tháp Vô Tận: mở khi clear 3 D, 25 phòng mỗi tầng.
  - Đá Vực và nâng cấp +N cho item raid.
  - Item raid rơi trong D sâu.
  - Ascend vô hạn: +(1 + 0,5K) chỉ số chính cho mỗi cấp cao hơn cấp tối đa tier trước. Exp mỗi cấp giữ như trước khi Ascend.
- **Đá Vực rơi khoảng 10% so với bản 0.1:** 0,1% mỗi độ sâu trên 1 (tối đa 2,5%) mỗi quái; trung bình d/10 viên khi xong độ sâu d; trung bình (1 + tầng/5)/10 viên mỗi tầng tháp.
- Save tách riêng (khóa `igm_infinity_save_v1`).

## Mã nguồn bản vá (`infinity/`)

- `base-circle2-c2-0.29.html`: bản Circle 2 gốc.
- `infinity_module.js`: phần thêm.
- `build.py`: tạo `index.html`. Mỗi chỗ sửa là một phép thay chuỗi có kiểm tra.
- `merge_data.py`: tạo `data-<hash>.json` = dữ liệu Circle 2 + phần khác nhau của dữ liệu web 1.2.48 → 1.3.4. Văn bản bộ Scarlet/Strand giữ bản Circle 2.

Thứ tự chạy lại: xóa `data-*.json` cũ, chạy `python3 infinity/merge_data.py`, rồi `python3 infinity/build.py`.
