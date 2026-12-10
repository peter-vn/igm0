"""IGM Rework expansion (data side): 11 new dungeons and 4 new raids, all built from the game's own monsters, art and items.

* Nine "crossing" dungeons sit between two regions of the original route. Their monsters are recoloured kin of both
  neighbours, scaled half-way between them (median hp / damage / exp of each neighbour), so every crossing is a real
  step between the two regions. Elderwood -> Witherbloom Hollow -> Sha'huri Dunes -> ... The route stays linear: a
  region now opens its crossing, and the crossing opens the next region.
* Two epilogue dungeons after The Deep Core (The Sunless Rift, The Hollow Crown), then the finale raid The Mirror Throne
  (an epic raid: conquered once, nothing endless).
* Three side raids hang on crossings (Rotroot Heart, Drowned Vault, Fallen Observatory).
* Every new zone has two new materials and a gear set crafted from them (recoloured copies of the gear of the region
  ahead, a little weaker, so they bridge the gap). Raid bosses drop one unique each.
Art: areas reuse an original background with a CSS filter (D.rw.art), monsters and items reuse sprites with a
"~r<hue>s<sat>b<bright>" tint key (hue-rotate, saturate, brightness)."""
import copy, json, math, re, statistics

snake = lambda x: re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', x).lower()

