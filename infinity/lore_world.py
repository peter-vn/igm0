"""Phase 1 of the Middle-earth conversion: dungeons, raids, monsters, bosses and the 17 story letters.
Names and texts only: sprites, numbers and mechanics are untouched."""
import re

AREAS = {  # id -> new name
    'EnchantedForest': 'Mirkwood', 'TheDesert': 'Harad', 'EternalBattlefield': 'The Dead Marshes', 'TheGoldenCity': 'Osgiliath',
    'BlackwaterPort': 'Umbar', 'FrostbitePeaks': 'Caradhras', 'ObsidianMines': 'Moria', 'TheSouthernGrove': 'Fangorn',
    'BarrenWastelands': 'Gorgoroth', 'HiddenCityOfLarox': 'Minas Morgul', 'LostLands': 'Mount Doom',
    'TheSlimePond': 'The Black Mere', 'DivineArcheology': 'The Tomb of the Black Kings', 'AncientGraveDigging': 'The Barrow-downs',
    'ImperialRescue': 'The Last Steward', 'TheCultistRebels': 'Isengard', 'TheDreadfulAscent': 'The Bridge of Khazad-dûm',
    'TheLostExpedition': 'Dol Guldur', 'CelestialMothership': 'The Black Gate', 'TheDireDescent': 'Sammath Naur',
    'SleepingPlanet': 'The Lonely Mountain', 'Kaunis': 'Barad-dûr', 'TheTower': 'The Vaults of Angband',
}
ENEMIES = {
    # Mirkwood
    'Boar': 'Mirkwood Boar', 'Centaur': 'Woodland Stalker', 'Ent': 'Old Ent', 'ForestSpirit': 'Wood Sprite', 'GoldenRabbit': 'Golden Hare',
    'Treant': 'Old Willow', 'Wolf': 'Warg', 'TutorialWolf': 'Warg',
    # Harad
    'Djinn': 'Desert Wraith', 'SandStatue': 'Stone Watcher', 'SandVulture': 'Carrion Crow', 'ShahuriArcher': 'Haradrim Archer',
    'ShahuriMage': 'Haradrim Sorcerer', 'ShahuriWarrior': 'Haradrim Warrior', 'Wurm': 'Sand Wyrm',
    # Dead Marshes
    'Abomination': 'Flesh Horror', 'DeathHound': 'Wraith Hound', 'Ghoul': 'Marsh Ghoul', 'Undead': 'Dead Man', 'UndeadArcher': 'Fallen Elf Archer',
    'UndeadWarlord': 'Fallen Captain', 'WillOWisp': 'Corpse Candle',
    # Osgiliath
    'ArcaneAssassin': 'Easterling Assassin', 'CityWarden': 'Ruined City Warden', 'ImperialGuard': 'Fallen Guard of Gondor', 'ImperialMage': 'Gondorian Loremaster',
    'InsaneCitizen': 'Haunted Citizen', 'InsaneMerchant': 'Haunted Merchant', 'InsanePriest': 'Haunted Priest',
    # Umbar
    'Deckhand': 'Corsair Deckhand', 'Mimic': 'Cursed Chest', 'MysteriousTentacle': 'Watcher in the Water', 'Pirate': 'Corsair',
    'PirateCaptain': 'Corsair Captain', 'PirateLieutenant': 'Corsair Lieutenant',
    # Caradhras
    'IceElemental': 'Snow Spirit', 'SnowWyvern': 'Snow Drake', 'Troll': 'Mountain Troll', 'TrollShaman': 'Troll Shaman',
    'TrollWarrior': 'Troll Warrior', 'TrollWhelp': 'Troll Whelp',
    # Moria
    'Beholder': 'Watcher of Moria', 'GiantSpider': 'Shelob\'s Brood', 'LostMiner': 'Lost Dwarf Miner', 'ObsidianGolem': 'Moria Stone Guard',
    'PaleHermit': 'Pale Creature', 'VampireBat': 'Moria Bat',
    # Fangorn
    'AncientEnt': 'Ent of Fangorn', 'Dryad': 'Wild Huorn', 'GiantMoth': 'Giant Moth', 'GiantTortoise': 'Fastitocalon',
    'GreenSpitfang': 'Fangorn Drake', 'PrimevalWurm': 'Wyrm of the Wood',
    # Gorgoroth
    'Banshee': 'Ringwraith Shade', 'CelestialDestroyer': 'Fell Beast', 'CelestialLancer': 'Black Númenórean Lancer', 'Iconoclast': 'Mordor Orc',
    'Oculus': 'Watcher of the Eye',
    # Minas Morgul
    'ArchmageOfLarox': 'Morgul Archsorcerer', 'Imp': 'Morgul Imp', 'MagicArmor': 'Haunted Armour', 'NexusResearcher': 'Morgul Scholar',
    'WickedTribute': 'Wicked Tribute', 'WizardOfLarox': 'Morgul Sorcerer',
    # Mount Doom
    'AmanitaObscura': 'Ash Fungus', 'Berserker': 'Fire Orc Berserker', 'Pterodactyl': 'Fell Wing', 'SmolderingTitan': 'Fire Drake of Orodruin',
    'StoneShaman': 'Stone Shaman', 'Terrorsaurus': 'Orodruin Drake',
    # Black Mere (slimes)
    'ElectricSlime': 'Storm Ooze', 'FireSlime': 'Ember Ooze', 'FrozenSlime': 'Frost Ooze', 'Slime': 'Mere Ooze', 'SlimeKing': 'The Mere Queen', 'VoidSlime': 'Shadow Ooze',
    # Tomb of the Black Kings
    'SandDemon': 'Sand Wraith', 'ShaKireFirstSwordsman': 'Last Black Númenórean', 'ShaTheHiddenGod': 'The False Idol of Harad',
    # Barrow-downs
    'KabarTheRotten': 'The Barrow-wight', 'Necrolith': 'Cairn Stone', 'UndeadGeneral': 'Wight Captain',
    # Last Steward
    'EmperorClovisXXVIII': 'Denethor, the Mad Steward',
    # Isengard
    'Claris': 'Gríma Wormtongue', 'Crusader': 'Uruk-hai Warrior', 'LesserTitan': 'Fire Giant of Orthanc', 'PrimordialTitan': 'Engine of Isengard', 'Thorvus': 'Saruman of Many Colours',
    # Khazad-dûm bridge
    'EtherealSoul': 'Fallen Dwarf Spirit', 'HeraldKali': 'Orc Chieftain of Moria', 'KasimirTheSeer': "Durin's Bane",
    # Dol Guldur
    'AvatarOfTheAncient': 'The Necromancer', 'BleakDeacon': 'Dark Deacon', 'BleakDisciple': 'Cultist of the Necromancer', 'BreachKeeper': 'Gate Warden of Dol Guldur',
    'EldritchHound': 'Hound of Dol Guldur', 'TekeliLiFirstApostle': 'Khamûl the Easterling',
    # Black Gate
    'Gcss': 'Gate Siege Tower', 'LegateHadrian': 'The Mouth of Sauron', 'ReinforcedDoor': 'Gate of Mordor',
    # Sammath Naur
    'HeraldMaya': 'Adûnaphel the Quiet', 'HeraldShoran': 'Hoarmurath, Unbound', 'HeraldXavi': 'Akhôrahil the Blind',
    # Lonely Mountain
    'DreamwroughtBeast': 'Fell Warg of Erebor', 'DreamwroughtDragon': 'Smaug the Golden', 'DreamwroughtForge': 'Forge of Erebor',
    'DreamwroughtSwarm': 'Cave Bat Swarm', 'Singularity': 'The Arkenstone',
    # Barad-dûr
    'Cerebrum': 'Seer of the Palantír', 'ChiefScientistAva': 'Gothmog, Lieutenant of Morgul', 'Enforcer': 'Black Uruk Enforcer',
    'FirstMinisterAtos': 'The Witch-king of Angmar', 'KingAino': 'Sauron, the Dark Lord', 'Necrobot': 'Iron Wight', 'Phantasm': 'Barrow Wraith',
    # Angband vaults
    'HeadlessKnight': 'Headless Wight of Angband', 'Lazarus': 'Sméagol', 'Phoenix': 'Firebird of Angband', 'TheAncient': 'Ancalagon the Black',
    'TheExiled': 'Ar-Pharazôn the Golden', 'TheMachine': 'Grond, the Hammer of the Underworld', 'Ultraslime': 'The Great Ooze',
}
BLIGHT = 'Corrupted '

