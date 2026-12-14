#!/usr/bin/env python3
"""IGM rework: turns the merged data (merge_data.py -> data-merged.json) into the data of the reworked game.

 * class max levels x2 (a class change every 10 levels, max level 90), class HP scaled with the hero power
 * new order of the 11 dungeons (Elderwood stays first), new raid unlock schedule
 * monster HP/damage and experience factors per area for its new place (D.rework)
 * equipment stats rescaled for the new hero growth and for the new place of the dungeon that supplies its materials
Writes ../data-<sha8>.json (and deletes the old data-*.json in the repo root)."""
import json, os, glob, hashlib, statistics, collections

D = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(D, 'data-merged.json')))

# Veil Cores are gone: the Veil / Bulwark / Vestment are crafted from the four Strands alone
CORES = {'C2_ScarletCore', 'C2_AzureCore', 'C2_VerdantCore'}
d['recipes'] = [r for r in d['recipes'] if r['result'] not in CORES]
for r in d['recipes']:
    r['ingredients'] = [g for g in r['ingredients'] if g['item'] not in CORES]
d['items'] = [i for i in d['items'] if i['id'] not in CORES]

OLD = ["EnchantedForest", "TheDesert", "EternalBattlefield", "TheGoldenCity", "BlackwaterPort", "FrostbitePeaks",
       "ObsidianMines", "TheSouthernGrove", "BarrenWastelands", "HiddenCityOfLarox", "LostLands"]
NEW = list(OLD)   # dungeon order is the original one (the shuffle was dropped)
assert sorted(OLD) == sorted(NEW)
# raid -> (dungeon that opens it, room needed): every raid stays with the dungeon of its own story, as in the base game
# (the three end raids hang on The Molten Valley as in Circle 2). The Tower opens by completing The Dire Descent (game code).
RAID_NEW = {"TheSlimePond": ("EnchantedForest", 150), "ImperialRescue": ("TheGoldenCity", 150),
            "DivineArcheology": ("TheDesert", 150), "AncientGraveDigging": ("EternalBattlefield", 150),
            "TheDreadfulAscent": ("ObsidianMines", 100), "TheLostExpedition": ("ObsidianMines", 220),
            "TheCultistRebels": ("FrostbitePeaks", 150), "CelestialMothership": ("BarrenWastelands", 180),
            "TheDireDescent": ("LostLands", 100), "SleepingPlanet": ("LostLands", 100), "Kaunis": ("LostLands", 100)}
RAID_OLD_SLOT = {"TheSlimePond": 1, "DivineArcheology": 2, "AncientGraveDigging": 3, "ImperialRescue": 4,
                 "TheCultistRebels": 6, "TheDreadfulAscent": 7, "TheLostExpedition": 7, "CelestialMothership": 9,
                 "TheDireDescent": 11, "SleepingPlanet": 11, "Kaunis": 11, "TheTower": 11}
RAID_NEW_SLOT = {r: NEW.index(v[0]) + 1 for r, v in RAID_NEW.items()}
RAID_NEW_SLOT["TheTower"] = 11
# tier of a typical hero in each slot (slot 1..11), fractions are interpolated
TIER_SLOT = [1.5, 2.5, 3, 4, 4.5, 5.5, 6.5, 7.5, 8.5, 9, 9]
EXP_CUT = 0.3          # exp needed per level relative to the old curve (also in build.py)

A = {a['id']: a for a in d['adventurers']}
par = {}
for a in A.values():
    for n in a.get('nextClasses', []): par[n] = a['id']
main_of = lambda a: 'con' if a.get('weaponType') == 'type_sword' else 'int' if a.get('weaponType') == 'type_staff' else 'dex'

# ---- hero main stat at the end of each tier, old growth (+0.5 per level, 3 stats) and new growth (+1 main stat per level)
def end_stat(c, mult):
    a = A[c]; s = main_of(a)
    def start(x):
        p = par.get(x); bs = int(A[x].get(s, 0))
        if not p: return bs
        pg = A[par[p]]['maxLevel'] * mult if par.get(p) else 1
        gr = max(0, A[p]['maxLevel'] * mult - pg)
        return max(bs, start(p) + (int(gr * .5 + 1e-9) if mult == 1 else gr))
    pg = A[par[c]]['maxLevel'] * mult if par.get(c) else 1
    gr = max(0, a['maxLevel'] * mult - pg)
    return start(c) + (int(gr * .5 + 1e-9) if mult == 1 else gr)
