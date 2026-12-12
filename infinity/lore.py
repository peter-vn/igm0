"""Lore pass (Rework 0.3): Middle-earth races replace the "main trait"; rare traits get Tolkien names;
class tree is re-themed (evil lines hidden / renamed) and two new lines with Warcraft III-style skills are added.
Called from rework_data.py after expansion.apply(). Pure data: edits d in place, returns a short summary."""
import copy

# ---------------------------------------------------------------- races + trait strings
RACES = {
    'COMMON': ('Human', 'Ordinary Men: no racial bonus. Their strength comes from class, gear and training.'),
    'HUMAN': ('High Human', 'The Dúnedain, heirs of Númenor. +1 Con, Int and Dex at level 1, then +0.1 of each with every level (+9 each at level 90).'),
    'ELF': ('Elf', 'The Firstborn. +1 Dex and +2 Int at level 1, then +0.15 Dex and Int with every level (+14 Dex and +15 Int at level 90).'),
    'DWARF': ('Dwarf', 'Children of Durin. +3 Con at level 1, then +0.3 Con with every level (+29 Con at level 90).'),
    'HOBBIT': ('Hobbit', 'The Halflings. +2 Dex and +1 Int at level 1, then +0.2 Dex and +0.1 Int with every level (+19 Dex and +9 Int at level 90).'),
}
# rare-trait renames (internal keys unchanged so saves keep working) -> (name, description-suffix or None)
TRAIT_STR = {
    'cursed': ("Ringbearer's Burden", "Every turn, lose 4% max HP. Heal by 15% of damage dealt on hit. The Ring feeds on its bearer."),
    'nocturnal': ("Starlit", "Damage increased by [0.5 × Darkness]. Elbereth's children shine brightest in the dark."),
    'blessed': ("Phial of Galadriel", "Reduces darkness by 8."),
    'troll_blood': ("Kingsfoil", "Each turn, regenerates 1 hp per unit rank. Athelas, the healing herb of the kings."),
    'dragon_blood': ("Mithril Weave", "Damage reduction increased by 1 per unit rank."),
    'intimidating': ("Strider's Presence", "2x more likely to be attacked by enemies."),
}