# ---------------------------------------------------------------- zones
# id, name, A (region before), B (region after), adjective for monsters, id suffix, unit tint, art (image, hue, sat, bright),
# darkness, gear word, item tint, materials [(id, name, sprite, price, desc)], search events, texts
Z = [
 dict(id="WitherbloomHollow", name="Witherbloom Hollow", A="EnchantedForest", B="TheDesert", adj="Withered", sfx="Wth",
      ut=(35, 125, 95), art=("enchanted_forest", 40, 150, 92), dark=0, word="Witherbark", it=(35, 140, 100),
      mats=[("Witherbark", "Witherbark", "wood", 2, "Bark from the dying edge of Elderwood. Light, dry and strangely tough."),
            ("RotgoldResin", "Rotgold Resin", "living_sap", 9, "Golden resin that oozes from the withered trees. It hardens like amber.")],
      search=[("item2", 15), ("item1", 60), ("heal", 85), ("status", 120, "POISON", 3), ("trap", 155, "dexterity", 12, 15, False), ("nothing", 1000)],
      tx=dict(enter="Where Elderwood meets the sand, the trees have given up. Leaves crunch like paper, and something still moves between the trunks.",
              room=["Hollow trunks creak in a wind you cannot feel.", "A ring of dead mushrooms glows faintly orange.", "Sand has crept in between the roots here."],
              encounter=["Something lurches out of the dry undergrowth!", "The withered thicket is not as empty as it looked!", "Eyes shine between the bare branches!"],
              f1="A spring of clear water still runs under the dead roots. The party drinks and recovers.",
              f2="A puff of rotten spores bursts from a fallen log!", f3="A thorn snare snaps shut around the party!")),
 dict(id="GlassFlats", name="The Glass Flats", A="TheDesert", B="EternalBattlefield", adj="Glassbound", sfx="Gls",
      ut=(180, 110, 100), art=("the_desert", 175, 110, 80), dark=15, word="Glasswrought", it=(185, 130, 105),
      mats=[("Fulgurite", "Fulgurite", "quartz", 12, "Glass tubes left in the sand where lightning struck. Sharp as a blade."),
            ("Moonsand", "Moonsand", "metamorphic_sand", 30, "Pale sand that keeps the moonlight it soaked up.")],
      search=[("item2", 12), ("item1", 50), ("status", 90, "BLEED", 3), ("trap", 125, "dexterity", 18, 35, False), ("mana", 145), ("nothing", 1000)],
      tx=dict(enter="Past the dunes the desert turns to glass. Old battles burned it smooth, and at night it shines like a frozen sea.",
              room=["Your boots crack the thin glass crust.", "The moon is reflected a thousand times around you.", "A half-melted shield sticks out of the glass."],
              encounter=["Shapes slide across the glass towards you!", "The glass rings - something is coming!", "Figures rise from the shining flats!"],
              f1="A cool oasis hides between two glass dunes. The party rests.",
              f2="A gust of glass shards cuts through the party!", f3="The glass crust gives way over a pit of spikes!",
              f4="The flats catch the starlight and fill the party's minds with calm.")),
 dict(id="PilgrimsRoad", name="The Pilgrims' Road", A="EternalBattlefield", B="TheGoldenCity", adj="Duskbound", sfx="Dsk",
      ut=(-55, 120, 95), art=("eternal_battlefield", -40, 130, 105, "sepia(.55) hue-rotate(-25deg) saturate(170%) brightness(95%)"), dark=10, word="Duskforged", it=(-50, 140, 105),
      mats=[("GraveGold", "Grave Gold", "gold_scraps", 20, "Coins and rings left on the road for the dead. Nobody dares to spend them."),
            ("PilgrimCloth", "Pilgrim Cloth", "silk_fabric", 40, "Faded robes of pilgrims who never reached the Capital.")],
      search=[("item2", 12), ("item1", 50), ("heal", 75), ("status", 100, "TERRIFY", 2), ("trap", 130, "intelligence", 20, 40, True), ("buff", 145, "INSPIRE", 3), ("nothing", 1000)],
      tx=dict(enter="The old road from the Ashen Field to the Gilded Capital. Pilgrims walked it for centuries. Some of them still do.",
              room=["Milestones count down the leagues to the Capital.", "Candles burn at a roadside shrine, though nobody lit them.", "Wagon wheels lie half-buried in ash."],
              encounter=["A procession steps out of the dusk!", "The pilgrims turn their hollow eyes on you!", "Something blocks the road ahead!"],
              f1="An old shrine still blesses those who kneel. The party is healed.",
              f2="A wailing chorus rises from the road!", f3="A cursed waystone flares up!",
              f4="The party sings an old pilgrims' hymn and marches on with new heart.")),
 dict(id="Undercroft", name="The Undercroft", A="TheGoldenCity", B="BlackwaterPort", adj="Mire", sfx="Mir",
      ut=(95, 90, 85), art=("the_golden_city", 95, 80, 65), dark=35, word="Verdigris", it=(95, 110, 95),
      mats=[("Verdigris", "Verdigris", "copper_ore", 25, "Green crust scraped from the Capital's old sewer pipes."),
            ("SewerPearl", "Sewer Pearl", "pearl", 60, "A pearl that grew in the dark under the Capital. Nobody asks how.")],
      search=[("item2", 15), ("item1", 60), ("status", 95, "POISON", 4), ("trap", 125, "constitution", 25, 60, False), ("trap", 155, "dexterity", 25, 55, False), ("heal", 170), ("nothing", 1000)],
      tx=dict(enter="Under the Gilded Capital runs a maze of sewers and vaults. Its water finds its way down to the Drowned Port, and so does everything that lives in it.",
              room=["Black water drips from the vaulted ceiling.", "A rusted gate hangs open. Its lock was broken from the inside.", "Gold coins glint in the sludge."],
              encounter=["Something wades through the sludge towards you!", "Shapes drop from the pipes above!", "The water stirs!"],
              f1="A clean cistern, sealed for centuries. The party drinks and recovers.",
              f2="Foul fumes rise from the sewer!", f3="The old vault ceiling starts to collapse!", f4="A flood gate bursts open!")),
 dict(id="RimeFjord", name="The Rime Fjord", A="BlackwaterPort", B="FrostbitePeaks", adj="Rimebound", sfx="Rim",
      ut=(170, 60, 120), art=("blackwater_port", 150, 60, 115), dark=10, word="Rimeforged", it=(175, 80, 125),
      mats=[("Rimewood", "Rimewood", "ghostwood_stump", 45, "Driftwood frozen so long it rings like metal."),
            ("BrineIce", "Brine Ice", "frost_crystal", 110, "Sea ice that never melts, full of trapped salt and old light.")],
      search=[("item2", 12), ("item1", 55), ("status", 85, "FROZEN", 2), ("trap", 120, "constitution", 35, 75, False), ("heal", 140), ("nothing", 1000)],
      tx=dict(enter="North of the Drowned Port the sea freezes into a fjord of black ice. Wrecks stand in it like gravestones, on the way to the Shattered Peaks.",
              room=["A frozen ship leans against the cliffs.", "Your breath turns to ice on your collar.", "Something huge moves under the ice."],
              encounter=["Figures break out of the ice!", "The frozen crew wakes up!", "Shapes come down from the cliffs!"],
              f1="A fisherman's hut with a fire still going. The party warms up.",
              f2="A freezing spray washes over the party!", f3="The ice cracks under the party!")),
 dict(id="EmberfrostChasm", name="The Emberfrost Chasm", A="FrostbitePeaks", B="ObsidianMines", adj="Emberfrost", sfx="Emb",
      ut=(-150, 140, 95), art=("frostbite_peaks", -160, 140, 85), dark=25, word="Emberfrost", it=(-145, 150, 100),
      mats=[("EmberfrostOre", "Emberfrost Ore", "frostmetal_ore", 90, "Ore that is ice-cold on one side and burning on the other."),
            ("SmolderingIce", "Smoldering Ice", "permafrost_core", 220, "Ice that burns. It melts only in fire.")],
      search=[("item2", 12), ("item1", 55), ("status", 85, "ABLAZE", 3), ("trap", 120, "dexterity", 40, 90, False), ("buff", 140, "REGENERATION", 4), ("nothing", 1000)],
      tx=dict(enter="Deep under the Shattered Peaks, fire rises from below and meets the ice. The chasm leads down towards the Hollow Deep.",
              room=["Steam hisses from cracks in the ice.", "Red light glows under a frozen waterfall.", "The walls drip and freeze again."],
              encounter=["Something climbs out of the steam!", "The chasm echoes with heavy steps!", "Eyes burn in the ice!"],
              f1="A warm pool in the ice heals the party.",
              f2="A fire vent opens under the party!", f3="Burning icicles fall from above!", f4="The party rests by a hot spring and feels its wounds close.")),
 dict(id="CinderThicket", name="The Cinder Thicket", A="TheSouthernGrove", B="BarrenWastelands", adj="Cinder", sfx="Cnd",
      ut=(-75, 130, 95), art=("the_southern_grove", -85, 130, 90), dark=0, word="Cinderwood", it=(-80, 150, 100),
      mats=[("Charwood", "Charwood", "elysian_wood", 160, "Grove wood that burned for a year and did not turn to ash."),
            ("EmberMoss", "Ember Moss", "living_vine", 380, "Moss that glows like coals and keeps growing in the fire.")],
      search=[("item2", 12), ("item1", 55), ("status", 85, "ABLAZE", 3), ("trap", 115, "dexterity", 50, 90, False), ("trap", 135, "intelligence", 45, 95, True), ("heal", 150), ("nothing", 1000)],
      tx=dict(enter="The Quaking Grove burns at its southern edge. The fire never stops, and the forest never dies. Beyond the smoke lie the Burning Plains.",
              room=["Flames run along the branches without eating them.", "Hot ash falls like snow.", "The ground glows under your feet."],
              encounter=["Something charges through the flames!", "The burning trees come alive!", "Shapes step out of the smoke!"],
              f1="Warm rain falls through the smoke and washes the party's wounds.",
              f2="The thicket bursts into flame!", f3="Burning roots twist around the party's feet!", f4="A spirit flame flares up!")),
 dict(id="StarfallCrater", name="Starfall Crater", A="BarrenWastelands", B="HiddenCityOfLarox", adj="Starfallen", sfx="Str",
      ut=(205, 120, 95), art=("barren_wastelands", 200, 120, 80), dark=20, word="Starforged", it=(210, 140, 105),
      mats=[("Starglass", "Starglass", "glass", 300, "Glass made where a star struck the plains. It hums at night."),
            ("MeteoricIron", "Meteoric Iron", "orichalcum_scraps", 700, "Iron from the sky, heavy and cold.")],
      search=[("item2", 12), ("item1", 50), ("trap", 90, "intelligence", 50, 110, True), ("status", 115, "STUN", 1), ("mana", 135), ("nothing", 1000)],
      tx=dict(enter="Something fell from the sky beyond the Burning Plains and left a crater a mile wide. The Shifting City watches it from the far rim.",
              room=["Shards of star-glass crunch under your feet.", "The air smells of lightning.", "Strange lights float above the crater floor."],
              encounter=["Something descends from the glowing sky!", "The crater floor splits open!", "Lights gather into a shape!"],
              f1="A pool of starlight closes the party's wounds.",
              f2="A shockwave rolls across the crater!", f3="A falling star streaks down at the party!", f4="The crater hums, and the party's minds clear.")),
 dict(id="MirrorQuarter", name="The Mirror Quarter", A="HiddenCityOfLarox", B="LostLands", adj="Mirrored", sfx="Mrr",
      ut=(125, 110, 105), art=("hidden_city_of_larox", 120, 110, 100), dark=0, word="Mirrorglass", it=(130, 130, 110),
      mats=[("MirrorShard", "Mirror Shard", "unstable_gem", 500, "A shard of the Mirror Quarter. Your reflection in it moves a little late."),
            ("Quicksilver", "Quicksilver", "white_slime", 1100, "Liquid metal that runs uphill when no one looks.")],
      search=[("item2", 12), ("item1", 50), ("status", 85, "DELIRIUM", 3), ("trap", 120, "intelligence", 55, 120, True), ("heal", 140), ("nothing", 1000)],
      tx=dict(enter="The last quarter of the Shifting City is made of mirrors. Every street shows a different way out. One of them leads to the Molten Valley.",
              room=["Your reflection waves at you. You did not wave.", "The street folds back on itself.", "A hundred doors, all of them the same."],
              encounter=["Your reflections step out of the mirrors!", "Something moves behind the glass!", "The mirrors crack and something comes through!"],
              f1="A quiet courtyard without mirrors. The party rests.",
              f2="The mirrors spin and the party loses its way!", f3="A mirror explodes!")),
 dict(id="SunlessRift", name="The Sunless Rift", A="LostLands", B=None, adj="Riftborn", sfx="Rft", epi=1,
      ut=(215, 90, 80), art=("lost_lands", 210, 90, 60), dark=60, word="Riftforged", it=(220, 110, 90),
      mats=[("RiftOre", "Rift Ore", "obsidian_chunk", 1500, "Black ore from below the Deep Core. It drinks the light."),
            ("SunlessPearl", "Sunless Pearl", "shadow_gem", 4000, "A pearl that formed where no sun ever shone.")],
      search=[("item2", 10), ("item1", 45), ("status", 80, "CURSE", 3), ("trap", 110, "constitution", 60, 150, False), ("trap", 140, "dexterity", 60, 150, False), ("heal", 155), ("nothing", 1000)],
      tx=dict(enter="Below the Deep Core the world splits open. No sun has ever reached the Sunless Rift, and the things down here do not miss it.",
              room=["The dark here is thick enough to touch.", "Your torch shrinks to a spark.", "Far below, something breathes."],
              encounter=["The dark moves!", "Riftborn crawl up from below!", "Something heavy drops from the dark!"],
              f1="A forgotten campfire. Someone was here before you. The party rests.",
              f2="Whispers from the rift curse the party!", f3="The ledge starts to break!", f4="A wall of the rift caves in!")),
 dict(id="HollowCrown", name="The Hollow Crown", A="SunlessRift", B=None, adj="Crownsworn", sfx="Crn", epi=2,
      ut=(-20, 150, 100), art=("imperial_rescue", -15, 150, 90), dark=20, word="Crownforged", it=(-10, 160, 110),
      mats=[("CrownGold", "Crown Gold", "gold_ingot", 3000, "Gold from the Hollow King's treasury. It is cold to the touch."),
            ("KingsbloodRuby", "Kingsblood Ruby", "ruby", 8000, "A ruby as dark as old blood. It beats, slowly.")],
      search=[("item2", 10), ("item1", 45), ("status", 80, "TERRIFY", 2), ("trap", 110, "intelligence", 70, 170, True), ("buff", 130, "INSPIRE", 3), ("heal", 150), ("nothing", 1000)],
      tx=dict(enter="At the bottom of the rift stands a palace no map shows: the court of the Hollow King. His fallen adventurers still guard it.",
              room=["Banners of a forgotten kingdom hang in rags.", "An empty throne in every hall.", "The court sings a hymn to a king who is not there."],
              encounter=["The court's guards draw their weapons!", "Fallen adventurers bar the way!", "The Hollow King's knights attack!"],
              f1="A royal bath, still warm. The party is healed.",
              f2="The court's silence fills the party with dread!", f3="A royal ward flares up!", f4="The party raises an old banner and fights on with new heart.")),
]
ZD = {z['id']: z for z in Z}
ORDER = ["EnchantedForest", "WitherbloomHollow", "TheDesert", "GlassFlats", "EternalBattlefield", "PilgrimsRoad", "TheGoldenCity",
         "Undercroft", "BlackwaterPort", "RimeFjord", "FrostbitePeaks", "EmberfrostChasm", "ObsidianMines", "TheSouthernGrove",
         "CinderThicket", "BarrenWastelands", "StarfallCrater", "HiddenCityOfLarox", "MirrorQuarter", "LostLands", "SunlessRift", "HollowCrown"]