ITEMS = {  # unique and boss items -> new name
    'DivineZygote': 'Ashes of a Maia', 'SkeletonKey': 'Horn of Beorn', 'EternalHunger': 'The Hungering Ring', 'CosmicViolin': 'Harp of the Dead Kings',
    'SerpentSting': 'Morgul Sting', 'SerpentBite': 'Morgul Bite', 'SerpentLunge': 'Morgul Lunge', 'SerpentStaff': 'Morgul Staff',
    'SPIDER': "Ungoliant's Legs", 'ChiefScientistCoat': 'Cloak of Gothmog', 'SlimeKingsCrown': 'Crown of the Mere Queen',
    'SeekingGlass': 'Seeing-stone Shard', 'InfinityHat': "Gandalf's Hat", 'DreadfulMorningstar': "Wight's Morningstar",
    'Evo23Vial': 'Draught of Miruvor', 'CursedScepter': "Wild Hunter's Staff",
}
WORDS = [('an undead', 'a wight'), ('An undead', 'A wight'), ('Undead', 'Wight'), ('undead', 'wight'), ('Banshee', 'Wraith'), ('banshee', 'wraith'),
         ('Celestials', 'Númenóreans'), ('Celestial', 'Númenórean'), ('celestial', 'Númenórean'), ('Laroxian', 'Morgul'), ('Dreamwrought', 'Erebor'),
         ('Kabelian', 'Rhûnic'), ('Kaunian', 'Mordor'), ('Orichalcum', 'Ithildin'), ('Slime King', 'Mere Queen'), ('Slime', 'Ooze'), ('slime', 'ooze'),
         ('Dryad', 'Huorn'), ('Ghastly', 'Barrow'), ('eldritch artifact from another world', 'blade of the Nine')]