# ---------------------------------------------------------------- class re-theme
# id -> new display name (ids are kept, so every old save and every hero keeps working)
RENAME = {
    # Rogue -> Trickster (bards) keeps names; shadow line = hobbit burglars
    'ShadowCrawler': 'Burrow Scout', 'ShadowDancer': 'Burglar', 'NightBlade': 'Master Burglar', 'NightSpecter': 'Shadow of the Shire',
    'NightTerror': 'Mirkwood Prowler', 'NightVeil': 'Veil of Lórien', 'NightLament': 'Lament of Lúthien',
    # Assassin lines -> rangers / orc-slayers
    'Assassin': 'Scout of Ithilien', 'SpireInitiate': 'Ranger Initiate', 'SpireAcolyte': 'Ranger of the North', 'SpireLeader': 'Ranger Captain',
    'SpireSage': 'Dúnadan Pathfinder', 'Whisper': 'Heir of Isildur',
    'RedStalker': 'Orc-hunter', 'MeatCarver': 'Goblin-bane', 'WoundsWeaver': 'Sting-bearer', 'HellishSculptor': 'Orcrist Wielder', 'SpiritEngraver': 'Glamdring Wielder',
    # Archer lines
    'HorseRider': 'Rohan Horseman', 'WolfRider': 'Rider of the Mark', 'WorgRider': 'Eored Rider', 'SpitfangRider': 'Marshal of the Riddermark',
    'DrakeRider': 'Eagle Rider', 'GoldenRider': 'Gwaihir\'s Herald', 'WyrmRider': 'Windlord',
    'PoisonBow': 'Mirkwood Scout', 'ToxicStalker': 'Mirkwood Warden', 'PlagueSpreader': 'Thornbow', 'Blight': 'Bane Archer',
    'Wraith': 'Shadow-bane', 'CorrosiveWraith': 'Bane of the Nine',
    'Alchemist': 'Rivendell Healer', 'ElementalAlchemist': 'Lore-smith', 'EsotericAlchemist': 'Rune-master', 'EldritchAlchemist': 'Keeper of the Three',
    # Sorcerer lines: curses become Elven enchantment, demons are gone from the tree
    'DarkSorcerer': 'Spellweaver', 'Necromancer': 'Enchanter', 'Demilich': 'Sage of Lórien', 'Lich': 'Loremaster of Imladris',
    'AncientLich': 'Elven Loremaster', 'LorfOfDecay': 'Lord of Lore', 'BlackIdol': 'Lady of the Wood',
    # Priests -> Istari
    'WhiteArchmage': 'White Wizard', 'WhiteElder': 'Grey Pilgrim', 'RadiantElder': 'Wizard of the West', 'Angel': 'Maia of Light', 'Archangel': 'Istar of the West',
    # Fire / elements
    'FireWizard': 'Flame-kindler', 'RedMage': 'Flamewright', 'RedArchmage': 'Wielder of Narya', 'RedElder': 'Anor-fire Elder', 'ScorchingElder': 'Fire of the West',
    'MeltingElder': 'Flame of Anor', 'Inferno': 'Secret Fire',
    'Cryomancer': 'Caradhras Frostcaller', 'FrostElder': 'Redhorn Elder', 'GlacialElder': 'Winter Elder', 'FrostSovereign': 'Lord of the Icy Pass',
    'Stormcaller': 'Stormcrow', 'ThunderElder': 'Thunder Elder', 'TempestElder': 'Tempest of the Misty Mountains', 'StormSovereign': 'Storm of Manwë',
    'Geomancer': 'Stone-singer', 'StoneElder': 'Stone Elder', 'MountainElder': 'Mountain Elder', 'EarthSovereign': 'Voice of Aulë',
    # Knights
    'HolyKnight': 'Knight of Dol Amroth', 'Paladin': 'Swan Knight', 'Templar': 'Knight of the White Tree', 'Inquisitor': 'Warden of Minas Tirith',
    'Justiciar': 'Captain of the Guard', 'AngelOfWar': 'Champion of the Valar',
    'IronWarden': 'Iron Hills Warden', 'IronDefender': 'Iron Hills Defender', 'Juggernaut': 'Stone-shield', 'Titan': 'Shieldwall Lord',
    'UndyingBastion': 'Bastion of Helm\'s Deep', 'EternalFortress': 'Eternal Citadel',
    'RoyalGuard': 'Guard of the Fountain Court', 'RoyalSwordsman': 'Swordsman of Gondor', 'RoyalCaptain': 'Captain of Gondor', 'KingsHand': "Steward's Hand",
    'DivineDuelist': 'Blade of Elendil', 'DivineChampion': 'Champion of Elendil',
    'Trickster': 'Wandering Minstrel',
}
LINE_DESC = {
    'burglar': "A quiet professional of the Shire: light feet, lighter fingers.",
    'ranger': "A weathered ranger who guards the borders of the free lands.",
    'rider': "A rider of the free peoples, swift on the open plain.",
    'wood': "A woodland archer who keeps the dark creatures out of the forest.",
    'lore': "A student of the old lore and its quiet magic.",
    'istari': "A servant of the West, sent to kindle hearts against the Shadow.",
    'fire': "A wielder of the secret fire.",
    'elem': "A caller of the winds, the snows and the deep stone.",
    'knight': "A sworn knight of the White City.",
    'shield': "A tireless guardian who holds the line.",
}
LINES = {
    'burglar': ['ShadowCrawler', 'ShadowDancer', 'NightBlade', 'NightSpecter', 'NightTerror', 'NightVeil', 'NightLament'],
    'ranger': ['Assassin', 'SpireInitiate', 'SpireAcolyte', 'SpireLeader', 'SpireSage', 'Whisper', 'RedStalker', 'MeatCarver', 'WoundsWeaver', 'HellishSculptor', 'SpiritEngraver'],
    'rider': ['HorseRider', 'WolfRider', 'WorgRider', 'SpitfangRider', 'DrakeRider', 'GoldenRider', 'WyrmRider'],
    'wood': ['PoisonBow', 'ToxicStalker', 'PlagueSpreader', 'Blight', 'Wraith', 'CorrosiveWraith'],
    'lore': ['Alchemist', 'ElementalAlchemist', 'EsotericAlchemist', 'EldritchAlchemist', 'DarkSorcerer', 'Necromancer', 'Demilich', 'Lich', 'AncientLich', 'LorfOfDecay', 'BlackIdol'],
    'istari': ['WhiteArchmage', 'WhiteElder', 'RadiantElder', 'Angel', 'Archangel'],
    'fire': ['FireWizard', 'RedMage', 'RedArchmage', 'RedElder', 'ScorchingElder', 'MeltingElder', 'Inferno'],
    'elem': ['Cryomancer', 'FrostElder', 'GlacialElder', 'FrostSovereign', 'Stormcaller', 'ThunderElder', 'TempestElder', 'StormSovereign', 'Geomancer', 'StoneElder', 'MountainElder', 'EarthSovereign'],
    'knight': ['HolyKnight', 'Paladin', 'Templar', 'Inquisitor', 'Justiciar', 'AngelOfWar'],
    'shield': ['IronWarden', 'IronDefender', 'Juggernaut', 'Titan', 'UndyingBastion', 'EternalFortress', 'RoyalGuard', 'RoyalSwordsman', 'RoyalCaptain', 'KingsHand', 'DivineDuelist', 'DivineChampion'],
}
# entries removed from the tree (existing heroes in those classes keep working: only the parent link is cut)
PRUNE = [('Knight', 'DarkKnight'), ('Necromancer', 'Unchained')]