byT = collections.defaultdict(lambda: ([], []))
for c, a in A.items():
    if a.get('tier') is None: continue
    byT[a['tier']][0].append(end_stat(c, 1)); byT[a['tier']][1].append(end_stat(c, 2))
C_OLD = [statistics.mean(byT[t][0]) for t in range(1, 10)]
C_NEW = [statistics.mean(byT[t][1]) for t in range(1, 10)]
def interp(arr, t):
    t = max(1, min(9, t)); i = int(t); f = t - i
    return arr[i - 1] if i >= 9 else arr[i - 1] * (1 - f) + arr[i] * f
ratio_t = lambda t: interp(C_NEW, t) / interp(C_OLD, t)

# ---- equipment rank: slot of the dungeon (or raid) that supplies its materials, in the old and the new order
I = {i['id']: i for i in d['items']}
E = {e['id']: e for e in d['enemies']}
nk = {a['nameKey']: a['id'] for a in d['areas']}
rec = collections.defaultdict(list)
for r in d['recipes']: rec[r['result']].append(r)
drop_areas = collections.defaultdict(set)
for a in d['areas']:
    for p in a.get('enemyPool', []):
        for x in E.get(p, {}).get('drops', []): drop_areas[x['item']].add(a['id'])
def make_rank(slot):
    memo = {}
    def rank(i, seen=()):
        if i in memo: return memo[i]
        it = I.get(i)
        if it is None or i in seen: return None
        c = [slot[nk[s]] for s in it.get('sources', []) if nk.get(s) in slot]
        c += [slot[a] for a in drop_areas.get(i, ()) if a in slot]
        best = min(c) if c else None
        for r in rec.get(i, []):
            sub = [rank(x['item'], seen + (i,)) for x in r['ingredients']]
            if sub and all(v is not None for v in sub):
                v = max(sub); best = v if best is None else min(best, v)
        uo = it.get('uniqueOrigin')
        if best is None and isinstance(uo, str): best = rank(uo, seen + (i,))
        memo[i] = best
        return best
    return rank
slot_old = {a: i + 1 for i, a in enumerate(OLD)}; slot_old.update(RAID_OLD_SLOT)
slot_new = {a: i + 1 for i, a in enumerate(NEW)}; slot_new.update(RAID_NEW_SLOT)
rank_old, rank_new = make_rank(slot_old), make_rank(slot_new)
EQ = ('weapon', 'armor', 'accessory')
def main_val(it):
    st = it.get('stats', {})
    return max(st.get('constitution', 0), st.get('intelligence', 0), st.get('dexterity', 0))
# typical weapon main stat per old slot (median, smoothed upward)
byr = collections.defaultdict(list)
for i, it in I.items():
    if it['type'] == 'weapon':
        r = rank_old(i)
        if r: byr[int(round(r))].append(main_val(it))
W = []
for s in range(1, 12):
    W.append(statistics.median(byr[s]) if byr[s] else (W[-1] if W else 3))
for s in range(1, 11): W[s] = max(W[s], W[s - 1])
W = [max(1.0, w) for w in W]
Wf = lambda s: W[int(max(1, min(11, round(s)))) - 1]

# ---- slot power
S_old = [interp(C_OLD, TIER_SLOT[s]) + W[s] for s in range(11)]
r_slot = [ratio_t(TIER_SLOT[s]) for s in range(11)]
lvl = lambda s: 5 * TIER_SLOT[s] - 2.5
need = lambda L: (3 + L ** 1.4) * 10 * L ** 1.4
MF_K = 1.5
def factors(old_slot, new_slot):
    o, j = int(old_slot) - 1, int(new_slot) - 1
    m = MF_K * S_old[j] / S_old[o]     # monsters follow the power of the slot they now stand in, x1.5 over the old game
    e = max(.3, min(3.0, need(lvl(j)) / need(lvl(o))))
    return round(m, 3), round(e, 3)

mf, df, ef = {}, {}, {}
for a in OLD:
    ef[a] = 1.0
for r, o in RAID_OLD_SLOT.items():
    ef[r] = factors(o, RAID_NEW_SLOT[r])[1]
