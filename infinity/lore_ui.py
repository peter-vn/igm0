"""UI explanations: attributes (Warcraft III style), race name, ascension/paragon text."""
T = {
 'trait_human_name': 'Human',
 'trait_human_description': 'Humans of the West. Attributes like a balanced Warcraft hero: +1 Con/Int/Dex to start, +0.1 of each per level.',
 'help_constitution': 'Constitution is hit points and toughness. Each point gives +2 max HP, +0.04 HP regeneration per turn, and every 8 points reduce each hit taken by 1. It sets the damage of Swords, and of Daggers together with Dexterity.',
 'help_dexterity': 'Dexterity is speed and aim. It sets the damage of Bows, and of Daggers together with Constitution. Each point gives 0.4% physical critical chance (up to 40%), better dodge against physical attacks, +0.05 Defense, and 0.25% chance (up to 40%) of an extra attack at the end of the turn.',
 'help_intelligence': 'Intelligence is mind and mana. It sets the damage of Staffs. Every 10 points give +1 mana regeneration per turn. Each point gives 0.4% magical critical chance (up to 40%) and better dodge against magical attacks.',
 'help_defense': 'Armor. Percent reduction to physical damage received. Dexterity adds 0.05 per point on top of it.',
 'help_magic_defense': 'Ward against spells. Percent reduction to magical damage received.',
 'help_potion_constitution': 'For every potion drunk, increase Constitution by 1 (+2 max HP).',
 'help_potion_dexterity': 'For every potion drunk, increase Dexterity by 1 (crit, dodge, +0.05 Defense, extra attack).',
 'help_potion_intelligence': 'For every potion drunk, increase Intelligence by 1 (staff damage, mana).',
 'adventurers_dialog_confirm_ascension_message': 'Ascend %s?\n\nThey keep their level, class, gear, traits and doctrine, and they gain:\n\n• Base HP, Constitution, Dexterity, Intelligence increased by 50%%\n\n• Increased max drinkable potions\n\nAscension happens once. Further Paragon ranks need an Intercession.',
 'consumable_intercession_description': 'Grants the next Paragon rank (up to Paragon 3) to an ascended Adventurer, with nothing reset. Used on a hero who has not ascended yet, it ascends them at once.\n\nAscended adventurers gain increased base stats and potion limits, but require more experience to level up.',
 'enemy_cerebrum_name': 'Palantír of Minas Ithil',
 'enemy_cerebrum_blight_name': 'Corrupted Palantír of Minas Ithil',
 'enemy_cerebrum_description': 'A seeing-stone of the old kingdom, held in glass and bent to the Dark Lord. It cannot move, but it watches, whispers and bends the thoughts of anyone who meets its eye.',
}
def apply(d):
    S = d['strings']
    for k, v in T.items(): S[k] = v
    for e in d['enemies']:
        if e['id'] == 'Cerebrum':
            e['name'] = T['enemy_cerebrum_name']; e['desc'] = T['enemy_cerebrum_description']
        if e['id'] == 'CerebrumBlight': e['name'] = T['enemy_cerebrum_blight_name']
    for it in d['items']:
        if it['id'] == 'Intercession': it['desc'] = T['consumable_intercession_description']
    return f'{len(T)} UI texts'