# ---------------------------------------------------------------- new skills (Warcraft III flavour, data only)
def _skill(base, key, name, desc, steps, pre=None):
    s = copy.deepcopy(base)
    s['key'] = key; s['name'] = name; s['desc'] = desc; s['nameKey'] = ''; s['descKey'] = ''
    s['steps'] = steps
    if pre: s['pre'] = pre
    else: s.pop('pre', None)
    return s

def _step(target, amp, status=None, heal=False, revive=0.0, crit=1.0):
    return {"target": target, "damageAmp": amp, "critAmp": crit, "healing": heal,
            "status": status, "applyEffectOnDodge": False, "forceRanged": None, "executionThreshold": 0.0,
            "recastOnKill": False, "noLog": False, "reviveProbability": revive}

def _fx(t, turns, prob=1.0): return {"type": t, "turns": turns, "prob": prob}

STUN_TXT = "\n\nSTUN: the unit skips its turn. A stunned flying unit falls and can be hit in melee."
NEW_SKILLS = [
    # (key, name, desc, steps, pre, template)
    ('ACTIVE_STORM_BOLT_I', 'Storm Bolt', "Hurls a hammer at an enemy for 240% damage, with 40% chance to STUN it for 1 turn." + STUN_TXT, [_step('random_enemy', 2.4, _fx('STUN', 1, 0.4))], None, 'ACTIVE_FEINT'),
    ('ACTIVE_STORM_BOLT_II', 'Storm Bolt II', "Hurls a hammer at an enemy for 270% damage, with 50% chance to STUN it for 1 turn." + STUN_TXT, [_step('random_enemy', 2.7, _fx('STUN', 1, 0.5))], None, 'ACTIVE_FEINT'),
    ('ACTIVE_STORM_BOLT_III', 'Storm Bolt III', "Hurls a hammer at an enemy for 300% damage, with 60% chance to STUN it for 1 turn." + STUN_TXT, [_step('random_enemy', 3.0, _fx('STUN', 1, 0.6))], None, 'ACTIVE_FEINT'),
    ('ACTIVE_THUNDER_CLAP_I', 'Thunder Clap', "Deals 140% damage to all enemies, with 30% chance to STUN each for 1 turn." + STUN_TXT, [_step('all_enemies', 1.4, _fx('STUN', 1, 0.3))], None, 'ACTIVE_TREMOR'),
    ('ACTIVE_THUNDER_CLAP_II', 'Thunder Clap II', "Deals 170% damage to all enemies, with 40% chance to STUN each for 1 turn." + STUN_TXT, [_step('all_enemies', 1.7, _fx('STUN', 1, 0.4))], None, 'ACTIVE_TREMOR'),
    ('ACTIVE_THUNDER_CLAP_III', 'Thunder Clap III', "Deals 200% damage to all enemies, with 50% chance to STUN each for 1 turn." + STUN_TXT, [_step('all_enemies', 2.0, _fx('STUN', 1, 0.5))], None, 'ACTIVE_TREMOR'),
    ('ACTIVE_AVATAR', 'Avatar of Durin', "Gains DEFENSIVE STANCE, then deals 240% damage to all enemies with 35% chance to STUN each for 1 turn.\n\nDEFENSIVE STANCE: the next time the unit would receive damage, it takes none and this effect is removed" + STUN_TXT,
     [_step('all_enemies', 2.4, _fx('STUN', 1, 0.35))], [{"op": "apply_status_self", "type": "DEFENSIVE_STANCE", "turns": 999, "prob": 1.0}], 'ACTIVE_EN_GARDE'),
    ('ACTIVE_BANNER_I', 'Banner of Gondor', "Heals every ally for 80% damage and INSPIRES them for 2 turns.\n\nINSPIRED: this unit deals 25% more damage.", [_step('all_allies', 0.8, _fx('INSPIRE', 2), heal=True)], None, 'ACTIVE_MASS_HEAL_I'),
    ('ACTIVE_BANNER_II', 'Banner of Gondor II', "Heals every ally for 90% damage and INSPIRES them for 3 turns.\n\nINSPIRED: this unit deals 25% more damage.", [_step('all_allies', 0.9, _fx('INSPIRE', 3), heal=True)], None, 'ACTIVE_MASS_HEAL_I'),
    ('ACTIVE_BANNER_III', 'Banner of Gondor III', "Heals every ally for 100% damage and INSPIRES them for 3 turns.\n\nINSPIRED: this unit deals 25% more damage.", [_step('all_allies', 1.0, _fx('INSPIRE', 3), heal=True)], None, 'ACTIVE_MASS_HEAL_I'),
    ('ACTIVE_SHIELD_OF_GONDOR', 'Shield of Gondor', "Gains DEFENSIVE STANCE, then heals every ally for 60% damage.\n\nDEFENSIVE STANCE: the next time the unit would receive damage, it takes none and this effect is removed",
     [_step('all_allies', 0.6, None, heal=True)], [{"op": "apply_status_self", "type": "DEFENSIVE_STANCE", "turns": 999, "prob": 1.0}], 'ACTIVE_EN_GARDE'),
    ('ACTIVE_RETURN_I', 'Return of the King', "Heals every ally for 120% damage with a 15% chance to resurrect them, and INSPIRES them for 3 turns.\n\nINSPIRED: this unit deals 25% more damage.",
     [_step('all_allies', 1.2, _fx('INSPIRE', 3), heal=True, revive=0.15)], None, 'ACTIVE_RESTORATION_I'),
    ('ACTIVE_RETURN_II', 'Return of the King II', "Heals every ally for 150% damage with a 25% chance to resurrect them, then grants them REGENERATION for 3 turns.\n\nREGENERATION: when its turn starts, the unit heals for 6% of its max HP",
     [_step('all_allies', 1.5, _fx('REGENERATION', 3), heal=True, revive=0.25)], None, 'ACTIVE_RESTORATION_I'),
]

