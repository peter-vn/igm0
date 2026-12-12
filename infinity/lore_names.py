"""Rework 0.8f: class names must not imply a race (any race can take any class line)."""
RN = {
    'AncientLich': 'Grand Loremaster', 'Demilich': 'Woodland Sage', 'BlackIdol': 'Keeper of the Wood',
    'Angel': 'Bearer of Light', 'Archangel': 'Herald of the West',
    'Fury': 'Woodland Hunter-captain', 'Sureshot': 'Woodland Sharpshooter', 'Hailstorm': 'Arrow-storm', 'Tempest': 'Wood Marshal',
    'NightVeil': 'Veil of Twilight', 'ShadowCrawler': 'Tunnel Scout', 'NightSpecter': 'Silent Shadow',
    'SpireSage': 'Master Pathfinder', 'Whisper': 'Lord of the Rangers',
    'DwarfKingUnderMountain': 'Hammer King', 'IronWarden': 'Iron Warden', 'IronDefender': 'Iron Defender',
    'GondorHighKing': 'High King',
}
DESC = {
    "A quiet professional of the Shire: light feet, lighter fingers.": "A quiet professional of the shadows: light feet, lighter fingers.",
    "A servant of the West, sent to kindle hearts against the Shadow.": "A servant of the Light, sent to kindle hearts against the Shadow.",
    "Sons of Durin who fight with hammer and thunder: they stun the foe and shake the whole battlefield.": "Masters of hammer and thunder: they stun the foe and shake the whole battlefield.",
    "A leader of Men who rallies the line: banners heal and inspire, and the greatest can call the fallen back to the fight.": "A leader who rallies the line: banners heal and inspire, and the greatest can call the fallen back to the fight.",
}


def apply(d):
    S = d['strings']; A = {a['id']: a for a in d['adventurers']}
    n = 0
    for cid, nm in RN.items():
        a = A.get(cid)
        if not a: continue
        a['name'] = nm
        if a.get('nameKey'): S[a['nameKey']] = nm
        n += 1
    m = 0
    for a in d['adventurers']:
        if a['desc'] in DESC:
            new = DESC[a['desc']]; a['desc'] = new
            if a.get('descKey'): S[a['descKey']] = new
            m += 1
    return f'{n} class names made race-neutral, {m} class descriptions'
