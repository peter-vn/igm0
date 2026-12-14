# IGM Rework

Bản làm lại lộ trình của IGM Infinity (dựng trên **Circle 2 C2-0.29**): cùng thế giới, lộ trình gốc được kéo dài thêm 11 dungeon và 4 raid mới, level, exp, item và độ khó quái được chỉnh lại.

## Bản mở rộng (Rework 0.2)

- **Lộ trình tuyến tính 22 dungeon.** Giữa hai vùng cũ có một "vùng chuyển tiếp"; vùng cũ mở vùng chuyển tiếp ở đúng mốc cũ (80/100 phòng), vùng chuyển tiếp mở vùng kế tiếp ở phòng 60:
  Elderwood → **Witherbloom Hollow** → Sha'huri Dunes → **The Glass Flats** → Ashen Field → **The Pilgrims' Road** → Gilded Capital → **The Undercroft** → Drowned Port → **The Rime Fjord** → Shattered Peaks → **The Emberfrost Chasm** → Hollow Deep → (Second Ascent) → Quaking Grove → **The Cinder Thicket** → Burning Plains → **Starfall Crater** → Shifting City → **The Mirror Quarter** → Molten Valley → (Deep Core) → **The Sunless Rift** → **The Hollow Crown** → **The Mirror Throne** (raid cuối).