# new lines: (id, display, tier, template class (stats are copied), active skill, passive or None(keep template), desc)
NEW_CLASSES = {
    'dwarf': ('Guard', [  # parent
        ('DwarfHammerer', 'Hammerer', 4, 'RoyalGuard', 'ACTIVE_STORM_BOLT_I', 'PASSIVE_THREATENING_II'),
        ('DwarfHammerguard', 'Hammerguard', 5, 'RoyalSwordsman', 'ACTIVE_STORM_BOLT_II', 'PASSIVE_THREATENING_II'),
        ('DwarfThunderer', 'Thunderer', 6, 'RoyalCaptain', 'ACTIVE_THUNDER_CLAP_I', 'PASSIVE_THREATENING_II'),
        ('DwarfIronThane', 'Iron Thane', 7, 'KingsHand', 'ACTIVE_THUNDER_CLAP_II', 'PASSIVE_THREATENING_III'),
        ('DwarfMountainLord', 'Mountain Lord', 8, 'DivineDuelist', 'ACTIVE_THUNDER_CLAP_III', 'PASSIVE_THREATENING_III'),
        ('DwarfKingUnderMountain', 'King Under the Mountain', 9, 'DivineChampion', 'ACTIVE_AVATAR', 'PASSIVE_THREATENING_IV'),
    ], "Sons of Durin who fight with hammer and thunder: they stun the foe and shake the whole battlefield."),
    'steward': ('Knight', [
        ('GondorTowerGuard', 'Tower Guard', 4, 'HolyKnight', 'ACTIVE_BANNER_I', None),
        ('GondorCaptainTower', 'Captain of the Tower', 5, 'Paladin', 'ACTIVE_SHIELD_OF_GONDOR', None),
        ('GondorWardenWhiteCity', 'Warden of the White City', 6, 'Templar', 'ACTIVE_BANNER_II', None),
        ('GondorSteward', 'Steward of Gondor', 7, 'Inquisitor', 'ACTIVE_BANNER_III', None),
        ('GondorRulingSteward', 'Ruling Steward', 8, 'Justiciar', 'ACTIVE_RETURN_I', None),
        ('GondorHighKing', 'High King of Gondor', 9, 'AngelOfWar', 'ACTIVE_RETURN_II', None),
    ], "A leader of Men who rallies the line: banners heal and inspire, and the greatest can call the fallen back to the fight."),
}


