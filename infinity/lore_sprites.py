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
}
ADV_IMG = {
 'BlackIdol': 'unit_black_idol~r40s50b150',                  # Lady of the Wood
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