RAID_ORDER = ["TheSlimePond", "RotrootHeart", "DivineArcheology", "AncientGraveDigging", "ImperialRescue", "DrownedVault", "TheCultistRebels",
              "TheDreadfulAscent", "TheLostExpedition", "CelestialMothership", "FallenObservatory", "SleepingPlanet", "Kaunis", "TheTower",
              "TheDireDescent", "MirrorThrone"]
# slot of each area on the old 1..11 scale (crossings sit half-way); epilogue continues past 11
SLOT = {a: i + 1 for i, a in enumerate(["EnchantedForest", "TheDesert", "EternalBattlefield", "TheGoldenCity", "BlackwaterPort",
                                         "FrostbitePeaks", "ObsidianMines", "TheSouthernGrove", "BarrenWastelands", "HiddenCityOfLarox", "LostLands"])}
for z in Z:
    SLOT[z['id']] = 11 + z['epi'] if z.get('epi') else SLOT[z['A']] + .5
EPI_K = {1: 1.35, 2: 1.75}      # epilogue monsters: x the Molten Valley typical stats
ENC = {"TheDesert": 1.11, "TheGoldenCity": 1.25, "BlackwaterPort": 1.53, "FrostbitePeaks": 2.03, "TheSouthernGrove": 1.5,
       "BarrenWastelands": 1.25, "HiddenCityOfLarox": 1.38, "LostLands": 2.12}          # ENCOUNTER_SCALE of the game code
EXPK = {"TheGoldenCity": 1.05, "BlackwaterPort": 1.05, "FrostbitePeaks": .85, "ObsidianMines": 1.15, "TheSouthernGrove": 1.05,
        "BarrenWastelands": .85, "HiddenCityOfLarox": 1.1, "LostLands": 1.05}           # EXP_K of the game code