SKILL_REN = {  # base name -> lore name (applies to every tier: 'Eclipse II' -> "Ranger's Ambush II")
    'Umbral Strike': 'Cloaked Strike', 'Night Vision': 'Starlight Sight', 'Eclipse': "Ranger's Ambush", 'Thousand Cuts': "Orc-slayer's Flurry",
    'Deadly Finesse': "Swordmaster's Finesse", 'Infiltrator': 'Pathfinder', 'Despise Weakness': 'Foe-sense', 'Saboteur': 'Trapwise',
    'Petrifying Melody': 'Song of Slumber', 'Incinerate': 'Eagle-fire', 'Sublimate': "Windlord's Gale",
    'Poisonous Arrows': 'Thorn Arrows', 'Poisonous Blood': 'Thornbane Blood', 'Corrosive Blood': 'Bane-blood', 'Thaumaturgy': 'Rune-craft',
    'Withering Touch': 'Weary Touch', 'Withering Link': 'Binding Link', 'Curse': 'Despair', 'Condemn': 'Rebuke', 'Blinding': 'Blinding Light',
    'Searing': 'Light of Eärendil', 'Fireball': 'Fire-bolt', 'Meteor': 'Falling Star', 'Pyromancy': 'Secret Fire', 'Fire Magic': 'Flame-lore',
    'Mass Heal': 'Healing Hands',
}
STATUS_REN = {'LESSER_CURSE': 'Lesser Despair', 'CURSE': 'Despair', 'GREATER_CURSE': 'Greater Despair', 'OMINOUS_CURSE': 'Ominous Despair', 'ABHORRENT_CURSE': 'Abhorrent Despair'}


def _ren_skill(name):
    for base in sorted(SKILL_REN, key=len, reverse=True):
        if name == base or name.startswith(base + ' '):
            return SKILL_REN[base] + name[len(base):]
    return None


