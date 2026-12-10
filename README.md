# IGM Rework

Bản làm lại lộ trình của IGM Infinity (dựng trên **Circle 2 C2-0.29**): cùng thế giới, nhưng thứ tự dungeon, raid, level, exp và item đều được xếp lại.

## Thay đổi so với bản Infinity

- **Level và class:** class max level nhân đôi (10, 20, … 90), đổi class mỗi 10 level; mỗi level +1 chỉ số chính (kiếm Con, gậy Int, cung và dao Dex). Exp mỗi level chỉ còn khoảng 30% đường cong cũ (`0,15 × exp cũ(level/2)`, tối thiểu 5), để cả tier (gấp đôi số level) vẫn lên class nhanh hơn bản gốc — class mới mang kỹ năng mới nên cần đến sớm.
- **Doctrine:** mở khi hero đạt level 50 và chuyển sang tier 6 (level về 1), hoặc đã Ascend. Cứ 15 level trên mốc 50 được +1 điểm (tính qua mọi tier; hero đã Ascend được tính thêm 90 level trước đó), cộng điểm College như cũ. Hằng số `DOC_FIRST`, `DOC_STEP` ở đầu `infinity/rework_module.js`.
- **Thứ tự dungeon mới:** Elderwood, Gilded Capital, Sha'huri Dunes, Drowned Port, Ashen Field, Hollow Deep, Shattered Peaks, Shifting City, Burning Plains, Quaking Grove, Molten Valley. Second Ascent (raid) vẫn mở dungeon sau Hollow Deep.
- **Raid ở lại dungeon của chính nó** nên đi theo thứ tự dungeon mới: Slime Court (Elderwood 150), Last Coronation (Gilded Capital 150), Empty Pyramid (Sha'huri Dunes 150), Restless Catacombs (Ashen Field 150), Second Ascent (Hollow Deep 100), Endless Portal (Hollow Deep 220), Titan Foundry (Shattered Peaks 150), Cleansing Flagship (Burning Plains 180); Deep Core, Waking Planet, Kaunis Reborn mở từ Molten Valley (100) như Circle 2. The Tower Vaults mở khi clear Deep Core.
- **Cân bằng:** HP và sát thương quái của mỗi dungeon được đặt lại theo đúng vị trí mới trong lộ trình: bằng mức điển hình của dungeon đứng cùng vị trí ở bản gốc ×1,5 (HP và sát thương chỉnh riêng, bẫy theo hệ số sát thương), sau đó tinh chỉnh bằng mô phỏng cho D2–D5 (`TUNE` trong `infinity/rework_data.py`). Raid chỉ dịch theo vị trí mới ×1,5. Exp mỗi dungeon và chỉ số item cũng tính lại theo vị trí mới (khóa `rework` của file data). HP gốc của class nhân theo sức mạnh hero. D6–D11 chưa tinh chỉnh bằng mô phỏng vì đội thử quá yếu ở cuối game; cần chơi thật.
- **Item mới (273):** mỗi trang bị chế được có bản "reforged" (Crimson, Verdant, Azure, Violet, Jade, Amber, Rose, Frostbound) mạnh hơn khoảng 15%, dùng lại sprite gốc nhưng đổi màu bằng CSS (`image` dạng `sprite~h<hue>s<sat>`). Công thức: trang bị gốc + nửa số nguyên liệu nhiều nhất của công thức gốc.
- **Storage:** dòng "Storage is empty" chiếm hết hàng, không còn bị co.
- **Đã bỏ:** Evo34 Vial, Tháp Vô Tận, Đá Vực và điểm Abyss, D vô hạn theo độ sâu, Ascend vô hạn (Paragon của Circle 2 trở lại), quái ô nhiễm (Blight), quà của thương nhân lang thang khi tìm kiếm.
- Save dùng khóa mới `igm_rework_save_v1`; save của bản Infinity không dùng được (level class đã đổi).

Các phần còn lại (Circle 2, sửa lỗi web 1.2.49–1.3.4, College theo APK, bán hàng loạt, hiệu năng, không automation) giữ nguyên như bản Infinity bên dưới.

## Dựng lại

`python3 infinity/merge_data.py` → `python3 infinity/rework_data.py` → `python3 infinity/build.py`. Sau khi data đổi tên (hash), cập nhật `ASSETS` trong `sw.js`.

---

(Mô tả bản Infinity trước đây, một phần đã lỗi thời: Tháp, Đá Vực, D vô hạn và Ascend vô hạn không còn.)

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
  - Storage: nút "Select to sell" để chọn nhiều loại vật phẩm rồi bán hàng loạt (bán toàn bộ số lượng, mỗi loại một ô Market, có xác nhận).
  - Màn hình rộng (≥1000 px, 3 khung): hộp thoại giới hạn 420 px, vừa cỡ một màn điện thoại.
  - Bestiary: bấm vào vật phẩm đã mở của quái sẽ hiện các công thức đã mở liên quan (Builds from / Builds into).
  - Cửa sổ hero gọn hơn: dòng Ascension (+chỉ số, mức cộng các cấp sau) chuyển vào cửa sổ Doctrine, kèm chi tiết Loyalty Points: từ Level, từ College quest (x/10), đã dùng.
  - Raid không còn quái Blight (ô nhiễm); dungeon thường giữ 35% Blight như Circle 2.
  - Redeem code `chest20k`: rương loot chứa 20.000 vật phẩm thay vì 2.000.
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

## Hiệu năng (01/12)

Đo trên Chromium với save cuối game (24 hero, 6 đội):

| Đo | Trước | Sau |
|---|---|---|
| Mở game tới khi chơi được | ~2,0 s | ~0,8 s |
| Chạy bù khi vắng 1 ngày | ~6,3 s | ~2,8 s |
| Chạy bù khi vắng 7 ngày | ~23,5 s | ~12,9 s |
| CPU khi mở tab Dungeons | ~7,6% | ~4,7% |
| CPU khi mở cửa sổ trận | ~9,7% | ~4,8% |

Cách làm: nhớ sẵn chỉ số tăng theo cấp của từng hero; cộng chỉ số đồ không tạo mảng; không dựng chữ log khi không ghi log (chạy bù); tìm quest không tạo mảng; lấy ngày cho affix mỗi giây một lần; tô màu sprite song song lúc mở game; vẽ thanh tiến độ 20 lần/giây. Kết quả lối chơi giữ nguyên: cùng hạt giống, trạng thái sau 20.000 lượt của 6 đội trùng từng byte; chỉ số của mọi class ở mọi cấp trùng.

## Mã nguồn bản vá (`infinity/`)

- `base-circle2-c2-0.29.html`: bản Circle 2 gốc.
- `infinity_module.js`: phần thêm.
- `build.py`: tạo `index.html`. Mỗi chỗ sửa là một phép thay chuỗi có kiểm tra.
- `merge_data.py`: tạo `data-<hash>.json` = dữ liệu Circle 2 + phần khác nhau của dữ liệu web 1.2.48 → 1.3.4. Văn bản bộ Scarlet/Strand giữ bản Circle 2.

Thứ tự chạy lại: xóa `data-*.json` cũ, chạy `python3 infinity/merge_data.py`, rồi `python3 infinity/build.py`.
