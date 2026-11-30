# IGM Infinity

Bản mở rộng vô hạn của bản port web Idle Guild Master (web 1.3.4). Giữ nguyên game gốc từ đầu tới hết, chỉ thêm phần chơi tiếp sau khi clear.

## Triển khai (Cloudflare Pages)

Đây là site tĩnh, không cần build. Thư mục gốc của repo là thư mục xuất bản.

**Thiếu 1 file:** `img/sprites-bdb3dfd5.wasm` (4,4 MB, gói ảnh sprite). Chép file này từ bản Idle Guild Master gốc (cùng tên, cùng mã hash) vào `img/` trước khi deploy. Không có file này, game chạy nhưng không hiện ảnh.

## Có gì mới

- **Dungeon vô hạn (độ sâu):** khi một D đã tới phòng 250, mỗi 250 phòng tiếp theo mở độ sâu kế. Quái +15% HP và sát thương mỗi độ sâu. Exp × (2 − 0,9^(độ sâu − 1)), tối đa ×2. Wipe thì về mốc gần nhất (1, 5, 10, …). Chọn độ sâu và bật/tắt "Go deeper" ở màn Team Composition.
- **Đá Vực (Abyss Stone):** từ độ sâu 2, quái có thể rơi đá (1% mỗi độ sâu trên 1, tối đa 25%). Hoàn thành độ sâu d được d viên.
- **Item raid trong D sâu:** từ độ sâu 10, mỗi quái có 0,05% rơi item của các raid mà D đó mở.
- **Tháp Vô Tận (Infinity Tower):**
  - Mở khi đã clear 3 D (tới phòng 250).
  - 25 phòng mỗi tầng. Mỗi tầng bốc ngẫu nhiên một D đã clear làm nguồn phòng/quái.
  - Quái được quy về sức mạnh D khó nhất đã clear, rồi +15% mỗi tầng. Cứ tầng thứ 10 thêm +50%.
  - Mốc lưu mỗi 5 tầng.
  - Thưởng: exp của D khó nhất (tối đa ×2), 1 + tầng/5 Đá Vực mỗi tầng, từ tầng 10 có 20% nhận một item raid mỗi tầng, 50 gem lần đầu clear mỗi tầng chia hết cho 10.
- **Nâng cấp item raid (+N):** mở vũ khí/giáp/phụ kiện raid trong kho. Lên +1 tốn 1 bản thừa + 10 × (cấp kế) Đá Vực. Mỗi + cho +5% chỉ số của item, áp cho mọi bản đang dùng.
- **Ascend vô hạn thay Paragon:** hero cấp 45 class cuối luôn Ascend lại được. Ở lần Ascend thứ K, mỗi cấp cao hơn cấp tối đa của tier trước cho +(1 + 0,5K) chỉ số chính (kiếm Con, gậy Int, cung và dao Dex); phần cộng giữ mãi. Exp mỗi cấp giữ như trước khi Ascend (bỏ ×1,5). Paragon cũ đổi thành số lần Ascend, bỏ hệ số chỉ số của Paragon.
- Save tách riêng khỏi Idle Guild Master (khóa `igm_infinity_save_v1`). Chuyển save bằng Export/Import.

## Mã nguồn bản vá

`infinity/` chứa bản gốc (`base-web-1.3.4.html`), mô-đun thêm (`infinity_module.js`) và `build.py`. Chạy `python3 infinity/build.py` để tạo lại `index.html`. Mỗi chỗ sửa là một phép thay chuỗi có kiểm tra, nên nếu bản gốc đổi thì build báo lỗi đúng chỗ.