# summoned beasts (ids unchanged: Zombie..BoneHydra are the five Despair tiers)
BEASTS = {
    'Zombie': ('Hound of Huan', 'unit_wolf', "A hound of the great hunting-dog's line. It answers the call and fights for its summoner. Physical damage is less effective against it."),
    'Skeleton': ("Beorn's Bear", 'unit_boar~r25s90b85', "A great bear of the north that answers the call. Thick-skinned, it draws the enemy's attention."),
    'BoneHorror': ('Great Eagle', 'pet_eagle', "An eagle of the Misty Mountains, sent by Gwaihir's kin. It strikes from above."),
    'BoneNightmare': ('Mearas Steed', 'unit_centaur', "A horse of the Mearas, swift and proud. It carries its summoner's fury into the line."),
    'BoneHydra': ('Huorn', 'unit_treant', "A wrathful Huorn, an old tree that walks. It draws attacks, hits back and burns slowly."),
}
PETS = {  # pet id -> (name, description or None)
    'Beetle': 'Barrow-down Beetle', 'Crocodile': 'Anduin Crocodile', 'Dove': 'White Dove', 'Eagle': "Gwaihir's Kin", 'FloatingEye': "Will-o'-the-Wisp",
    'FloatingSeed': 'Mallorn Seed', 'Golem': 'Stone Giant', 'HolyTree': 'White Tree Sapling', 'Lizard': 'Marsh Lizard', 'Mosquito': 'Midgewater Midge',
    'Owl': 'Greywood Owl', 'Rat': 'Moria Rat', 'RedWolf': "Huan's Whelp", 'Rockling': 'Stonehelm Imp', 'Squirrel': 'Mirkwood Squirrel',
    'Tarantula': 'Tamed Spiderling', 'TentacleTangle': "Entwife's Vine", 'Tesseract': 'Palantír', 'ThingFromTheAbyss': 'Ember of Moria',
    'TreeFrog': 'Gladden Frog', 'WalkingBush': 'Huorn Sapling',
}
ITEM_REN = {'WickedScepter': 'Beastmaster Staff', 'WickedScepterRose': 'Rose Beastmaster Staff', 'StarforgedWickedScepter': 'Starforged Beastmaster Staff',
            'RobeOfTheLich': 'Robe of Lórien', 'DecomposedLimb': 'Claw of the Wild', 'SerpentJaws': 'Great Fang', 'SpikedSkeleton': 'Bark Armor',
            'EyeOfUr': 'Eye of the Hunter', 'AncientEye': 'Eye of the Eagle'}


