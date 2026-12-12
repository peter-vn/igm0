"""Sprite choices: swap an existing sprite for one that fits the Middle-earth lore, and tint with the CSS filter suffix (~r<hue>s<sat>b<bright>)."""
ENEMY_IMG = {
 'CelestialDestroyer': 'unit_pterodactyl~r0s40b55',          # Fell Beast
 'CelestialLancer': 'unit_royal_guard~r215s60b55',           # Black Númenórean
 'ChiefScientistAva': 'unit_black_regent',                   # Gothmog
 'Gcss': 'unit_eternal_fortress',                            # Gate Siege Tower
 'DreamwroughtBeast': 'unit_wolf~r330s110b65',               # Fell Warg of Erebor
 'DreamwroughtDragon': 'unit_dreamwrought_dragon~r95s130b110',  # Smaug
 'DreamwroughtForge': 'unit_dreamwrought_forge~r95s110b115',
 'DreamwroughtSwarm': 'unit_dreamwrought_swarm~r0s15b70',    # cave bats
 'Enforcer': 'unit_enforcer~r90s35b65',                      # Black Uruk
 'TekeliLiFirstApostle': 'unit_herald_xavi~r0s60b60',        # Khamûl
 'HeraldKali': 'unit_berserker~r90s60b70',                   # Orc chieftain of Moria
 'WizardOfLarox': 'unit_wizard_of_larox~r215s70b72',         # Morgul Sorcerer
 'ArchmageOfLarox': 'unit_archmage_of_larox~r215s70b72',
 'BlackRegentFoe': 'unit_black_regent~r0s40b60',              # Lord of Carn Dûm (Gothmog keeps the bright red)
}
ADV_IMG = {
 'BlackIdol': 'unit_black_idol~r40s50b150',                  # Lady of the Wood
 'CorrosiveWraith': 'unit_corrosive_wraith~r0s10b70',        # Bane of the Nine: Ringwraith, dark
 'HellishSculptor': 'unit_hellish_sculptor~r190s60b140',     # Orcrist: blue-silver blade
 'SpiritEngraver': 'unit_spirit_engraver~r210s50b150',       # Glamdring: cold blue-white
 'WoundsWeaver': 'unit_wound_weaver~r200s70b140',            # Sting: faint blue glow
 'Wraith': 'unit_wraith~r180s40b90',                         # Shadow-bane: grey-green ranger
 'Stormcaller': 'unit_stormcaller~r260s35b110',              # storm line: Misty Mountains grey-blue
 'ThunderElder': 'unit_thunder_elder~r255s20b115',
 'TempestElder': 'unit_tempest_elder~r255s20b110',
 'StormSovereign': 'unit_storm_sovereign~r250s20b125',
 'Alchemist': 'unit_alchemist~r150s30b130',                  # Rivendell Healer: pale green-white
 'EldritchAlchemist': 'unit_eldritch_alchemist~r160s50b120', # Keeper of the Three: elven teal
 'ElementalAlchemist': 'unit_elemental_alchemist~r60s90b110',# Lore-smith: bronze-gold
 'EsotericAlchemist': 'unit_esoteric_alchemist~r40s100b110', # Rune-master: gold
}
# the two race-lines recoloured by CSS: Dwarves in red and gold, Gondor in white and silver
for k in ('DwarfHammerer', 'DwarfHammerguard', 'DwarfThunderer', 'DwarfIronThane', 'DwarfMountainLord', 'DwarfKingUnderMountain'): ADV_IMG[k] = None
GONDOR = ('GondorTowerGuard', 'GondorCaptainTower', 'GondorWardenWhiteCity', 'GondorSteward', 'GondorRulingSteward', 'GondorHighKing')
def apply(d):
    E = {e['id']: e for e in d['enemies']}; A = {a['id']: a for a in d['adventurers']}; n = 0
    for k, v in ENEMY_IMG.items():
        if k in E: E[k]['image'] = v; n += 1
    for k, v in list(ADV_IMG.items()):
        if k in A and v: A[k]['image'] = v; n += 1
    for k in ADV_IMG:
        if k.startswith('Dwarf') and k in A:
            A[k]['image'] = A[k]['image'].split('~')[0] + '~r330s110b95'; n += 1
    for k in GONDOR:
        if k in A: A[k]['image'] = A[k]['image'].split('~')[0] + '~r190s40b125'; n += 1
    return n
