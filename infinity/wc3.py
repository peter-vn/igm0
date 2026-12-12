"""Rework 0.6: Warcraft III hero abilities for the class lines, WC3 auras and Bash, lore doctrines."""
import re

FAMS = {  # family -> (display, description template, values per level I..IV)
    'BASH': ('Bash', 'Basic attacks have a {v}% chance to STUN the target for 1 turn.\n\nSTUN: the unit skips its turn.', [10, 15, 20, 25]),
    'DEVOTION': ('Devotion Aura', 'While this unit is alive, every ally of the party gains +{v} Defense.', [3, 5, 8, 12]),
    'TRUESHOT': ('Trueshot Aura', 'While this unit is alive, every ally of the party gains +{v} Dexterity (more armor, crits and attack speed).', [6, 10, 16, 26]),
    'BRILLIANCE': ('Brilliance Aura', 'While this unit is alive, every ally of the party gains +{v} Mana gain per turn.', [2, 4, 6, 8]),
}
ROMAN = ['I', 'II', 'III', 'IV']

# class -> (family, level index 0..3)
ASSIGN = {}
for c, l in [('DwarfHammerer', 0), ('DwarfHammerguard', 0), ('DwarfThunderer', 1), ('DwarfIronThane', 1), ('DwarfMountainLord', 2), ('DwarfKingUnderMountain', 3)]:
    ASSIGN[c] = ('BASH', l)
for c, l in [('GondorTowerGuard', 0), ('GondorCaptainTower', 0), ('GondorWardenWhiteCity', 1), ('GondorSteward', 1), ('GondorRulingSteward', 2), ('GondorHighKing', 3)]:
    ASSIGN[c] = ('DEVOTION', l)
for c, l in [('Marksman', 0), ('Sureshot', 0), ('Fury', 0), ('Hailstorm', 1), ('Tempest', 1), ('Hurricane', 2), ('CelestialRain', 3)]:
    ASSIGN[c] = ('TRUESHOT', l)
for c, l in [('Elementalist', 0), ('ElementalAdept', 0), ('ElementalMagus', 1)]:
    ASSIGN[c] = ('BRILLIANCE', l)

ACTIVE_REN = {  # key prefix -> (old base, new base)
    'ACTIVE_HEAL': ('Heal', 'Holy Light'), 'ACTIVE_EN_GARDE': ('En Garde', 'Divine Shield'),
    'ACTIVE_BARRAGE': ('Barrage', 'Volley'), 'ACTIVE_FOCUSED_BARRAGE': ('Focused Barrage', 'Focused Volley'),
    'ACTIVE_ENERGY_BURST': ('Energy Burst', 'Arcane Bolt'), 'ACTIVE_FIRE_BURST': ('Fire Burst', 'Flame Strike'),
    'ACTIVE_MIGHTY_STRIKE': ('Mighty Strike', 'Cleave'), 'ACTIVE_CRUSHING_STRIKE': ('Crushing Strike', 'Crushing Blow'),
    'ACTIVE_TAUNT': ('Taunt', 'Challenging Shout'), 'ACTIVE_FROST_NOVA': ('Frost Nova', 'Frost Nova'),
}

DOC = {  # doctrine key -> (name, short, description)
    'DoctrineOfAffliction': ('Doctrine of Shadow', 'Lifesteal, damage in Shadow, shielding.',
        "Those who walked too close to the Shadow and came back changed. They draw strength from the fear around them, feed on the blood of their enemies and are at their fiercest where the light is thin."),
    'DoctrineOfControl': ('Doctrine of the White Council', 'Status effects and resistance to them.',
        "The Istari taught that a wise hand does not need to strike twice. Followers learn to bind, freeze and silence the foe, and to keep their own minds closed to the Enemy's whispers."),
    'DoctrineOfFortitude': ('Doctrine of Durin', 'Damage resistance, protecting allies, retaliation.',
        "The Dwarves say stone does not yield. Followers harden their bodies like the roots of the mountain, draw the enemy's blows onto themselves and give back every wound."),
    'DoctrineOfGrace': ('Doctrine of the Valar', 'Healing, protection, shielding.',
        "A light from beyond the Sea. Followers heal the wounded, shield the weary and call the fallen back to their feet."),
    'DoctrineOfIllusion': ('Doctrine of the Shire', 'Dodging, redirecting attacks, cheating.',
        "Small folk survive big wars by not being where the blow lands. Followers duck, vanish, get lucky and slip away from death at the last moment."),
    'DoctrineOfKnowledge': ('Doctrine of Lórien', 'Dynamic stat increase.',
        "The Lady's wood teaches a little of everything. Followers grow in body, mind and spirit alike and carry old treasures further."),
    'DoctrineOfRuin': ('Doctrine of the Riders', 'Damage at the expense of safety.',
        "The charge of the Rohirrim at dawn: no shield, no retreat. Followers strike faster, harder and more often, and pay for it when the enemy strikes back."),
    'DoctrineOfWar': ('Doctrine of Gondor', 'Dueling, weapon expertise.',
        "A thousand years of watching the Black Gate made the Men of Gondor masters of arms. Followers master every weapon and break the guard of any single foe."),
}
ABIL = {  # doctrine ability -> new name
    'NECROSIS_PORPHYRICA': 'Hardened Flesh', 'SERVUS_SANGUINIS': 'Thirst of the Shadow', 'SERVUS_UMBRAE': 'Shadow-walker', 'GENUS_VAMPYRI': 'Blood-drinker',
    'ARCANE_SUPPRESSION': 'Istari Dominion', 'BEAT_THE_ODDS': "Hobbit's Luck", 'TRUE_AGONY': 'Wrath of the Ward', 'EXPOSE_WEAKNESS': 'Find the Gap',
    'EXPLOIT_WEAKNESS': 'Strike the Gap', 'LIGHTNING_SPEED': 'Swift as the Mearas', 'DIVINE_INTERVENTION': 'Grace of the Valar',
    'MANIFEST_DANGER': 'Draw the Eye', 'MIRROR_OF_ANGUISH': 'Mirror of Galadriel', 'STAR_GAZE': 'Light of Eärendil', 'CHILLING_FLOW': 'Caradhras Frost',
}


