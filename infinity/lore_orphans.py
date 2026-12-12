"""Hero lines that do not belong in Middle-earth's free peoples (dark knights, demons, balrogs) become monsters.
The enemy copies the stat block of a regular enemy of its dungeon (so progression stays balanced) and takes the hero's sprite."""
import copy
ORPH = {
 'DarkKnight': ('TheGoldenCity', 'ImperialGuard', 'Black Knight of Dol Guldur', 1.0,
   "A knight of the old Númenórean houses who bowed to the Dark Lord. He wears black plate and answers to no one but the Necromancer."),
 'DeathKnight': ('EternalBattlefield', 'UndeadWarlord', 'Wight-knight of Carn Dûm', 1.2,
   "A wight-knight raised in the barrows of Carn Dûm and bound to the Witch-king's will. It strikes without pause and without mercy."),
 'Scourge': ('BarrenWastelands', 'CelestialLancer', 'Scourge of Angmar', 0.9,
   "A captain of Angmar who earned his name burning the villages of the North. His blows break shields and doors alike."),
 'Overlord': ('BarrenWastelands', 'CelestialLancer', 'Lieutenant of Barad-dûr', 1.15,
   "A ruthless, cunning lieutenant of the Dark Lord, who commands whole armies from behind the Black Gate."),
 'BlackRegent': ('BarrenWastelands', 'CelestialLancer', 'Lord of Carn Dûm', 1.3,
   "A high Black Númenórean who rules the North for the Dark Lord and has turned his realm into a war machine."),
 'Tyrant': ('LostLands', 'Berserker', 'Warlord of Rhûn', 1.0,
   "A warlord of Rhûn who rules his tribes by terror and marches wherever the Dark Lord points."),
 'Demon': ('LostLands', 'StoneShaman', 'Demon of Angband', 1.0,
   "A lesser spirit of Angband, bound into flesh by the old Enemy. It has forgotten everything but hunger and malice."),
 'InfernalLord': ('LostLands', 'Terrorsaurus', 'Balrog Captain', 1.0,
   "A captain among the lesser kin of the Balrogs, risen through cruelty in the fire-pits of Angband."),
 'InfernalPrince': ('LostLands', 'Terrorsaurus', 'Balrog Prince', 1.2,
   "A prince among the fire-spirits of Morgoth, tempered by countless battles. It drives lesser demons with a whip of flame."),
 'Balrog': ('LostLands', 'Terrorsaurus', 'Balrog of Morgoth', 1.4,
   "A spirit of fire and shadow, wreathed in flame and wielding whip and sword. Only the strongest fellowship will face it and live."),
 'Unchained': ('HiddenCityOfLarox', 'WizardOfLarox', 'Fire-wraith of Thangorodrim', 1.0,
   "A wizard who reached for the old fire of Melkor and was consumed by it. Only a fire-wraith remains, bound to Thangorodrim."),
}
def apply(d):
    S = d['strings']; E = {e['id']: e for e in d['enemies']}; A = {a['id']: a for a in d['adventurers']}
    areas = {a['id']: a for a in d['areas']}; made = {}
    for cls, (area, base, name, k, desc) in ORPH.items():
        if cls not in A or base not in E: continue
        e = copy.deepcopy(E[base]); eid = cls + 'Foe'
        e['id'] = eid; e['name'] = name; e['desc'] = desc; e['image'] = A[cls]['image'].split('~')[0]
        for f in ('hp', 'minDamage', 'maxDamage', 'exp'):
            if f in e: e[f] = round(e[f] * k)
        slug = ''.join('_' + c.lower() if c.isupper() else c for c in cls).lstrip('_')
        e['nameKey'] = f'enemy_{slug}_foe_name'; e['descKey'] = f'enemy_{slug}_foe_description'
        S[e['nameKey']] = name; S[e['descKey']] = desc
        d['enemies'].append(e); made.setdefault((area, base), []).append(eid)
    for (area, base), ids in made.items():
        a = areas[area]; cyc = len(ids) + 2; i = 0
        for t in a['enemyTables']:
            for row in t.get('rows', []):
                for j, en in enumerate(row['enemies']):
                    if en == base:
                        s = i % cyc; i += 1
                        if 1 <= s <= len(ids): row['enemies'][j] = ids[s - 1]
        a['enemyPool'] = a['enemyPool'] + [x for x in ids if x not in a['enemyPool']]
    for cls in ORPH:
        if cls in A: d['adventurers'].remove(A[cls])
    # renames of lines that kept their original generic names
    R = {'HeavenlyCantor': 'Singer of the Ainur', 'Eidolon': 'Voice of the Music', 'Fury': 'Silvan Hunter-captain', 'Hailstorm': 'Arrow-storm of Lórien',
         'Tempest': 'Galadhrim Marshal', 'Hurricane': 'Warden of the Golden Wood', 'Sureshot': 'Silvan Sharpshooter'}
    A = {a['id']: a for a in d['adventurers']}
    for k, nm in R.items():
        if k in A:
            A[k]['name'] = nm
            if A[k].get('nameKey'): S[A[k]['nameKey']] = nm
    return f'{len(made and ORPH)} hero lines moved to monsters, {sum(len(v) for v in made.values())} enemies added'