LETTERS = {  # n -> (title, body)
 1: ('The Old Prophecy', "To all free peoples:<br/><br/>It is with a heavy heart that I tell you the old prophecy is stirring. A thousand years of peace are ending, and the Shadow is growing in the East. The Guild will answer the call. Gather your companions, Guild Master, and march."),
 2: ('The Road to Harad', "So the Shadow has already reached Mirkwood. We have less time than I hoped.<br/><br/>Press on south, to the sun-scorched land of Harad. The Southrons have been courted by Mordor for an age, and their warriors will not let you pass in peace."),
 3: ('The Long War', "I am glad you crossed the dunes, Guild Master.<br/><br/>Ahead lie the Dead Marshes, where the dead of the Last Alliance still lie under the black water. Do not follow the candles. They are not guides."),
 4: ('The Ruins of Osgiliath', "Before you stand the broken bridges of Osgiliath, once the proud city of Gondor and now a haunt of madness and ruin.<br/><br/>Its people are not what they were. Strike with mercy where you can and with firmness where you must."),
 5: ('Betrayal', "Of the thirty soldiers I sent into the old halls, one came back alive. The Steward is not there, but something else is, and it is waiting.<br/><br/>Someone in Gondor has opened a door that should have stayed shut."),
 6: ('The Corsairs of Umbar', "I see you survived the corsairs of Umbar. Excellent!<br/><br/>The fleets of the South must not reach the Anduin. Now turn north and east. The passes of the Misty Mountains are cold and the road is long."),
 7: ('A Dark Passage', "Your goal is near, Guild Master. Under the mountain lies the entrance to an old Dwarf-hold, the greatest the world ever saw. Its doors have been shut for an age.<br/><br/>Take care with every step. Not all that lives down there is a friend of the Dwarves."),
 8: ('The Deep', "The missing company has been found in the lower halls. They met a mass of shadows that no torch could hold back, and they never came out.<br/><br/>Whatever sleeps beneath Moria is older than the Orcs, and it is awake."),
 9: ('The Bridge is Broken', "Congratulations, Guild Master, to you and your brave companions!<br/><br/>The thing in the deep is defeated, and the Shadow's grip on the mountains is loosened. But the road does not end here. Go west to Fangorn, the oldest wood in the world."),
 10: ("The Ringwraith's Diary", "Year 0.<br/>Another age is done. My Master has departed after feeding on the fear of a hundred years.<br/><br/>The days are numbered. The Ring will be found. The Nine will ride again."),
 11: ('A Turn of Events', "Guild Master, I must write once more to ask for your aid.<br/><br/>In the south and east, beyond the mountains, the land is dead and ashen. The Orcs have gathered there in great numbers. If the Shadow takes Gorgoroth, the war is lost."),
 12: ('Scorched Earth', "I am glad that the party you sent crossed Gorgoroth.<br/><br/>Nothing grows on those plains. The very air is poison, and the Eye is watching from beyond the mountains. Do not rest in the open."),
 13: ('The Gates of Despair', "I hope this letter, carried by an eagle, reaches you in time, Guild Master. I have sent some of our finest to the Black Gate.<br/><br/>It will not open, and it will not fall. But the fighting at its feet must go on, to draw the Dark Lord's eye away from the true danger."),
 14: ('A Forgotten World', "Guild Master,<br/><br/>I write with urgent news. The armies of Mordor have been drawn from Gorgoroth. Beyond them lies a valley no one has walked in an age, in the shadow of the Morgul Vale."),
 15: ('Darkness Within', "I have sent our best infiltrators through Minas Morgul and into the fire beyond.<br/><br/>The city's pale light is a trap. Those who stare at it too long forget their own names. Hold on to what you love."),
 16: ('Victory', "You arrived just in time, Guild Master! The armies of the Shadow have begun to retreat, only hours before they would have overrun the last of our camps.<br/><br/>The Mountain is quiet, for now. Go to its heart and finish this."),
 17: ('Beyond the Fire', "Guild Master,<br/><br/>I write to tell you of the remarkable discovery we have made. Beyond the Mountain lies the oldest forge in the world, and the tower of the Dark Lord himself.<br/><br/>The free peoples will remember what you did here."),
}