- **Quái vùng chuyển tiếp** là họ hàng đổi màu của quái hai vùng hai bên, chỉ số (HP, sát thương, exp) lấy trung bình nhân giữa mức điển hình (trung vị) của hai vùng, nên mỗi vùng là một bậc thang giữa hai vùng cũ. Hai vùng hậu truyện mạnh hơn Molten Valley ×1,35 và ×1,75; Hollow Crown có thêm "Fallen" adventurer (dùng sprite class hero).
- **4 raid mới:** The Rotroot Heart (Witherbloom 120, 5 hero), The Drowned Vault (Undercroft 120, 8 hero), The Fallen Observatory (Starfall Crater 120, 8 hero), The Mirror Throne (Hollow Crown 100, 14 hero, epic raid: chinh phục một lần, không vô hạn). Boss mỗi raid rơi một unique: Rotroot Circlet, Drowned Captain's Cutlass, Starfall Staff, Crown of Reflections.
- **Item mới (143):** mỗi vùng mới có 2 nguyên liệu và một bộ trang bị chế tạo (vũ khí 4 loại, giáp 3 loại, phụ kiện) — bản đổi màu của trang bị vùng phía trước, yếu hơn khoảng 10% để làm cầu nối; bộ của hai vùng hậu truyện mạnh hơn trang bị Molten Valley ×1,3 và ×1,65. Dùng lại sprite chưa dùng: Throwing Knives, Throwing Axe. Merchant bán nguyên liệu và trang bị của vùng mới.
- **Sự kiện tìm kiếm riêng** mỗi vùng: bẫy theo Con/Dex/Int, suối hồi máu, bào tử độc, gió thủy tinh, lời nguyền, phúc lành (Inspire, Regeneration), bóng tối (Undercroft 35%, Sunless Rift 60%).
- **Ảnh:** dungeon/raid mới dùng lại ảnh nền cũ qua CSS filter (`D.rw.art`); quái và item dùng sprite cũ với khóa `sprite~r<hue>s<sat>b<bright>`. Thẻ dungeon nào không có ảnh "summary" giờ hiện ảnh nền khu đó.
- **Thành tựu mới:** Rotroot, Count Them All, Way Home, Sunless, The Hollow King.
- **Doctrine theo game gốc:** điểm Doctrine từ level là riêng từng hero (mỗi 15 level sau khi mở được 1 điểm, cộng dồn qua các tier); quest College nâng cấp College của doctrine, và Loyalty Points từ cấp College dùng chung cho mọi hero thuộc doctrine đó. (Bản 0.2 lỡ đổi LP thành riêng từng hero; save đã chạy bản đó được gộp lại vào College, giữ mức cao nhất.)
- **Rework 0.6 - skill Warcraft III + doctrine lore**: 4 họ passive mới (Bash cho dòng Dwarf, Devotion Aura cho dòng Steward, Trueshot Aura cho dòng Marksman, Brilliance Aura cho dòng Elementalist; aura chỉ có tác dụng khi hero còn sống trong trận), 20 skill active đổi tên theo Warcraft III (Holy Light, Divine Shield, Volley, Cleave...), tốc độ đánh từ Dex dùng lại hành động EXTRA_ATTACK của game gốc, giáp từ Dex = 0.05 Defense mỗi điểm. 8 doctrine đổi tên theo các dân tộc Middle-earth (số liệu giữ nguyên). Đội test cập nhật theo các line mới.
- **Rework 0.7 - hoàn thiện lore**: mô tả boss/quái/log truyện đổi sang Middle-earth (Saruman, Gríma, Durin's Bane...), mô tả 5 skill CURSE (Despair + triệu hồi thú) đồng bộ với chuỗi hiển thị, bộ đồ đổi tên (Silvan, Rohirric, Dúnedain, Lothlórien, Noldorin, Dwarven, Istari, Eregion, Winterforged), bỏ các từ cũ (corruption, Capital, Titan, Lich...).
- **Rework 0.7b**: Cleave đánh lan thêm 50% sang một địch ngẫu nhiên khác; Stomp → War Stomp, Desert Judgement → Rain of Harad. Rà soát cho thấy đa số skill active gốc đã có cơ chế tương đương Warcraft III (Storm Bolt, Thunder Clap, Chain Lightning, Frost Nova, Blizzard, Avatar, Holy Light, Banner...), nên chỉ sửa chỗ thật sự khác. Chưa có Slow/Entangling Roots vì game không có cơ chế tốc độ lượt.
- **Rework 0.7c**: viết lại mô tả của 121 quái/boss theo Middle-earth (Nazgûl, Balrog, Shelob, Smaug, Saruman...) kèm 57 biến thể Blight; giữ nguyên gợi ý cơ chế (ví dụ "vật lý kém hiệu quả"). Chỉ số quái giữ nguyên.
- **Rework 0.8**: tộc Man → Human; rà soát sprite (đổi/tô lại màu cho hợp lore: Smaug, Gothmog, Fell Beast, Black Númenórean, tuyến Dwarf đỏ-vàng, tuyến Gondor trắng-bạc); đổi tên ~74 vật phẩm gốc và toàn bộ biến thể màu theo Middle-earth (Rohirric, Noldorin, Silvan, Dúnedain, Lothlórien, Dwarven, Istari, Winterforged); 11 dòng hero hắc ám/quỷ vốn không thể đạt tới (DarkKnight, DeathKnight, Scourge, Tyrant, Overlord, BlackRegent, Unchained, Demon, InfernalLord, InfernalPrince, Balrog) chuyển thành quái ở các dungeon (Mount Doom, Gorgoroth...), save cũ tự đổi sang Knight/Necromancer; viết lại giải thích chỉ số (Constitution/Dexterity/Intelligence/Defense/Magic Defense) theo công thức thật; Cerebrum → Palantír of Minas Ithil. **Ascension không còn reset**: Doctrine đã mở từ level 50 nên thăng hoa ở level 90 chỉ đánh dấu một lần, giữ nguyên cấp/class/đồ; Paragon tiếp theo chỉ qua Intercession. Phí respec Doctrine (50 gems) giữ nguyên.
- **Rework 0.8b**: bỏ hẳn Paragon (không còn rank, không còn bonus sát thương/giảm sát thương/doctrine) và bỏ Intercession khỏi cửa hàng; Intercession còn trong kho được hoàn 2.500 gems mỗi cái khi tải save. Ascension (x1.5 chỉ số gốc, một lần ở level 90, không reset) được giữ lại.
- **Rework 0.8c**: bỏ hẳn Ascension (không còn nút Ascend, không còn ×1.5 chỉ số gốc, giới hạn potion về mức thường). Save cũ: hero đang ascended được gỡ cờ ascended, giữ nguyên số potion đã uống (không mất điểm). Đo thực tế trước khi bỏ: ascension chỉ cho +2–4% chỉ số chính và +15–24% HP ở level 90.
- **Rework 0.8d**: Intercession dùng lại với vai trò mới: mỗi hero dùng một lần, tăng 20% HP, Constitution, Dexterity, Intelligence (tính trên tổng chỉ số) và hiện viền vàng cam ở portrait/danh sách. Trở lại bán trong cửa hàng gem (2.500). Ascension và Paragon vẫn đã bị bỏ.
- **Rework 0.8e**: Intercession chỉ cộng 20% trên phần chỉ số của chính hero (gốc class, tăng theo level, potion, trait) cho HP/Con/Dex/Int; không cộng trên đồ và doctrine. Hero full đồ chỉ tăng khoảng 1.5–4% chỉ số chính và 6–9% HP.
- **Rework 0.8f**: không còn dòng class nào gắn với chủng tộc (quán rượu tung chủng tộc và class độc lập, Footman có thể là Dwarf, Elf, Hobbit...). Chủng tộc: thêm Human thường (không bonus) và High Human (thay Human cũ, giữ bonus +1 Con/Int/Dex, +0.1/level, hero Human cũ trong save thành High Human). Tỉ lệ quán rượu: Human 30%, High Human 15%, Elf 20%, Dwarf 20%, Hobbit 15%.
- **Rework 0.8g**: đổi tên class không còn ngụ ý chủng tộc: Elven Loremaster → Grand Loremaster, Silvan/Galadhrim → Woodland/Wood Marshal, Sage of Lórien → Woodland Sage, Lady of the Wood → Keeper of the Wood, Maia of Light → Bearer of Light, Istar of the West → Herald of the West, Burrow Scout → Tunnel Scout, Shadow of the Shire → Silent Shadow, Dúnadan Pathfinder → Master Pathfinder, Heir of Isildur → Lord of the Rangers, King Under the Mountain → Hammer King, High King of Gondor → High King, Iron Hills Warden/Defender → Iron Warden/Defender; mô tả dòng Burglar, Istari, Dwarf, Gondor cũng bỏ chữ Shire/Durin/Men. Tên theo địa danh hoặc văn hóa (Rohan, Gondor, Mirkwood, Dol Amroth) giữ nguyên.
- **Rework 0.8h**: viết lại mô tả chủng tộc cho rõ bonus cộng theo từng level, không chỉ lúc đầu (ví dụ Dwarf: +3 Con ở level 1, +0.3 Con mỗi level, tổng +29 Con ở level 90). Đã đo lại bằng hero thật ở level 90: khớp từng con số.
- **Rework 0.8i**: tăng chỉ số mỗi level theo kiểu Warcraft III: cả ba thuộc tính cùng tăng theo level (phần lẻ làm tròn xuống). Chỉ số chính vẫn +1/level; chỉ số phụ lấy tỉ lệ từ WC3 (Mountain King 3:1.5:1.5, Paladin/Death Knight 2.7:1.5:1.8, Blood Mage 3:2:1, Lich 3.4:2:1): kiếm Dex 0.55 + Int 0.6, gậy Con 0.6 + Dex 0.3, cung Con 0.6 + Int 0.6, dao Dex 0.6 + Con 0.4 + Int 0.5 (tổng sát thương vật lý của dao không đổi).
- **Rework 0.8j**: bỏ Hobbit (hero Hobbit trong save tự chuyển chủng tộc theo vũ khí). Chủng tộc đổi thành năng khiếu theo dòng vũ khí, nhân hệ số tăng chỉ số mỗi level: High Human ×1.15 mọi dòng (kiếm/dao/cung/gậy); Elf ×1.3 dao/cung/gậy, ×0.85 kiếm; Dwarf ×1.3 kiếm/cung, ×1.0 dao, ×0.85 gậy; Human thường ×1.0. Không còn bonus cố định lúc đầu. Tỉ lệ quán rượu: Human 30%, High Human 20%, Elf 25%, Dwarf 25%.
- **Rework 0.8l**: rà soát sprite theo lore, bổ sung bằng CSS tint: Bane of the Nine (Nazgûl) đổi sang đen xám; Orcrist/Glamdring/Sting-bearer đổi sang xanh bạc (lưỡi kiếm Elf); Shadow-bane xám xanh; dòng bão (Stormcrow → Storm of Manwë) xám xanh mây, tách khỏi dòng băng; Rivendell Healer, Keeper of the Three, Lore-smith, Rune-master đổi màu theo Elf/Dwarf; Lord of Carn Dûm tách màu khỏi Gothmog.
- **Rework 0.8m**: sửa lỗi mất sprite trong hộp chọn class khi chuyển class (ví dụ Guard lv30 → Hammerer, Knight lv30 → Tower Guard): hàm `pic()` không hiểu khóa ảnh có tint `~r..s..b..`. Giờ tách khóa và áp cùng bộ lọc màu như danh sách hero.
- **Rework 0.8n**: sửa khung giao diện mobile: trang không còn cuộn như một tài liệu (dễ bị kéo xuống nền đen / rubber-band). Khung cao đúng 100dvh, thanh trên và thanh tab đứng yên, chỉ vùng nội dung (#view) cuộn và không lan cuộn ra ngoài; vị trí cuộn vẫn được giữ khi làm mới giao diện. Chế độ desktop không đổi.
- **Rework 0.8o**: Eye of the Abyss rơi thêm từ Watcher in the Water (Umbar) với 1,5% mỗi con (trọng số 15/1000), ngoài sự kiện Kraken và quà ngẫu nhiên.
- **Rework 0.8p**: bỏ hẳn 3 Veil Core (Eregion/Noldorin/Silvan): Veil, Bulwark và Vestment chỉ cần 4 Strand tương ứng. Core cũ trong save bị loại khi tải (đã thử).
- **Rework 0.5 - về nguyên gốc 11 dungeon + 8 raid**: bỏ phần mở rộng (11 dungeon + 4 raid thêm), còn 11 dungeon, 8 raid thường và 4 raid cuối (Sammath Naur, Lonely Mountain, Barad-dûr, Vaults of Angband). Save cũ tự dọn vật phẩm/khu vực đã bỏ (code mở rộng vẫn còn trong `infinity/expansion.py`, bật bằng `RW_EXPANSION=1`).
- **Lore Middle-earth giai đoạn 1-2**: 11 dungeon (Mirkwood, Harad, Dead Marshes, Osgiliath, Umbar, Caradhras, Moria, Fangorn, Gorgoroth, Minas Morgul, Mount Doom), 12 raid, 122 quái/boss, 17 thư cốt truyện, vật phẩm duy nhất và từ ngữ (`infinity/lore_world.py`).
- **Đội hình test**: nhập code `squad` (đồ trung kỳ) hoặc `squadmax` (đồ tốt nhất) ở mục Redeem code để có 8 hero: 4 tộc, các line class mới, tanker, cung thủ, 2 pháp sư và 1 triệu hồi thú, level 90%.
- **Rework 0.4 - cơ chế Warcraft III**: Str(Con) +2 HP/điểm và hồi máu 0.04/điểm mỗi lượt; Agi(Dex) +0.1 giáp/điểm và tốc độ đánh = xác suất đánh thêm 1 lượt (0.25%/Dex, tối đa 40%, chỉ mạo hiểm giả); Int giữ hồi mana. Trait hiếm mở cho mọi tộc, random hoàn toàn. Tộc chỉ cho điểm thuộc tính khởi đầu + mỗi cấp.
- **Triệu hồi thú**: các skill Despair triệu hồi ngay khi trúng (không còn xác): Hound of Huan, Beorn's Bear, Great Eagle, Mearas Steed, Huorn. Pet đổi tên theo lore, Darkness -> Shadow.
- **Tộc Middle-earth (Rework 0.3):** mỗi hero có 1 tộc cố định thay cho trait chính. Chỉ số cộng kiểu hero Warcraft III: điểm khởi đầu + điểm cộng mỗi level (ngoài +1 chỉ số chính của class). Man (+1 Con/Int/Dex, +0,1 mỗi level; crit +20%, hồi máu +20%), Elf (+1 Dex +2 Int, +0,15 Dex/Int mỗi level; ít trượt, +2 mana/lượt), Dwarf (+3 Con, +0,3 Con mỗi level; giảm sát thương, 10% phản đòn), Hobbit (+2 Dex +1 Int, +0,2 Dex +0,1 Int mỗi level; né +8%, kháng trạng thái 10%). Trait hiếm vẫn đổi được bằng Evo23 (không chọn được trait mà tộc đã có); các bình Evo01/Evo12/Evo34 đã bỏ. Cursed/Nocturnal/Blessed/Troll Blood/Dragon Blood/Intimidating đổi tên theo lore (Ringbearer's Burden, Starlit, Phial of Galadriel, Kingsfoil, Mithril Weave, Strider's Presence). Save cũ tự được gán tộc theo trait cũ/loại vũ khí (hero Ent của bản trước chuyển thành Dwarf).
- **Class theo lore:** tuyến Death Knight và Demon/Balrog đóng với hero mới (hero đang ở đó vẫn chơi tiếp); nhiều class đổi tên theo lore; thêm 2 tuyến mới: Dwarven Mountain King (từ Guard: Storm Bolt (xác suất choáng), Thunder Clap, Avatar) và Steward of Gondor (từ Knight: Banner of Gondor, Shield of Gondor, Return of the King). Dữ liệu ở `infinity/lore.py`.
- Save cũ: các vùng mới tự mở theo tiến độ đã có (ví dụ đã qua phòng 100 Sha'huri Dunes thì The Glass Flats mở ngay).
- Sinh dữ liệu: `infinity/expansion.py` (gọi từ `rework_data.py`).

## Thay đổi so với bản Infinity

- **Level và class:** class max level nhân đôi (10, 20, … 90), đổi class mỗi 10 level; mỗi level +1 chỉ số chính (kiếm Con, gậy Int, cung và dao Dex). Exp mỗi level chỉ còn khoảng 30% đường cong cũ (`0,15 × exp cũ(level/2)`, tối thiểu 5), để cả tier (gấp đôi số level) vẫn lên class nhanh hơn bản gốc — class mới mang kỹ năng mới nên cần đến sớm.
- **Doctrine:** mở khi hero chuyển lên tier 6 (sau mốc level 50; level về 1), hoặc đã Ascend. Cứ 15 level tính từ lúc mở được +1 điểm, **cộng dồn qua các tier**: chuyển tier chỉ đưa level về 1, điểm đã có được giữ lại (tier 6 level 60 = 4 điểm; tier 7 level 1 vẫn 4 điểm, level 15 = 5 điểm). Hero đã Ascend được tính thêm 300 level của tier 6–9.
- **Thứ tự dungeon gốc** (các vùng mới chen vào giữa, xem trên): Elderwood, Sha'huri Dunes, Ashen Field, Gilded Capital, Drowned Port, Shattered Peaks, Hollow Deep, Quaking Grove, Burning Plains, Shifting City, Molten Valley. Second Ascent (raid) vẫn mở dungeon sau Hollow Deep.
- **Raid** ở đúng dungeon của chính nó như bản gốc: Slime Court (Elderwood 150), Empty Pyramid (Sha'huri Dunes 150), Restless Catacombs (Ashen Field 150), Last Coronation (Gilded Capital 150), Titan Foundry (Shattered Peaks 150), Second Ascent (Hollow Deep 100), Endless Portal (Hollow Deep 220), Cleansing Flagship (Burning Plains 180); Deep Core, Waking Planet, Kaunis Reborn mở từ Molten Valley (100); Tower Vaults mở khi clear Deep Core.
- **Cân bằng:** quái của mọi dungeon và raid giữ chỉ số gốc ×1,5 (HP, sát thương, bẫy); exp nhận từ quái giữ như gốc. Trang bị được nhân theo mức hero mạnh hơn ở mỗi tier. Có thể đổi hệ số ở `MF_K` trong `infinity/rework_data.py`.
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