def apply(d, rank_old, rework):
    E = {e['id']: e for e in d['enemies']}
    I = {i['id']: i for i in d['items']}
    AR = {a['id']: a for a in d['areas']}
    S = d['strings']
    mf, df, ef = rework['mf'], rework['df'], rework['ef']
    MFK = mf.get('EnchantedForest', 1.5)

    def rows_of(a):
        t = [t for t in AR[a]['enemyTables'] if t.get('rows')]
        return t[-1]['rows'] if t else []

    def pool_of(a):
        return sorted({e for r in rows_of(a) for e in r['enemies'] if e in E})

    def med(a, f):
        return statistics.median(f(E[e]) for e in pool_of(a))
    H = lambda a: med(a, lambda e: e['hp'])
    Dm = lambda a: med(a, lambda e: (e['minDamage'] + e['maxDamage']) / 2)
    X = lambda a: med(a, lambda e: e['exp'])

    new_en = {}

    def tint(img, t):
        return f"{img.split('~')[0]}~r{t[0]}s{t[1]}b{t[2]}"

    def variant(eid, z, fh, fd, fx, name=None, image=None, nid=None, drop=None, boss=False):
        b = E[eid]
        vid = nid or (eid + z['sfx'])
        if vid in new_en: return vid
        v = copy.deepcopy(b)
        for k in ('dropsConditional', 'dropsRaw', 'eventDrops', 'rarity'): v.pop(k, None)
        v['id'] = vid
        v['name'] = name or f"{z['adj']} {b['name']}"
        v['nameKey'] = ''; v['descKey'] = ''
        v['image'] = image if image else tint(b['image'], z['ut'])
        if image and '~' not in image: v['image'] = tint(image, z['ut'])
        v['hp'] = max(1, int(round(b['hp'] * fh)))
        v['minDamage'] = max(1, int(round(b['minDamage'] * fd)))
        v['maxDamage'] = max(v['minDamage'], int(round(b['maxDamage'] * fd)))
        v['exp'] = max(1, int(round(b['exp'] * fx)))
        m1 = drop or z['mats'][0][0]
        drops = list(v.get('drops', []))
        mi = next((k for k, x in enumerate(drops) if I.get(x['item'], {}).get('type') == 'material'), None)
        if mi is None: drops.append({"item": m1, "stack": 1, "weight": 300})
        else: drops.insert(mi, {"item": m1, "stack": 1, "weight": max(200, drops[mi]['weight'])})
        if boss: drops.append({"item": z['mats'][1][0], "stack": 2, "weight": 400})
        v['drops'] = drops
        v['desc'] = (b.get('desc') or '').rstrip()
        v['desc'] = f"{v['desc']} The ones in {z['name']} have changed." if not name else v['desc']
        new_en[vid] = v
        return vid

    ORIG = list(SLOT)[:11]
    def home(e, pref=()):
        for a in list(pref) + ORIG:
            if e in pool_of(a): return a
        return None
    TZ = {}
    for z in Z:
        if z.get('epi'):
            k = EPI_K[z['epi']]; TZ[z['id']] = (H("LostLands") * k, Dm("LostLands") * k, X("LostLands") * k)
        else:
            A, B = z['A'], z['B']
            TZ[z['id']] = (math.sqrt(H(A) * H(B)), math.sqrt(Dm(A) * Dm(B)), math.sqrt(X(A) * X(B)))
    def zvar(z, e, pref=()):
        h = home(e, pref) or (z.get('B') or 'LostLands')
        t = TZ[z['id']]
        return variant(e, z, t[0] / H(h), t[1] / Dm(h), t[2] / X(h))

    # ------------------------------------------------------------ materials
    new_items = []
    for z in Z:
        sk = 'dungeon_name_' + snake(z['id'])
        for (mid, nm, img, price, desc) in z['mats']:
            new_items.append({"id": mid, "name": nm, "type": "material", "nameKey": "", "descKey": "", "image": tint(img, z['it']),
                              "price": price, "sources": [sk], "desc": desc})
    for it in new_items: I[it['id']] = it

    # ------------------------------------------------------------ dungeons
    new_areas = []
    ext = []
    for z in Z:
        zid = z['id']
        if not z.get('epi'):
            A, B = z['A'], z['B']
            rA, rB = rows_of(A), rows_of(B)
            vA = lambda e: zvar(z, e, (A,))
            vB = lambda e: zvar(z, e, (B,))
            rows = []
            for k, row in enumerate(rA):
                if k % 3 == 1 and rB:
                    rb = rB[min(len(rB) - 1, int(k / len(rA) * len(rB)))]
                    rows.append({"upTo": row['upTo'], "enemies": [vB(e) for e in rb['enemies'] if e in E]})
                else:
                    rows.append({"upTo": row['upTo'], "enemies": [vA(e) for e in row['enemies'] if e in E]})
            mid = len(rows) // 2
            rows[mid] = {"upTo": rows[mid]['upTo'], "enemies": [vB(e) for e in rB[-1]['enemies'] if e in E]}
            gate = AR[A].get('encounterGate') or 450.0
            enc = round(math.sqrt(ENC.get(A, 1) * ENC.get(B, 1)), 3)
            expk = round(math.sqrt(EXPK.get(A, 1) * EXPK.get(B, 1)), 3)
        else:
            k = EPI_K[z['epi']]
            T = (H("LostLands") * k, Dm("LostLands") * k, X("LostLands") * k)
            src = ["LostLands", "ObsidianMines"] if z['epi'] == 1 else ["HiddenCityOfLarox", "BarrenWastelands"]
            f = {s_: (T[0] / H(s_), T[1] / Dm(s_), T[2] / X(s_)) for s_ in src}
            r0, r1 = rows_of(src[0]), rows_of(src[1])
            rows = []
            for kk, row in enumerate(r0):
                if kk % 3 == 1:
                    rb = r1[min(len(r1) - 1, int(kk / len(r0) * len(r1)))]
                    rows.append({"upTo": row['upTo'], "enemies": [variant(e, z, *f[src[1]]) for e in rb['enemies'] if e in E]})
                else:
                    rows.append({"upTo": row['upTo'], "enemies": [variant(e, z, *f[src[0]]) for e in row['enemies'] if e in E]})
            if z['epi'] == 2:   # the Hollow King's fallen adventurers: hero sprites on court monsters
                gk = f[src[0]]
                fallen = [("ImperialGuard", "FallenTemplar", "Fallen Templar", "unit_templar"),
                          ("ImperialMage", "FallenWarlock", "Fallen Archmage", "unit_red_archmage"),
                          ("ArcaneAssassin", "FallenNightblade", "Fallen Nightblade", "unit_night_blade"),
                          ("ImperialGuard", "FallenJusticiar", "Fallen Justiciar", "unit_justiciar")]
                gc = (T[0] / H("TheGoldenCity"), T[1] / Dm("TheGoldenCity"), T[2] / X("TheGoldenCity"))
                fids = [variant(b, z, *gc, name=n, image=im, nid=i) for (b, i, n, im) in fallen]
                for i in fids: new_en[i]['desc'] = "An adventurer who swore an oath to the Hollow King and never came back from the rift."
                for kk in range(len(rows)):
                    if kk % 4 == 3:
                        n = len(rows[kk]['enemies']) or 1
                        rows[kk] = {"upTo": rows[kk]['upTo'], "enemies": [fids[(kk + j) % 4] for j in range(n)]}
            gate = AR[src[0]].get('encounterGate') or 450.0
            enc = ENC.get(src[0], 1); expk = EXPK.get(src[0], 1)
        rows = [r for r in rows if r['enemies']]
        st = []
        m1, m2 = z['mats'][0][0], z['mats'][1][0]
        for ev in z['search']:
            op, up = ev[0], float(ev[1])
            if op == 'item1': a = {"op": "ground_item", "item": m1, "n": 2}
            elif op == 'item2': a = {"op": "ground_item", "item": m2, "n": 1}
            elif op == 'heal': a = {"op": "heal_full_party"}
            elif op == 'mana': a = {"op": "mana_full_party", "msg": f"log_{snake(zid)}_finding_4"}
            elif op == 'status': a = {"op": "status_party", "type": ev[2], "turns": ev[3], "prob": 0.85, "msg": f"log_{snake(zid)}_finding_2"}
            elif op == 'buff': a = {"op": "status_party", "type": ev[2], "turns": ev[3], "prob": 1.0, "good": 1, "msg": f"log_{snake(zid)}_finding_4"}
            elif op == 'trap':
                nth = sum(1 for x in st if x['action']['op'] == 'trap')
                a = {"op": "trap", "stat": ev[2], "difficulty": ev[3], "damage": ev[4], "magic": ev[5],
                     "msg": f"log_{snake(zid)}_finding_{3 if nth == 0 else 4}"}
            else: a = {"op": "nothing"}
            st.append({"upTo": up, "chance": 0.05, "action": a})
        pool = sorted({e for r in rows for e in r['enemies']})
        area = {"id": zid, "name": z['name'], "kind": "dungeon", "areaType": 0, "darkness": z['dark'], "nameKey": 'dungeon_name_' + snake(zid),
                "adventurersNumber": None, "enemyTables": [{"emptyAbove": gate, "var": "r1"}, {"var": "r1", "rows": rows}],
                "encounterGate": gate, "searchTable": st, "unlocks": [], "enemyPool": pool, "merchantRegular": [], "merchantSpecial": []}
        new_areas.append(area); AR[zid] = area
        S['dungeon_name_' + snake(zid)] = z['name']
        p = 'log_' + snake(zid)
        S[p + '_enter'] = z['tx']['enter']
        for i, t in enumerate(z['tx']['room']): S[f"{p}_room_{i + 1}"] = t
        for i, t in enumerate(z['tx']['encounter']): S[f"{p}_encounter_{i + 1}"] = t
        for k2 in ('f1', 'f2', 'f3', 'f4'):
            if k2 in z['tx']: S[f"{p}_finding_{k2[1]}"] = z['tx'][k2]
        ext.append({"id": zid, "kind": "dungeon", "enc": enc, "expk": expk})
        mf[zid] = df[zid] = MFK; ef[zid] = 1.0

    # ------------------------------------------------------------ gear sets
    EQ = ('weapon', 'armor', 'accessory')
    MAIN = ('constitution', 'dexterity', 'intelligence')
    SCALE = ('constitution', 'dexterity', 'intelligence', 'maxHp', 'defense', 'magicDefense')
    def mainv(it):
        st = it.get('stats') or {}
        return max([st.get(k, 0) for k in MAIN if isinstance(st.get(k), (int, float))] + [st.get('maxHp', 0) / 8])
    recipe_of = {r['result']: r for r in d['recipes']}
    def pool_rank(lo, hi):
        return [it for it in d['items'] if it['type'] in EQ and it.get('stats') and it['id'] in recipe_of and not it.get('notSellable')
                and not it.get('uniqueOrigin') and '~' not in it['image'] and rank_old(it['id']) is not None and lo <= rank_old(it['id']) <= hi]
    def pick_set(items):
        out = []
        for kind in ('sword', 'staff', 'bow', 'dagger'):
            c = [i for i in items if i['type'] == 'weapon' and i.get('weaponKind') == kind]
            if c: out.append(max(c, key=mainv))
        for kind in ('heavy', 'medium', 'light'):
            c = [i for i in items if i['type'] == 'armor' and i.get('armorKind') == kind]
            if c: out.append(max(c, key=mainv))
        acc = [i for i in items if i['type'] == 'accessory']
        for k in ('constitution', 'dexterity', 'intelligence', 'maxHp'):
            c = [i for i in acc if isinstance((i.get('stats') or {}).get(k), (int, float)) and i not in out]
            if c: out.append(max(c, key=lambda i: i['stats'][k]))
        return out
    def common_mat(area):
        cnt = {}
        for e in pool_of(area):
            for x in E[e].get('drops', []):
                if I.get(x['item'], {}).get('type') == 'material': cnt[x['item']] = cnt.get(x['item'], 0) + x['weight']
        return max(cnt, key=cnt.get)
    IMG_OVR = {("PilgrimsRoad", "dagger"): ("throwing_knives", "Throwing Knives"), ("RimeFjord", "sword"): ("throwing_axe", "Throwing Axe")}
    gear_of = {}
    for z in Z:
        zid = z['id']
        if not z.get('epi'):
            j = SLOT[z['B']]; base = pick_set(pool_rank(j, j)); g = .9; amat = common_mat(z['A']); qty = (30, 6, 20)
        else:
            base = pick_set(pool_rank(10, 11)); g = 1.3 if z['epi'] == 1 else 1.65
            amat = common_mat("LostLands") if z['epi'] == 1 else ZD['SunlessRift']['mats'][0][0]; qty = (60, 10, 35) if z['epi'] == 1 else (70, 14, 40)
        made = []
        for b in base:
            noun = b['name'].split(' ')[-1] if ' ' in b['name'] else b['name']
            kind = b.get('weaponKind') or b.get('armorKind') or 'acc'
            ov = IMG_OVR.get((zid, kind))
            it = copy.deepcopy(b)
            it['id'] = z['word'].replace(' ', '') + b['id']
            it['name'] = f"{z['word']} {ov[1] if ov else noun}"
            it['nameKey'] = ''; it['descKey'] = ''; it.pop('idEffect', None)
            it['image'] = ov[0] if ov else tint(b['image'], z['it'])
            it['price'] = int(round(b['price'] * g))
            it['sources'] = []
            for k in SCALE:
                v = it['stats'].get(k)
                if isinstance(v, (int, float)) and not isinstance(v, bool) and v: it['stats'][k] = max(1, int(round(v * g)))
            it['desc'] = f"Made from the materials of {z['name']}. " + (b.get('desc') or '')
            m1, m2 = z['mats'][0][0], z['mats'][1][0]
            sc = 1.0 if b['type'] == 'weapon' else 1.15 if b['type'] == 'armor' else .7
            ing = [{"item": m1, "n": max(4, int(qty[0] * sc))}, {"item": m2, "n": max(2, int(qty[1] * sc))}, {"item": amat, "n": max(4, int(qty[2] * sc))}]
            d['recipes'].append({"result": it['id'], "ingredients": ing})
            made.append(it); I[it['id']] = it
        new_items.extend(made); gear_of[zid] = made

    # ------------------------------------------------------------ raids
    def zt(zid):    # typical hp, damage, exp of a zone's monsters (after variants)
        es = [new_en[e] for e in AR[zid]['enemyPool'] if e in new_en] or [E[e] for e in AR[zid]['enemyPool']]
        return (statistics.median(e['hp'] for e in es), statistics.median((e['minDamage'] + e['maxDamage']) / 2 for e in es),
                statistics.median(e['exp'] for e in es))
    def boss(tpl, z, nid, name, image, hpk, dmk, xk, desc, unique=None):
        th, td, tx = zt(z['id'])
        b = E[tpl]
        vid = variant(tpl, z, th * hpk / b['hp'], td * dmk / ((b['minDamage'] + b['maxDamage']) / 2), tx * xk / max(1, b['exp']),
                      name=name, image=image, nid=nid, boss=True)
        v = new_en[vid]; v['desc'] = desc
        v['drops'] = [x for x in v['drops'] if x['item'] not in ('SkeletonKey', 'SerpentStaff', 'Evo12Vial', 'HeartOfDarkness', 'DivineZygote')]
        if unique: v['drops'].append({"item": unique, "stack": 1, "weight": 150})
        return vid
    def raid_unique(uid, name, tpl, image, stats, desc, price):
        b = I[tpl]; it = copy.deepcopy(b)
        it.update({"id": uid, "name": name, "nameKey": "", "descKey": "", "image": image, "price": price, "sources": [],
                   "notSellable": True, "stats": stats, "desc": desc}); it.pop('idEffect', None); it.pop('uniqueOrigin', None)
        new_items.append(it); I[uid] = it
        return uid
    best = lambda zid, kind: max((g for g in gear_of[zid] if (g.get('weaponKind') or g.get('armorKind') or g['type']) == kind), key=mainv)

    W = ZD['WitherbloomHollow']; U = ZD['Undercroft']; SF = ZD['StarfallCrater']; HC = ZD['HollowCrown']
    acc_w = max((g for g in gear_of['WitherbloomHollow'] if g['type'] == 'accessory'), key=mainv)
    mv = int(mainv(acc_w) * .7)
    raid_unique("RotrootCirclet", "Rotroot Circlet", acc_w['id'], tint("archaic_amulet", (60, 160, 105)),
                {"constitution": mv, "dexterity": mv, "intelligence": mv, "onSelfHit": {"type": "REGENERATION", "turns": 1, "prob": 1.0}},
                "Woven from the heart-root of the Rotroot Matriarch. It still tries to heal whoever wears it.", 2500)
    sw = best('Undercroft', 'sword')
    raid_unique("DrownedCutlass", "Drowned Captain's Cutlass", sw['id'], tint("abyssal_cutlass", (150, 70, 120)),
                {"constitution": int(sw['stats'].get('constitution', 40) * 1.2), "dexterity": int(sw['stats'].get('dexterity', 10) * 1.2),
                 "lifesteal": 15, "onTargetHit": {"type": "BLEED", "turns": 2, "prob": 0.25}},
                "Captain Morrow's blade. Salt water still drips from it, and every wound it makes bleeds.", 9000)
    stf = best('StarfallCrater', 'staff')
    raid_unique("StarfallStaff", "Starfall Staff", stf['id'], tint("serpent_staff", (200, 150, 110)),
                {"intelligence": int(stf['stats'].get('intelligence', 90) * 1.2), "criticalChance": 0.1,
                 "onTargetHit": {"type": "ABLAZE", "turns": 2, "prob": 0.2}},
                "The Seraph's staff, topped with a sliver of the fallen star.", 40000)
    acc_c = max((g for g in gear_of['HollowCrown'] if g['type'] == 'accessory'), key=mainv)
    mc = int(mainv(acc_c) * .8)
    raid_unique("CrownOfReflections", "Crown of Reflections", acc_c['id'], tint("slime_kings_crown", (180, 60, 130)),
                {"constitution": mc, "dexterity": mc, "intelligence": mc, "immunityToStatus": 0.5, "counterattack": 0.2},
                "The Hollow King's crown. In its mirror-gold you see every adventurer who wore it before you.", 150000)

    raids = {}
    def mkraid(rid, name, parent, prog, size, art, z, last, roll, enc, texts, boss_id, ach, areaType=1, dark=None, complete=None):
        pool = sorted({e for r in roll.values() for e in r})
        area = {"id": rid, "name": name, "kind": "raid", "areaType": areaType, "darkness": dark or 0, "nameKey": 'raid_name_' + snake(rid),
                "adventurersNumber": size, "enemyTables": [], "encounterGate": None, "searchTable": [], "unlocks": [], "enemyPool": pool,
                "merchantRegular": [], "merchantSpecial": []}
        new_areas.append(area); AR[rid] = area
        AR[parent]['unlocks'].append({"area": rid, "progress": prog})
        S['raid_name_' + snake(rid)] = name
        p = 'log_' + snake(rid)
        S[p + '_enter'] = texts['enter']
        for k, t in texts['room'].items(): S[f"{p}_room_{k}"] = t
        for k, t in texts['enc'].items(): S[f"{p}_encounter_{k}"] = t
        raids[rid] = {"last": last, "completeAt": complete or last, "sigLast": True, "roll": {str(k): v for k, v in roll.items()},
                      "enc": {str(k): v for k, v in enc.items()}, "boss": boss_id, "ach": ach, "dark": dark}
        ext.append({"id": rid, "kind": "raid", "art": art})
        k = {"RotrootHeart": 1.55}.get(rid, 1.3 if areaType == 1 else 1.0)
        mf[rid] = df[rid] = round(MFK * k, 3); ef[rid] = 1.0

    # Rotroot Heart (Witherbloom Hollow, room 120): 5 heroes
    v = lambda e: e + W['sfx']
    bR = boss("ForestSpirit", W, "RotrootMatriarch", "Rotroot Matriarch", "unit_forest_spirit", 13, 4.5, 14,
              "The oldest spirit of Elderwood, rotted from the root up. Her grief is what withers the forest.", "RotrootCirclet")
    for e in ['Wolf', 'Boar', 'Treant', 'Centaur', 'Ent']: zvar(W, e, ('EnchantedForest',))
    mkraid("RotrootHeart", "The Rotroot Heart", "WitherbloomHollow", 120, 5, ("the_slime_pond", 60, 150, 80), W, 9,
           {2: [v('Wolf'), v('Wolf'), v('Wolf')], 3: [v('Boar'), v('Treant'), v('Boar')], 4: [v('Centaur'), v('Wolf'), v('Centaur'), v('Wolf')],
            6: [v('Ent'), v('Treant'), v('Ent')], 8: [v('Ent'), bR, v('Ent')]}, {2: 1, 3: 2, 4: 3, 6: 4, 8: 5},
           dict(enter="Under Witherbloom Hollow lies the root of the rot: a hollow where Elderwood's oldest spirit sleeps and dreams of dying.",
                room={1: "Roots as thick as towers twist down into the dark.", 5: "The air is sweet with rot. Flowers bloom and die as you pass.",
                      7: "A heartbeat shakes the ground. Something enormous is awake.", 9: "The Matriarch is gone. For the first time in years, the roots are quiet."},
                enc={1: "A pack of withered wolves guards the root!", 2: "The rotted beasts charge!", 3: "Centaurs gallop out of the roots!",
                     4: "The ents tear themselves out of the ground!", 5: "The Rotroot Matriarch rises from the heart of the hollow!"}),
           bR, "ROTROOT")
    # The Drowned Vault (Undercroft, room 120): 8 heroes
    m = lambda e: e + U['sfx']
    for e in ['ImperialGuard', 'Deckhand', 'Pirate', 'Mimic', 'PirateLieutenant', 'MysteriousTentacle', 'ImperialMage']: zvar(U, e, ('BlackwaterPort', 'TheGoldenCity'))
    bD = boss("EmperorClovisXXVIII", U, "CaptainMorrow", "Captain Morrow, the Drowned", "unit_pirate_captain", 14, 2.6, 30,
              "The Capital's treasurer sailed off with half the Imperial vault and sank in the harbour. He never stopped counting his gold.", "DrownedCutlass")
    mkraid("DrownedVault", "The Drowned Vault", "Undercroft", 120, 8, ("imperial_rescue", 150, 70, 70), U, 12,
           {2: [m('Mimic'), m('Mimic'), m('Mimic')], 3: [m('ImperialGuard'), m('Deckhand'), m('ImperialGuard'), m('Deckhand')],
            5: [m('Pirate'), m('PirateLieutenant'), m('Pirate'), m('PirateLieutenant'), m('Pirate')],
            7: [m('MysteriousTentacle'), m('ImperialMage'), m('MysteriousTentacle')],
            9: [m('PirateLieutenant'), m('ImperialGuard'), m('PirateLieutenant'), m('ImperialGuard'), m('ImperialMage')],
            11: [m('MysteriousTentacle'), bD, m('MysteriousTentacle')]}, {2: 1, 3: 2, 5: 3, 7: 4, 9: 5, 11: 6},
           dict(enter="The lowest vault of the Undercroft flooded long ago. The Capital's lost treasure is down there, and so is the man who stole it.",
                room={1: "The water rises to your knees, then to your waist.", 4: "Chests line the walls. Some of them have teeth.",
                      6: "A ship's figurehead blocks the tunnel, carved like an Imperial eagle.", 8: "Gold coins cover the floor, sticky with salt.",
                      10: "A voice counts, slowly, in the dark: '...nine hundred thousand and one...'", 12: "The vault is silent. Captain Morrow has finally finished counting."},
                enc={1: "The treasure chests snap open!", 2: "The vault's last guards wade in!", 3: "The drowned crew attacks!",
                     4: "Tentacles burst out of the water!", 5: "Morrow's officers block the way!", 6: "Captain Morrow rises from his gold!"}),
           bD, "DROWNED_VAULT", dark=40)
    # The Fallen Observatory (Starfall Crater, room 120): 8 heroes
    s = lambda e: e + SF['sfx']
    for e in ['Oculus', 'CelestialLancer', 'WizardOfLarox', 'Iconoclast', 'MagicArmor', 'ArchmageOfLarox']: zvar(SF, e, ('BarrenWastelands', 'HiddenCityOfLarox'))
    bS = boss("HeraldKali", SF, "StarfallenSeraph", "The Starfallen Seraph", "unit_angel_of_war", 9, 2.2, 30,
              "It fell with the star and built an observatory on the impact site to watch for its way home.", "StarfallStaff")
    mkraid("FallenObservatory", "The Fallen Observatory", "StarfallCrater", 120, 8, ("celestial_mothership", 200, 120, 85), SF, 14,
           {2: [s('Oculus'), s('Oculus')], 3: [s('Iconoclast'), s('MagicArmor'), s('Iconoclast')], 5: [s('CelestialLancer'), s('WizardOfLarox'), s('CelestialLancer')],
            7: [s('MagicArmor'), s('ArchmageOfLarox'), s('MagicArmor'), s('Oculus')], 9: [s('CelestialLancer'), s('CelestialLancer'), s('WizardOfLarox'), s('WizardOfLarox')],
            11: [s('ArchmageOfLarox'), s('Oculus'), s('ArchmageOfLarox')], 13: [s('Oculus'), bS, s('Oculus')]},
           {2: 1, 3: 2, 5: 3, 7: 4, 9: 5, 11: 6, 13: 7},
           dict(enter="In the middle of Starfall Crater stands an observatory built of star-glass. Its telescope points at an empty patch of sky.",
                room={1: "The doors open by themselves.", 4: "Star charts cover every wall, all of them wrong.", 6: "A great lens focuses moonlight into a burning point.",
                      8: "The stairs spiral up into the telescope.", 10: "Through the telescope you see a star that is not there.", 12: "Wings of light fill the dome.",
                      14: "The telescope turns away from the sky. The Seraph has found its way home."},
                enc={1: "The observatory's eyes open!", 2: "Animated armor guards the halls!", 3: "Lancers and wizards attack together!",
                     4: "The archmage's guard steps forward!", 5: "The observatory's garrison charges!", 6: "Two archmages channel the star!",
                     7: "The Starfallen Seraph descends from the telescope!"}),
           bS, "STARFALL")
    # The Mirror Throne (Hollow Crown, room 100): finale, 14 heroes, epic raid (conquered once)
    mr = []
    for tpl, nid, name, img, hk, dk in [("PrimordialTitan", "MirroredTitan", "Mirrored Titan", "unit_primordial_titan", 4, 1.3),
                                        ("LegateHadrian", "MirroredLegate", "Mirrored Legate", "unit_legate_hadrian", 3.5, 1.3),
                                        ("KabarTheRotten", "MirroredLich", "Mirrored Ka'Bar", "unit_kabar_the_rotten", 3, 1.3),
                                        ("HeraldKali", "MirroredHerald", "Mirrored Herald", "unit_herald_kali", 3, 1.3),
                                        ("Phoenix", "MirroredPhoenix", "Mirrored Phoenix", "unit_phoenix", 3.5, 1.3)]:
        mr.append(boss(tpl, HC, nid, name, img, hk, dk, 12, f"A reflection of a foe your guild defeated long ago, called back by the Hollow King's mirror."))
    bK = boss("TheAncient", HC, "HollowKing", "The Hollow King", "unit_black_regent", 7, 1.6, 60,
              "Once the greatest adventurer of the old guild. He went down the rift to save his companions and became its king instead.", "CrownOfReflections")
    fl = ["FallenTemplar", "FallenWarlock", "FallenNightblade", "FallenJusticiar"]
    mkraid("MirrorThrone", "The Mirror Throne", "HollowCrown", 100, 14, ("the_tower", 180, 60, 85), HC, 20,
           {2: fl, 4: fl + fl[:2], 5: [mr[0]], 7: fl[1:] + fl, 8: [mr[1]], 10: [mr[2], mr[3]], 12: fl + fl, 13: [mr[4]],
            15: [mr[0], mr[1]], 17: fl + [mr[3]] + fl, 19: [mr[2], bK, mr[3]]},
           {2: 1, 4: 2, 5: 3, 7: 4, 8: 5, 10: 6, 12: 7, 13: 8, 15: 9, 17: 10, 19: 11},
           dict(enter="Behind the Hollow Crown's last door is a hall of mirrors and a single throne. Every foe your guild ever beat is waiting in the glass.",
                room={1: "Mirrors line the hall from floor to ceiling.", 3: "In the glass you see your guild, younger, fighting its first battles.",
                      6: "A reflection of the Forged Titan's foundry burns in the mirrors.", 9: "The mirrors show the Cleansing Flagship falling from the sky.",
                      11: "The hall grows colder. The reflections stop moving with you.", 14: "The Phoenix's fire runs along the frames.",
                      16: "The throne is close now. It is made of broken mirrors.", 18: "The Hollow King opens his eyes.",
                      20: "The mirrors shatter. In the silence, the Hollow King thanks you, and is gone."},
                enc={1: "The fallen adventurers step out of the glass!", 2: "More of the king's oathsworn attack!", 3: "The Mirrored Titan breaks out of its frame!",
                     4: "The court guard charges!", 5: "The Mirrored Legate takes aim!", 6: "Ka'Bar and the Herald rise from the mirrors!",
                     7: "The whole court of the fallen attacks!", 8: "The Mirrored Phoenix bursts into flame!", 9: "The Titan and the Legate attack together!",
                     10: "The Herald leads the last of the fallen!", 11: "The Hollow King rises from the Mirror Throne!"}),
           bK, "THE_HOLLOW_KING", areaType=2, dark=30)

    # ------------------------------------------------------------ the route: linear unlock chain
    for z in Z:
        if z.get('epi'): continue
        A, B = AR[z['A']], z['B']
        prog = None
        for u in list(A['unlocks']):
            if u['area'] == B: prog = u['progress']; A['unlocks'].remove(u)
        if prog is None:        # Hollow Deep -> Quaking Grove goes through The Second Ascent: not a crossing
            raise SystemExit('no link ' + z['A'] + ' -> ' + B)
        A['unlocks'].insert(0, {"area": z['id'], "progress": prog})
        AR[z['id']]['unlocks'].insert(0, {"area": B, "progress": 60})
    AR['TheDireDescent']['unlocks'].append({"area": "SunlessRift", "progress": 7})
    AR['SunlessRift']['unlocks'].insert(0, {"area": "HollowCrown", "progress": 100})

    # ------------------------------------------------------------ merchants
    MT = d['merchant_tables']
    for z in Z:
        base = MT.get(z['A'] if not z.get('epi') else 'LostLands', {"regular": [], "special": []})
        MT[z['id']] = {"regular": [[z['mats'][0][0], 4, 300], [z['mats'][1][0], 1, 100]] + [list(x) for x in base.get('regular', [])[:3]],
                       "special": [[g['id'], 1, 100] for g in gear_of[z['id']]]}

    # ------------------------------------------------------------ write
    d['enemies'].extend(new_en.values())
    d['items'].extend(new_items)
    order_index = {a: i for i, a in enumerate(ORDER + RAID_ORDER)}
    d['areas'].extend(new_areas)
    art = {}
    for z in Z:
        img, h, s_, b = z['art'][:4]
        art[z['id']] = {"img": img, "f": z['art'][4] if len(z['art']) > 4 else f"hue-rotate({h}deg) saturate({s_}%) brightness({b}%)"}
    for e in ext:
        if e.get('art'):
            img, h, s_, b = e.pop('art')
            art[e['id']] = {"img": img, "f": f"hue-rotate({h}deg) saturate({s_}%) brightness({b}%)"}
    rework['ext'] = ext
    rework['_gear_rank'] = {g['id']: (SLOT[zid]) for zid, gs in gear_of.items() for g in gs}
    rework['raids2'] = raids
    rework['order'] = ORDER
    rework['raidOrder'] = RAID_ORDER
    rework['art'] = art
    return dict(enemies=len(new_en), items=len(new_items), areas=len(new_areas))
