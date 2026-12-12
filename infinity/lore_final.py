"""Final pass of the Middle-earth conversion: story texts of bosses, leftover old-world words, gear set names, object/strings sync."""
OVERRIDE = {
    'enemy_bleak_disciple_name': 'Servant of the Necromancer',
    'enemy_bleak_disciple_blight_name': 'Corrupted Servant of the Necromancer',
    'status_effect_skeleton_key': 'Horn of Beorn',
    'status_effect_skeleton_key_description': 'enhanced by the Horn of Beorn',
    'enemy_cerebrum_name': 'Seer of the Palantír',

    'accessory_shield_of_the_titan_name': 'Shield of Durin',
    'adventurer_celestial_rain_name': 'Rain of Elbereth',
    'adventurer_unchained_description': "Some who reach for the old fire of Melkor learn too late that they cannot pay the price. The Wizard who begs to be released is offered a grim bargain: his body as a vessel, and in return the power of a Maia of flame. Few come out of it unchanged.",
    'enemy_arcane_assassin_description': "The Easterling Assassins served the Dark Lord's spymaster and were sent across the lands to remove anyone who might unite the free peoples. They wield dark magic and strike from the shadows.",
    'enemy_claris_description': "Gríma Wormtongue, the counsellor who sold his king to Saruman. A poisoner of words and a capable mage, he never learned to make the Engine of Isengard proof against the Shadow.",
    'enemy_thorvus_description': "Saruman of Many Colours, once head of the White Council. He built the forges of Isengard to rival Mordor, and could not make his Engine proof against the Shadow.",
    'enemy_herald_maya_description': "One of the Nine, a servant of the Dark Lord. Keeps the link to the Fire of the Mountain and will take the Witch-king's place should he fail.",
    'enemy_herald_xavi_description': "One of the Nine, a servant of the Dark Lord. Keeps the link to the Fire of the Mountain and will take the Witch-king's place should he fail.",
    'enemy_herald_kali_description': "The Orc chieftain who leads the fell host of Moria. Unlike the Balrog he serves, he has no wish to be devoured when the Bridge breaks.",
    'enemy_ethereal_soul_description': "A fallen soldier of Gondor, who died in the last desperate effort to hold the Bridge against the Shadow. It feels no pain, so physical damage is less effective.",
    'enemy_primordial_titan_description': "The Engine of Isengard was never destroyed, only chained. The Uruk-hai melted down the chains and forged it anew.",
    'enemy_slime_description': "A green, semi-transparent creature rarely seen in the depths of the Mere. Those who met an Ooze before the Shadow struck say it was timid and elusive.",
    'enemy_dryad_description': "A shy spirit of the old forest, kin to the Huorns. Travellers who met it before the Shadow struck remember a timid, kind creature.",
    'enemy_insane_citizen_description': "A citizen of Gondor who lived among luxury and never knew real hardship. The Eye's gaze stole their sanity, and now they wander the ruined streets in a feral state.",
    'enemy_city_warden_description': "A watchman of the old city of Gondor. Not a soldier: their duty was to keep order and catch criminals.",
    'item_seal_of_claris_description': "The seal of Gríma Wormtongue, the traitor.",
    'weapon_dagger_arcane_dagger_description': "An exclusive blade gifted by the Dark Lord's spymaster to his assassins, able to pierce even the thickest steel.",
    'log_the_dreadful_ascent_enter': "Outside Moria, a new mountain of souls has risen in the place of the old one. At its summit, Durin's Bane performs the ritual of the second cycle.",
    'log_the_dreadful_ascent_room_10': "Durin's Bane opens its eyes and turns to face the adventurers. It does not look surprised.",
    'log_sleeping_planet_room_12': "\"And then, when death was abolished and defenses were lowered, the Serpent came to our skies. It always comes back. It came back for your Wizard, too.\"",
    'passive_lich_curse_name': 'Barrow Curse',
}
PHRASES = [('Kingdom of Gondor Capital', 'city of Gondor'), ('the Capital', 'Osgiliath'), ('Capital', 'Osgiliath'),
           ('corruption-proof', 'proof against the Shadow'), ('the corruption', 'the Shadow'), ('corruption', 'Shadow'),
           ('reanimated by', 'raised by'), ('Cultist rebels', 'Isengard traitors'), ('cultist rebels', 'Isengard traitors'),
           ('Primordial Titans', 'Engines of Isengard'), ('Primordial Titan', 'Engine of Isengard'), ('Forged Titan', 'Engine of Isengard'),
           ('Smoldering Titan', 'Fire Drake of Orodruin'), ('the Moria', 'Moria'), ('the Gorgoroth', 'Gorgoroth'), ('the Fangorn', 'Fangorn'),
           ('the Mirkwood', 'Mirkwood'), ('the Harad', 'Harad')]
COLORS = [('Frostbound', 'Winterforged'), ('Verdant', 'Silvan'), ('Crimson', 'Rohirric'), ('Rose', 'Dúnedain'), ('Jade', 'Lothlórien'), ('Azure', 'Noldorin'),
          ('Amber', 'Dwarven'), ('Violet', 'Istari'), ('Scarlet', 'Eregion')]


def apply(d):
    S = d['strings']
    import lore_items, lore_orphans, lore_sprites
    ni = lore_items.apply(d); no = lore_orphans.apply(d); ns = lore_sprites.apply(d)
    skills = {s.get('descKey'): s for s in d['skills'] if s.get('descKey')}
    for k, v in OVERRIDE.items(): S[k] = v
    keep = set(OVERRIDE)
    for k, v in list(S.items()):
        if not isinstance(v, str) or k in keep or k.startswith(('lore_', 'dungeon_name_', 'raid_name_', 'active_', 'passive_', 'doctrine_')): continue
        nv = v
        for o, w in PHRASES: nv = nv.replace(o, w)
        if k.endswith('_name') and k.startswith(('accessory_', 'armor_', 'weapon_')):
            for o, w in COLORS:
                if nv.startswith(o + ' '): nv = w + nv[len(o):]
        if nv != v: S[k] = nv
    # skills: their own desc is the source (lore.py edits it); everything else: the string table is the source
    n = 0
    for sk in d['skills']:
        if sk.get('descKey') and S.get(sk['descKey']) != sk['desc']: S[sk['descKey']] = sk['desc']; n += 1
        if sk.get('nameKey') and sk['nameKey'] in OVERRIDE: sk['name'] = S[sk['nameKey']]
    for i in d['items']:
        if i['id'] in ('Evo23Vial', 'Evo23Vial2') and i.get('descKey'):
            S[i['descKey']] = 'A draught of miruvor, the cordial of Imladris. It can change the rare trait of an adventurer. Races never change.'
    for i in d['items']:
        if not i.get('nameKey'):
            for o, w in COLORS:
                if i['name'].startswith(o + ' '): i['name'] = w + i['name'][len(o):]; break
    for grp in ('adventurers', 'enemies', 'items'):
        for o in d[grp]:
            if o.get('nameKey') in S: o['name'] = S[o['nameKey']]
            if o.get('descKey') in S and 'desc' in o: o['desc'] = S[o['descKey']]
    import lore_enemies, lore_ui
    le = lore_enemies.apply(d)
    nv = lore_items.finalize(d); lu = lore_ui.apply(d); import lore_names; ln = lore_names.apply(d)
    return le + '; ' + no + f'; {ni} items renamed, {nv} colour variants, {ns} sprites retinted; ' + lu + '; ' + ln + '; ' + f'{len(OVERRIDE)} story texts, {n} skill descriptions synced'