# monsters: the dungeon standing in slot j gets the hit points and the damage that the old game's slot-j dungeons typically
# had, x1.5. hp and damage are tuned separately, so a tanky or a glassy dungeon does not break the progression.
# mf scales hp, df scales damage (min and max, traps). Typical values: KAPPA_X x the old hero power S_old of the slot.
areas0 = {a['id']: a for a in d['areas']}
def mean_stats(area):
    es = [E[p] for p in areas0[area]['enemyPool'] if p in E and not p.endswith('Blight')]
    return statistics.mean(e['hp'] for e in es), statistics.mean((e['minDamage'] + e['maxDamage']) / 2 for e in es)
KAPPA_H = statistics.median(mean_stats(a)[0] / S_old[i] for i, a in enumerate(OLD))
KAPPA_D = statistics.median(mean_stats(a)[1] / S_old[i] for i, a in enumerate(OLD))
for a in OLD:
    mf[a] = df[a] = MF_K          # original order: every dungeon's monsters are the original ones x1.5
for r in RAID_OLD_SLOT:
    mf[r] = df[r] = MF_K
# experience: a dungeon in slot j pays the same exp per kill (average of its monsters x EXP_K of the game code)
# as the dungeon that used to stand in slot j; the lower exp curve then gives the faster levelling.
EXP_K = {"TheGoldenCity": 1.05, "BlackwaterPort": 1.05, "FrostbitePeaks": .85, "ObsidianMines": 1.15, "TheSouthernGrove": 1.05,
         "BarrenWastelands": .85, "HiddenCityOfLarox": 1.1, "LostLands": 1.05}
def pay(area):
    es = [E[p]['exp'] for p in areas0[area]['enemyPool'] if not p.endswith('Blight') and p in E]
    return statistics.mean(es) * EXP_K.get(area, 1)
areas0 = {a['id']: a for a in d['areas']}
for a in NEW:
    ef[a] = 1.0

# ---- classes
for a in d['adventurers']:
    t = a.get('tier')
    if t is None: continue
    a['maxLevel'] = a['maxLevel'] * 2
    a['hp'] = int(round(a['hp'] * ratio_t(t)))

# ---- areas: unlock chains and raid schedule
areas = {a['id']: a for a in d['areas']}
for a in areas.values(): a['unlocks'] = []
for i in range(len(NEW) - 1):
    cur, nxt = NEW[i], NEW[i + 1]
    if cur == "ObsidianMines":
        areas["TheDreadfulAscent"]['unlocks'].append({"area": nxt, "progress": 13})   # the raid opens the next dungeon
    else:
        areas[cur]['unlocks'].append({"area": nxt, "progress": 80 if i == 0 else 60 if cur == "TheSouthernGrove" else 100})
for r, (dg, prog) in RAID_NEW.items():
    areas[dg]['unlocks'].append({"area": r, "progress": prog})

# ---- equipment
CHG = []
for i, it in I.items():
    if it['type'] not in EQ or not it.get('stats'): continue
    a, b = rank_old(i), rank_new(i)
    if a is None or b is None:
        mv = main_val(it)
        a = b = min(range(1, 12), key=lambda s: abs(W[s - 1] - mv)) if mv else 6
    g = max(.7, min(4.5, r_slot[int(round(b)) - 1] * Wf(b) / Wf(a)))
    st = it['stats']; old = dict(st)
    for k in ('constitution', 'intelligence', 'dexterity', 'maxHp'):
        if isinstance(st.get(k), (int, float)) and st[k]:
            st[k] = max(1, int(round(st[k] * g)))
    CHG.append((i, a, b, round(g, 2)))

d['items'] = [i for i in d['items'] if i['id'] != 'Evo34Vial']
s = d['strings']
assert s['log_the_desert_enter'].startswith('Beyond the Elderwood lie')
s['log_the_desert_enter'] = s['log_the_desert_enter'].replace('Beyond the Elderwood lie', 'Beyond the Gilded Capital lie')

# ---- reforged variants: a recoloured copy (same sprite, CSS tint) of every craftable piece, ~15% stronger.
# Recipe: the original piece + half of its biggest material pile. Image key "<sprite>~h<hue>s<sat>" is tinted in sprite().
TINTS = [("Crimson", 350, 230), ("Verdant", 105, 190), ("Azure", 195, 220), ("Violet", 255, 200),
         ("Jade", 145, 170), ("Amber", 20, 240), ("Rose", 320, 200), ("Frostbound", 175, 120)]