def apply(d):
    A = {a['id']: a for a in d['adventurers']}
    S = d['strings']
    # ---- race + trait strings
    for k, (nm, ds) in RACES.items():
        S[f'trait_{k.lower()}_name'] = nm; S[f'trait_{k.lower()}_description'] = ds
    for k, (nm, ds) in TRAIT_STR.items():
        S[f'trait_{k}_name'] = nm; S[f'trait_{k}_description'] = ds
        S.pop(f'trait_{k}_plus_name', None)
    # ---- vials: only Evo23 (change the rare trait) remains
    n0 = len(d['items'])
    d['items'] = [i for i in d['items'] if i['id'] not in ('Evo01Vial', 'Evo12Vial')]
    assert len(d['items']) == n0 - 2
    for i in d['items']:
        if i['id'] in ('Evo23Vial', 'Evo23Vial2'):
            i['desc'] = 'A refined Celestial serum. This item can change the rare trait of an adventurer. Races never change.'
    # ---- class re-theme
    for cid, nm in RENAME.items():
        a = A[cid]
        a['name'] = nm
        S[a['nameKey']] = nm
    for line, ids in LINES.items():
        for cid in ids:
            a = A[cid]; a['desc'] = LINE_DESC[line]; S[a['descKey']] = LINE_DESC[line]
    for par, ch in PRUNE:
        A[par]['nextClasses'] = [c for c in A[par]['nextClasses'] if c != ch]
    # ---- lore names for the skills of the renamed lines (+ the curse family becomes 'Despair')
    used = {k for ids in LINES.values() for i in ids for k in (A[i]['active'], A[i]['passive'])} | {'ACTIVE_CONDEMN_ALL_I', 'ACTIVE_CONDEMN_ALL_II'}
    nren = 0
    for sk in d['skills']:
        if sk['key'] in used or sk['key'].startswith(('ACTIVE_CURSE', 'PASSIVE_BLINDING', 'ACTIVE_CONDEMN')):
            nn = _ren_skill(sk['name'])
            if nn and nn != sk['name']:
                if sk.get('nameKey') in S: S[sk['nameKey']] = nn
                sk['name'] = nn; nren += 1
    import re as _re
    for st in d['status_effects']:
        if st['key'] in STATUS_REN:
            st['name'] = STATUS_REN[st['key']]
            if st.get('nameKey') in S: S[st['nameKey']] = st['name']
    fam = _re.compile(r'\b(LESSER |GREATER |OMINOUS |ABHORRENT |)CURSE(S?)\b')
    for sk in d['skills']:
        if sk['key'].startswith('ACTIVE_CURSE') and 'desc' in sk:
            sk['desc'] = fam.sub(lambda m: m.group(1) + 'DESPAIR' + m.group(2), sk['desc'])
    # ---- beasts replace the undead minions; pets and environment follow the lore
    for cid, (nm, img, ds) in BEASTS.items():
        a = A[cid]; a['name'] = nm; a['image'] = img; a['desc'] = ds
        S[a['nameKey']] = nm; S[a['descKey']] = ds
    S.update({
        'log_reanimate_corpse': 'A %s answered the call of %s',
        'accessory_skeleton_key_effect': 'Beasts damage ×2',
        'armor_light_robe_of_the_lich_effect': 'Lifesteal 35% (if beast alive)',
        'armor_light_robe_of_the_lich_description': "A robe woven in the Golden Wood, said to bind the wild to its wearer. Grants enhanced powers to the caster while the summoned beast is alive.",
        'armor_heavy_spiked_skeleton_description': 'Living bark grown into plate and studded with thorns.',
        'weapon_sword_decomposed_limb_description': 'The sharp claw of a wild beast.',
        'weapon_sword_serpent_jaws_description': 'The great fangs of a mountain beast.',
        'weapon_staff_cursed_scepter_effect': 'Beasts get Eye of the Eagle',
        'weapon_staff_wicked_scepter_effect': 'Beasts get Eye of the Hunter',
        'passive_withering_link_description': 'Dealing damage heals the unit and its summoned beast for half the amount',
    })
    for pid, nm in PETS.items():
        S[f'pet_{pid.lower() if pid not in ("FloatingEye","FloatingSeed","HolyTree","RedWolf","TentacleTangle","ThingFromTheAbyss","TreeFrog","WalkingBush") else "".join("_"+c.lower() if c.isupper() and i else c.lower() for i, c in enumerate(pid))}_name'] = nm
    for it in d['items']:
        if it['id'] in ITEM_REN:
            it['name'] = ITEM_REN[it['id']]
            if it.get('nameKey') in S: S[it['nameKey']] = it['name']
    for k in list(S):
        if 'dark' in k.lower() and isinstance(S[k], str):
            S[k] = S[k].replace('Darkness', 'Shadow').replace('darkness', 'shadow').replace('Dark.', 'Shadow')
    for sk in d['skills']:
        if sk['key'].startswith('ACTIVE_CURSE'):
            ds = sk['desc']
            for old, new in (('a Zombie spawns', 'a Hound of Huan answers'), ('a Skeleton spawns', "Beorn's Bear answers"), ('a Bone Horror spawns', 'a Great Eagle answers'),
                             ('a Bone Nightmare spawns', 'a Mearas Steed answers'), ('a Bone Hydra spawns', 'a Huorn answers')):
                ds = ds.replace(old, new)
            ds = ds.replace('When the unit dies,', 'The moment it lands,').replace(' and fights for the summoner\'s team. It suffers a 25% max HP decay per turn.', ' and fights for the summoner. The call fades: it loses 25% max HP per turn.')
            sk['desc'] = ds
    # ---- new skills
    SK = {s['key']: s for s in d['skills']}
    top = max(s.get('ordinal', 0) for s in d['skills'])
    for key, nm, desc, steps, pre, tpl in NEW_SKILLS:
        assert key not in SK
        s = _skill(SK[tpl], key, nm, desc, steps, pre)
        top += 1; s['ordinal'] = top
        d['skills'].append(s)
    # ---- new classes
    added = []
    for line, (par, rows, desc) in NEW_CLASSES.items():
        prev = par
        for cid, nm, tier, tpl, act, pas in rows:
            assert cid not in A
            c = copy.deepcopy(A[tpl])
            c.update(id=cid, name=nm, nameKey=f'adventurer_{cid.lower()}_name', descKey=f'adventurer_{cid.lower()}_description',
                     tier=tier, active=act, desc=desc, nextClasses=[])
            if pas: c['passive'] = pas
            c['image'] = A[tpl]['image'] + ('~r200s140b110' if line == 'dwarf' else '~r35s120b115')
            S[c['nameKey']] = nm; S[c['descKey']] = desc
            d['adventurers'].append(c); A[cid] = c
            A[prev]['nextClasses'] = A[prev].get('nextClasses', []) + [cid]
            prev = cid; added.append(cid)
    import lore_world
    ws = lore_world.apply(d)
    return ws + "; " + f"{nren} skills renamed, {len(RENAME)} renamed, {len(PRUNE)} pruned, {len(NEW_SKILLS)} skills, {len(added)} classes"
