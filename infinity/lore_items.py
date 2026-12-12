"""Gear names in Middle-earth terms. Base items are renamed here; colour variants are rebuilt from the base name."""
REN = {
 'AbyssalCutlass': 'Umbar Cutlass', 'AegisMechanica': 'Aegis of Durin', 'AnimatedBow': 'Haunted Bow', 'AnimatedDagger': 'Haunted Dagger',
 'AnimatedStaff': 'Haunted Staff', 'AnimatedSword': 'Haunted Sword', 'AnimatedCuirass': 'Haunted Cuirass', 'AnimatedBuckler': 'Haunted Buckler',
 'AnimatedHelm': 'Haunted Helm', 'ArcaneDagger': 'Easterling Dagger', 'AscendedBow': 'Bow of the Galadhrim', 'ColossalSword': 'Orthanc Greatsword',
 'CorruptedDagger': 'Shadow-touched Dagger', 'CorruptedStaff': 'Shadow-touched Staff', 'CorruptedShield': 'Shadow-touched Shield',
 'CrushingDepth': 'Hammer of Khazad-dûm', 'DeathRayScepter': 'Scepter of the Eye', 'FlyingReaper': 'Fell Reaper',
 'InfernalBow': 'Bow of Balrog-fire', 'InfernalChakram': 'Fire-ring of Orodruin', 'InfernalGlaive': 'Glaive of Angband',
 'Mottiphobia': 'Mothbane', 'PanopticonStaff': 'Staff of the Palantír', 'StellarFlare': 'Star-glass Flare', 'StellarStaff': 'Star-glass Staff',
 'SunStaff': 'Staff of Anor', 'TitanicMight': 'Might of the Mountain', 'UnholySword': 'Sword of the Shadow', 'UnholyCuirass': 'Shadow Cuirass',
 'UnholySpellcage': 'Shadow Spellcage', 'VampireBow': 'Blood-drinker Bow', 'VampireDagger': 'Blood-drinker Dagger', 'VampireScepter': 'Blood-drinker Scepter',
 'VampireSword': 'Blood-drinker Sword', 'VoidCrusher': 'Shadow Crusher', 'ThrowingKnives': 'Throwing Knives',
 'AbsoluteZero': 'Caradhras Frost', 'CloakOfRedemption': 'Cloak of the Galadhrim', 'DeepSeaJacket': 'Umbar Sea Jacket', 'DeepSeaRobe': 'Umbar Sea Robe',
 'MetamorphicArmor': 'Skin-changer Armor', 'MetamorphicShield': 'Skin-changer Shield', 'MutantJacket': 'Orc-hide Jacket', 'NilArmor': 'Nameless Armor',
 'NilPendant': 'Nameless Pendant', 'VoidArmor': 'Shadow Armor', 'VoidPendant': 'Shadow Pendant', 'TunicaIgnis': 'Flame Tunic', 'TunicaInfernalis': 'Tunic of Angband',
 'TortoiseArmor': 'Fastitocalon Armor', 'TortoiseShield': 'Fastitocalon Shield', 'SpikedTortoiseShield': 'Spiked Fastitocalon Shield',
 'WyvernCape': 'Drake Cape', 'WurmscalesJacket': 'Wyrmscale Jacket', 'WurmscalesBoots': 'Wyrmscale Boots', 'WurmscalesGloves': 'Wyrmscale Gloves',
 'WurmscalesShield': 'Wyrmscale Shield', 'PatricianArmor': "Steward's Armor", 'ScarletBulwark': 'Eregion Bulwark', 'ScarletVestment': 'Eregion Vestment',
 'AbyssalCompendium': 'Compendium of Angband', 'DjinnTonic': 'Desert Wraith Tonic', 'EldritchMitre': 'Mitre of Dol Guldur', 'ShortCircuit': 'Storm Spark',
 'VoltaicShock': 'Thunderbolt Charm', 'SkinBlender': "Sorcerer's Mortar", 'TacticalHelmet': "Captain's Helm", 'Phylactery': 'Soul-vessel',
 'PirateKingTricorn': "Corsair King's Hat", 'Sha': 'The Hidden Idol', 'PrismaticPendant': 'Pendant of Light', 'ArchmageHat': 'Wizard Hat',
 'StaffOfTheArchmage': 'Staff of the Wizard', 'RobeOfTheArchmage': 'Robe of the Wizard',
}
COLORS = {'Crimson': 'Rohirric', 'Azure': 'Noldorin', 'Verdant': 'Silvan', 'Rose': 'Dúnedain', 'Jade': 'Lothlórien', 'Amber': 'Dwarven',
          'Violet': 'Istari', 'Frostbound': 'Winterforged'}

def apply(d):
    S = d['strings']; I = {i['id']: i for i in d['items']}; n = 0
    for k, nm in REN.items():
        it = I.get(k)
        if not it: continue
        it['name'] = nm
        if it.get('nameKey'): S[it['nameKey']] = nm
        n += 1
    return n

def finalize(d):
    S = d['strings']; I = {i['id']: i for i in d['items']}; n = 0
    for iid, it in I.items():
        for suf, word in COLORS.items():
            base = iid[:-len(suf)]
            if iid.endswith(suf) and base in I and base != iid:
                it['name'] = word + ' ' + I[base]['name']
                if it.get('nameKey') and not it['nameKey'].endswith(base): pass
                n += 1; break
    return n