BOOST = 1.15
CORE = ('constitution', 'intelligence', 'dexterity', 'maxHp', 'defense', 'magicDefense')
byid = {i['id']: i for i in d['items']}
made = []
for r in list(d['recipes']):
    x = byid.get(r['result'])
    if not x or x['type'] not in EQ or not x.get('stats') or x.get('uniqueOrigin') or x.get('notSellable'): continue
    if not any(isinstance(x['stats'].get(k), (int, float)) and x['stats'][k] for k in CORE[:4]): continue
    mats = [g for g in r['ingredients'] if byid.get(g['item'], {}).get('type') == 'material']
    if not mats or any(g['item'] not in byid for g in r['ingredients']): continue
    big = max(mats, key=lambda g: g['n'])
    tint = TINTS[int(hashlib.sha256(x['id'].encode()).hexdigest(), 16) % len(TINTS)]
    y = json.loads(json.dumps(x))
    y['id'] = x['id'] + tint[0]
    y['name'] = tint[0] + ' ' + x['name']
    y['nameKey'] = ''
    y['image'] = f"{x['image']}~h{tint[1]}s{tint[2]}"
    y['price'] = int(round(x['price'] * 1.5))
    y.pop('gemPrice', None)
    for k in CORE:
        v = y['stats'].get(k)
        if isinstance(v, (int, float)) and v: y['stats'][k] = max(int(v) + 1, int(round(v * BOOST)))
    y['desc'] = (x.get('desc') or '').rstrip() + ' This reforged version is tempered and tinted ' + tint[0].lower() + ', and hits harder.'
    if byid.get(y['id']) is not None: continue
    byid[y['id']] = y; made.append(y)
    d['recipes'].append({"result": y['id'], "ingredients": [{"item": x['id'], "n": 1}, {"item": big['item'], "n": max(2, -(-big['n'] // 2))}]})
d['items'].extend(made)
print('reforged variants', len(made))
d['rework'] = {"mf": mf, "df": df, "ef": ef, "order": NEW, "raids": {r: list(v) for r, v in RAID_NEW.items()}}
# The expansion (11 extra dungeons, 4 extra raids) was dropped: the game is back to the original 11 dungeons and 8 raids
# (+ the 3 end raids and The Tower). expansion.py stays in the repo, switch it on with RW_EXPANSION=1.
if os.environ.get('RW_EXPANSION'):
    import expansion
    print('expansion', expansion.apply(d, rank_old, d['rework']))
else:
    d['rework']['_gear_rank'] = {}
import lore
print('lore', lore.apply(d))
import wc3
print('wc3', wc3.apply(d))
_GR = d['rework'].pop('_gear_rank')
raw = json.dumps(d, separators=(',', ':')).encode()
name = 'data-' + hashlib.sha256(raw).hexdigest()[:8] + '.json'
root = os.path.join(D, '..')
for f in glob.glob(os.path.join(root, 'data-*.json')): os.remove(f)
open(os.path.join(root, name), 'wb').write(raw)
print(name)
print('C_OLD', [round(x, 1) for x in C_OLD]); print('C_NEW', [round(x, 1) for x in C_NEW])
print('W', W); print('r_slot', [round(x, 2) for x in r_slot])
for a in NEW: print(f'{a:20} old {slot_old[a]:2} new {slot_new[a]:2} mf {mf[a]:5} df {df[a]:5} ef {ef[a]:5}')
for r in RAID_OLD_SLOT: print(f'{r:20} old {RAID_OLD_SLOT[r]:2} new {RAID_NEW_SLOT[r]:2} mf {mf[r]:5} df {df[r]:5} ef {ef[r]:5}')
print('items scaled', len(CHG), 'median g', statistics.median(x[3] for x in CHG))

if os.environ.get('RW_DUMP'):
    # dungeon-only ranks (raid rewards left out) for the balance simulation
    ro = make_rank({a: i + 1 for i, a in enumerate(OLD)}); rn = make_rank({a: i + 1 for i, a in enumerate(NEW)})
    json.dump({i: rn(i) for i in I}, open(os.environ['RW_DUMP'] + '/ranks_new.json', 'w'))
    json.dump({i: ro(i) for i in I}, open(os.environ['RW_DUMP'] + '/ranks_old.json', 'w'))
    rx = {i: ro(i) for i in I}; rx.update(_GR)
    json.dump(rx, open(os.environ['RW_DUMP'] + '/ranks_x.json', 'w'))