def apply(d):
    S = d['strings']; A = {a['id']: a for a in d['adventurers']}
    SK = {s['key']: s for s in d['skills']}
    top = max(s.get('ordinal', 0) for s in d['skills'])
    # ---- new passive families
    n = 0
    for fam, (nm, tpl, vals) in FAMS.items():
        for i, v in enumerate(vals):
            key = f'PASSIVE_{fam}_{ROMAN[i]}'
            name = nm + ('' if i == 0 else ' ' + ROMAN[i])
            desc = tpl.format(v=v)
            nk, dk = f'passive_{fam.lower()}_{ROMAN[i].lower()}_name', f'passive_{fam.lower()}_{ROMAN[i].lower()}_description'
            S[nk] = name; S[dk] = desc
            top += 1
            d['skills'].append({'key': key, 'ordinal': top, 'nameKey': nk, 'descKey': dk, 'name': name, 'kind': 'passive', 'desc': desc}); n += 1
    for c, (fam, lv) in ASSIGN.items():
        if c in A: A[c]['passive'] = f'PASSIVE_{fam}_{ROMAN[lv]}'
    # ---- Warcraft III names for the actives
    nr = 0
    for sk in d['skills']:
        if sk['kind'] != 'active' and not sk['key'].startswith('ACTIVE'): continue
        for pre in sorted(ACTIVE_REN, key=len, reverse=True):
            if sk['key'].startswith(pre):
                old, new = ACTIVE_REN[pre]
                if sk['name'].startswith(old) and old != new:
                    sk['name'] = new + sk['name'][len(old):]
                    if sk.get('nameKey'): S[sk['nameKey']] = sk['name']
                    nr += 1
                break
    # ---- WC3 mechanics for the remaining generic actives (data-driven steps)
    SK = {s['key']: s for s in d['skills']}
    cl = SK['ACTIVE_MIGHTY_STRIKE']
    cl['steps'].append(dict(cl['steps'][0], damageAmp=0.5))  # Cleave: splash on another random enemy
    cl['desc'] = 'Strikes an enemy for 200% damage, then cleaves another random enemy for 50% damage'
    S[cl['descKey']] = cl['desc']
    for key, nm, ds in (('ACTIVE_STOMP', 'War Stomp', None),
                        ('ACTIVE_DESERT_JUDGEMENT', 'Rain of Harad', None)):
        sk = SK[key]; sk['name'] = nm
        if sk.get('nameKey'): S[sk['nameKey']] = nm
        nr += 1
    # ---- doctrines
    for k, (nm, sh, ds) in DOC.items():
        t = d['doctrines']['doctrines'][k]; t['name'], t['short'], t['desc'] = nm, sh, ds
        slug = k[len('DoctrineOf'):].lower()
        S[f'doctrine_{slug}_name'] = nm; S[f'doctrine_{slug}_description_short'] = sh; S[f'doctrine_{slug}_description'] = ds
    for k, nm in ABIL.items():
        d['doctrines']['abilities'][k]['name'] = nm
        S[f'doctrine_ability_{k.lower()}_name'] = nm
    for k, v in list(S.items()):
        if k.startswith('doctrine_ability_') and isinstance(v, str) and 'Darkness' in v: S[k] = v.replace('Darkness', 'Shadow')
    for k, v in d['doctrines']['abilities'].items():
        if 'Darkness' in v.get('desc', ''): v['desc'] = v['desc'].replace('Darkness', 'Shadow')
    import lore_final
    lf = lore_final.apply(d)
    return lf + '; ' + f'{n} aura/bash passives, {len(ASSIGN)} classes re-passived, {nr} actives renamed, {len(DOC)} doctrines'