def apply(d):
    S = d['strings']
    E = {e['id']: e for e in d['enemies']}
    # longest names first so that "Sha'huri Dunes" wins over "Sha'huri"
    old = {}
    for a in d['areas']:
        if a['id'] in AREAS:
            old[a['name']] = AREAS[a['id']]
            a['name'] = AREAS[a['id']]
            if a.get('nameKey'): S[a['nameKey']] = AREAS[a['id']]
    n = 0
    for eid, nm in ENEMIES.items():
        e = E.get(eid)
        if not e: continue
        e['name'] = nm; S[e['nameKey']] = nm; n += 1
        b = E.get(eid + 'Blight')
        if b: b['name'] = BLIGHT + nm; S[b['nameKey']] = BLIGHT + nm
    for k, (t, b) in LETTERS.items():
        if f'lore_{k}_title' in S: S[f'lore_{k}_title'] = t; S[f'lore_{k}_body'] = b
    text = {'Imperial Army': 'Army of Gondor', 'Laroxians': 'Morgul-folk', 'Empire': 'Kingdom of Gondor', 'Imperial': 'Gondorian', 'Elderwood': 'Mirkwood', "Sha'huri": 'Haradrim', 'Larox': 'Morgul', 'Kaunis': 'Barad-dûr', 'Gilded Capital': 'Osgiliath',
            'Enchanted Forest': 'Mirkwood', 'Barren Wastelands': 'Gorgoroth', 'Eternal Battlefield': 'Dead Marshes', 'Blackwater Port': 'Umbar',
            'Golden City': 'Osgiliath', 'Ashen Field': 'Dead Marshes', 'Drowned Port': 'Umbar', 'Shattered Peaks': 'Caradhras',
            'Hollow Deep': 'Moria', 'Quaking Grove': 'Fangorn', 'Burning Plains': 'Gorgoroth', 'Shifting City': 'Minas Morgul', 'Molten Valley': 'Mount Doom'}
    keep = ('dungeon_name_', 'raid_name_', 'lore_')
    for k, v in list(S.items()):
        if not isinstance(v, str) or k.startswith(keep) or (k.startswith('enemy_') and k.endswith('_name')): continue
        nv = v
        for o, w in text.items(): nv = nv.replace(o, w)
        if nv != v: S[k] = nv
    nit = 0
    for it in d['items']:
        if it['id'] in ITEMS:
            it['name'] = ITEMS[it['id']]
            if it.get('nameKey'): S[it['nameKey']] = it['name']; nit += 1
    skip = lambda k: k.startswith(('dungeon_name_', 'raid_name_', 'lore_')) or (k.startswith('enemy_') and k.endswith('_name')) or k.startswith(('adventurer_', 'active_', 'passive_', 'trait_', 'status_', 'pet_'))
    for k, v in list(S.items()):
        if not isinstance(v, str) or skip(k) or k in [it.get('nameKey') for it in d['items'] if it['id'] in ITEMS]: continue
        nv = v
        for o, w in WORDS: nv = nv.replace(o, w)
        if nv != v: S[k] = nv
    for it in d['items']:
        if it['id'] not in ITEMS and it.get('nameKey') in S: it['name'] = S[it['nameKey']]
    return f'{nit} items, {len(AREAS)} areas, {n} monsters, {len(LETTERS)} letters'
