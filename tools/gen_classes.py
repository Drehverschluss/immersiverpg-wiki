# Builds the class tabs of docs/character/classes-and-skills.md.
# Armor values come straight from the configs of the pack, the texts below are written by hand.
# Usage: python tools/gen_classes.py "<pack instance>"  -> replaces everything between the two markers in the page
import json, os, re, sys

INSTANCE = sys.argv[1]
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'character', 'classes-and-skills.md')
START, END = '<!-- class details: start -->', '<!-- class details: end -->'

CONFIGS = {
    'wizards': 'equipment_v2.json', 'paladins': 'equipment_v2.json', 'rogues': 'equipment_v3.json',
    'archers': 'equipment.json', 'archers_expansion': 'equipment_v4.json', 'berserker_rpg': 'equipment_v2.json',
    'forcemaster_rpg': 'equipment_v3.json', 'bards_rpg': 'equipment.json', 'elemental_wizards_rpg': 'equipment_v1.json',
    'stormcaller': 'equipment.json', 'blightcaller': 'equipment.json', 'armory_rpgs': 'equipment_v3.json',
}
SETS = {}
for mod, name in CONFIGS.items():
    data = json.load(open(os.path.join(INSTANCE, 'config', mod, name), encoding='utf-8-sig'))
    for key, value in data.get('armor_sets', {}).items():
        SETS[mod + ':' + key] = value

# attribute -> (label, show the multiplier as percent)
NAMES = {
    'spell_power:arcane': 'Arcane Spell Power', 'spell_power:fire': 'Fire Spell Power', 'spell_power:frost': 'Frost Spell Power',
    'spell_power:lightning': 'Lightning Spell Power', 'spell_power:soul': 'Soul Spell Power', 'spell_power:healing': 'Healing Power',
    'spell_power:air': 'Air Spell Power', 'spell_power:water': 'Water Spell Power', 'spell_power:earth': 'Earth Spell Power',
    'spell_power:haste': 'Spell Haste', 'spell_power:critical_chance': 'Spell Critical Chance',
    'spell_power:critical_damage': 'Spell Critical Damage', 'stormcaller:shock_chance': 'Shock Chance',
    'blightcaller:curse_duration': 'Curse Duration', 'minecraft:generic.attack_damage': 'Attack Damage',
    'minecraft:generic.attack_speed': 'Attack Speed', 'minecraft:generic.movement_speed': 'Speed',
    'minecraft:generic.armor_toughness': 'Armor Toughness', 'minecraft:generic.knockback_resistance': 'Knockback Resistance',
    'spell_engine:evasion_chance': 'Evasion Chance', 'ranged_weapon:damage': 'Ranged Damage', 'ranged_weapon:haste': 'Draw Speed',
    'ranged_weapon:velocity': 'Arrow Velocity', 'mrpg_lib:rage_modifier': 'Rage Power',
    'mrpg_lib:arcane_fuse_modifier': 'Arcane Power Fuse', 'runelessrpg:max_mana': 'Mana', 'runelessrpg:mana_regen': 'Mana per second',
    'runelessrpg:mana_leech': 'Mana Leech',
}
PERCENT_VALUES = {'runelessrpg:mana_leech', 'minecraft:generic.knockback_resistance'}


def num(value):
    return f'{round(value, 2):g}'


def armor(set_id):
    """Armor points and all attributes of the full set."""
    points, total, order = 0, {}, []
    for part in ('head', 'chest', 'legs', 'feet'):
        piece = SETS[set_id][part]
        points += piece['armor']
        for a in piece.get('attributes', []):
            name = a.get('attribute') or a.get('id')
            if ':' not in name:
                name = 'minecraft:' + name
            mult = 'MULT' in str(a.get('operation')).upper() or name in PERCENT_VALUES
            if (name, mult) not in total:
                order.append((name, mult))
            total[(name, mult)] = total.get((name, mult), 0) + a['value']
    text = [f'+{num(total[k] * 100)} % {NAMES[k[0]]}' if k[1] else f'+{num(total[k])} {NAMES[k[0]]}' for k in order]
    return num(points), ', '.join(text)


NETH = 'Smithing Table: Netherite Upgrade + Netherite Ingot'
EPIC = 'Smithing Table: Superior Armor Upgrade + '
CQ = 'quest-chapters.md#rpg-classes'
CM = 'quest-chapters.md#morerpg-classes'


def steps(one, two, three, *epic):
    rows = []
    for label, entry in (('1', one), ('2', two), ('3', three)):
        if entry:
            rows.append((label,) + entry)
    rows += [('4',) + e for e in epic]
    return rows


CLASSES = {}


def cls(key, name, **kw):
    CLASSES[key] = dict(name=name, **kw)


# ---------------------------------------------------------------- RPG Series
cls('warrior', 'Warrior',
    role='The front line. You hit hard, wear the heaviest armor and stay in the middle of the fight.',
    book="Warriors' Codex", power='Attack Damage', villager='Arms Dealer', chapter='Warrior', link=CQ,
    weapons=[('Double Axe', 'Whirlwind', 'Stone, Iron, Golden, Diamond, Netherite, then Ruby or Aeternium'),
             ('Glaive', 'Thrust', 'Iron, Golden, Diamond, Netherite, then Ruby or Aeternium')],
    spells=[('Shattering Throw', 'throw your weapon and break armor', 'Throw Net', 'pin one target in place'),
            ('Charge', 'run faster, hard to knock back', 'Demoralizing Shout', 'enemies around you deal less damage'),
            ('Last Stand', 'stand still for much more health', 'Mortal Strike', 'heavy blow that makes the target bleed')],
    fifth=('Second Wind', 'heals you over time and absorbs damage'),
    armor=steps(('Warrior', 'rogues:warrior_armor', 'Iron Ingots, Leather'),
                ('Berserker', 'rogues:berserker_armor', 'Chains, Netherite Scrap, Goat Horn'),
                ('Netherite Berserker', 'rogues:netherite_berserker_armor', NETH),
                ('Destroyer', 'armory_rpgs:destroyer_armor', EPIC + "Champion's Lost Crystal", '+5 % Attack Damage', 'Charge is ready 2 s sooner'),
                ('Onslaught', 'armory_rpgs:onslaught_armor', EPIC + "Champion's Forgotten Crystal", '+5 % Attack Speed', 'Demoralizing Shout deals much more damage')),
    root='+1 % Attack Damage',
    passives=[('Killing Spree', 'kills raise your Attack Damage', 'Vitality', 'blocking with a shield raises your Evasion'),
              ('Intercept', 'a roll can reset Charge', 'Second Wind', 'a roll can heal 10 % of your health'),
              ('Enrage', 'hits you take make you bigger and faster, but also more vulnerable', 'Shockwave', 'below 30 % health you stun everyone around you')])

cls('rogue', 'Rogue',
    role='Fast and hard to catch. You attack from behind, dodge blows and leave before anyone can answer.',
    book='Rogue Handbook', power='Attack Damage', villager='Arms Dealer', chapter='Rogue', link=CQ,
    weapons=[('Dagger', 'Fan of Knives', 'Flint, Iron, Golden, Diamond, Netherite, then Ruby or Aeternium'),
             ('Sickle', 'Swipe', 'Iron, Golden, Diamond, Netherite, then Ruby or Aeternium')],
    spells=[('Slice & Dice', 'every hit makes you stronger for a while', 'Shock Powder', 'stun everyone around you'),
            ('Shadowstep', 'appear behind your target', 'Bear Trap', 'three traps that hold enemies in place'),
            ('Vanish', 'become invisible until you act', 'Mutilate', 'strike with both weapons at once')],
    fifth=('Dancing Dagger', 'a dagger that jumps from enemy to enemy'),
    armor=steps(('Rogue', 'rogues:rogue_armor', 'Leather, Wool, Red Dye'),
                ('Assassin', 'rogues:assassin_armor', 'Gold Ingots, Rabbit Hide, Ink Sacs'),
                ('Netherite Assassin', 'rogues:netherite_assassin_armor', NETH),
                ('Deathmantle', 'armory_rpgs:deathmantle_armor', EPIC + "Champion's Lost Crystal", '+5 % Speed', 'Shadowstep is ready 3 s sooner'),
                ('Slayer', 'armory_rpgs:slayer_armor', EPIC + "Champion's Forgotten Crystal", '+5 % Attack Damage', 'Bear Trap deals 10 % more damage')),
    root='+1 % Attack Speed',
    passives=[('Coated Blades', 'hits can poison', 'Fracture', 'hits can wound and lower armor'),
              ('Sidestep', 'rolls raise your Evasion until you get hit', 'Opportunist', 'after a roll, your next hit can be a sure critical'),
              ('Cheat Death', 'survive a deadly hit', 'Preparation', 'dodging an attack can reset all cooldowns')])

cls('archer', 'Archer',
    role='You win at a distance. Bows and crossbows for damage, roots and wolves to keep enemies away from you.',
    book='Archery Manual', power='Ranged Damage', villager='Archery Artisan', chapter='Archer', link=CQ,
    weapons=[('Longbow', '', 'Composite, Royal, Netherite, Crystal'), ('Shortbow', '', 'Mechanical, Netherite, Crystal'),
             ('Heavy Crossbow', '', 'Heavy, Netherite, Ruby'), ('Rapid Crossbow', '', 'Rapid, Netherite, Ruby'),
             ('Spear', 'Impale', 'Flint, Iron, Golden, Diamond, Netherite, then Ruby or Aeternium')],
    spells=[('Power Shot', 'your next arrows mark the target, marked targets take more damage', 'Entangling Roots', 'roots slow everyone in the area'),
            ('Barrage', 'several arrows in a row', 'Spirit Wolf Pack', 'wolves fight for you'),
            ('Rain of Arrows', 'arrows fall on an area', 'Magic Arrow', 'one arrow that pierces everything in its path')],
    fifth=("Ranger's Focus", 'stand still and charge up, then shoot stronger and faster'),
    armor=steps(('Archer', 'archers:archer_armor', 'Chains, Leather'),
                ('Ranger', 'archers:ranger_armor', 'Leather, Rabbit Hide, Turtle Scutes'),
                ('Netherite Ranger', 'archers:netherite_ranger_armor', NETH),
                ('Strider', 'armory_rpgs:strider_armor', EPIC + "Vanquisher's Lost Crystal", '+5 % Ranged Damage', 'arrows of Barrage pierce one more enemy'),
                ('Riftstalker', 'armory_rpgs:riftstalker_armor', EPIC + "Vanquisher's Forgotten Crystal", '+5 % Draw Speed', 'Spirit Wolf Pack is ready 5 s sooner')),
    root='+1 % Ranged Damage',
    passives=[('Concussive Shot', 'arrows can stun', 'Rhythm', 'hitting marked targets makes you shoot faster'),
              ('Momentum', 'a roll adds a stack of Rhythm', 'Tactical Maneuver', 'a roll can make your rolls come back faster'),
              ('Supercharge', 'arrow hits can charge your next shot to double damage', 'Deflection', 'below half health you parry the next melee hit')])

cls('paladin', 'Paladin',
    role='A tank who also heals. Heavy armor, a shield or a big hammer, and blessings for everyone next to you.',
    book='Paladin Libram', power='Attack Damage and Healing Power', villager='Monk', chapter='Paladin', link=CQ,
    weapons=[('Claymore', 'Flurry', 'Stone, Iron, Golden, Diamond, Netherite, then Ruby or Aeternium'),
             ('Great Hammer', 'Ground Slam', 'Wooden, Stone, Iron, Golden, Diamond, Netherite, then Ruby or Aeternium'),
             ('Mace', 'Smash', 'Iron, Golden, Diamond, Netherite, then Ruby or Aeternium'),
             ('Kite Shield', '', 'Iron, Golden, Diamond, Netherite, then Ruby or Aeternium')],
    spells=[('Flash Heal', 'a quick heal for you or a friend', 'Blessed Strikes', 'your next melee hits deal extra spell damage'),
            ('Divine Protection', 'protects you from the next attacks', 'Judgement', 'damage and stun for the target and everyone around it'),
            ('Battle Banner', 'you and your friends attack faster near the banner', 'Immolation', 'holy fire burns enemies and heals friends')],
    fifth=("Templar's Sky Splitter", 'swords fall in a ring around you'),
    armor=steps(('Paladin', 'paladins:paladin_armor', 'Copper Ingots, Iron Ingots'),
                ('Crusader', 'paladins:crusader_armor', 'Gold Ingots, Iron Ingots, Ghast Tears'),
                ('Netherite Crusader', 'paladins:netherite_crusader_armor', NETH),
                ('Justicar', 'armory_rpgs:justicar_armor', EPIC + "Redeemer's Lost Crystal", '+2 Healing Power', 'Divine Protection is ready 5 s sooner'),
                ('Lightbringer', 'armory_rpgs:lightbringer_armor', EPIC + "Redeemer's Forgotten Crystal", '+5 % Attack Damage', 'Judgement is ready 3 s sooner')),
    root='+0.2 Healing Power',
    passives=[('Redoubt', 'blocking with a shield raises your armor', 'Vengeance', 'critical hits raise your Attack Damage'),
              ('Conviction', 'a roll can reset Blessed Strikes and Flash Heal', 'Blessing of Freedom', 'a roll frees you from slowing effects'),
              ('Ardent Defender', 'below 30 % health you get more maximum health', 'Divine Hammer', 'melee hits throw a hammer that jumps on')])

cls('priest', 'Priest',
    role='The healer. You keep everyone alive, put up shields and punish enemies with holy light.',
    book='Holy Book', power='Healing Power', villager='Monk', chapter='Priest', link=CQ,
    weapons=[('Wand', 'Heal', 'Acolyte, Holy, Diamond, Netherite'), ('Holy Staff', 'Holy Shock', 'Holy, Diamond, Netherite, Ruby')],
    spells=[('Holy Light', 'a beam that heals friends and hurts enemies', 'Levitate', 'rise into the air and float down'),
            ('Circle of Healing', 'heals everyone around you', 'Penance', 'bolts that hurt an enemy and shield friends near it'),
            ('Barrier', 'a dome that keeps enemies, projectiles and magic out', 'Lightwell', 'a well that heals wounded friends')],
    fifth=('Holy Prevention', 'a friend takes less damage for a while'),
    armor=steps(('Priest', 'paladins:priest_robe', 'Wool, Chains'),
                ('Prior', 'paladins:prior_robe', 'Wool, Gold Ingots, Ghast Tears'),
                ('Netherite Prior', 'paladins:netherite_prior_robe', NETH),
                ('Avatar', 'armory_rpgs:avatar_robe', EPIC + "Redeemer's Lost Crystal", '+10 % Healing Power', 'Circle of Healing heals 10 % more'),
                ('Absolution', 'armory_rpgs:absolution_robe', EPIC + "Redeemer's Forgotten Crystal", '+5 % Spell Haste', 'Penance has 5 % more Critical Chance')),
    root='+1 % Healing Power',
    passives=[('Healing Focus', 'your heals make the next ones stronger', "Incanters' Cadence", 'spell hits can raise your Spell Haste'),
              ('Fade', 'after a roll, monsters lose interest in you', 'Divine Favor', 'after a roll, your next spell can be a sure critical'),
              ('Pain Suppression', 'healing someone below 30 % health also protects them', 'Celestial Orbs', 'criticals and heals give you orbs that hurt attackers')])

# ---------------------------------------------------------------- Wizards
WR = ('Wizard', 'wizards:wizard_robe', 'Wool, Lapis Lazuli')
cls('arcane', 'Arcane Wizard',
    role='Raw damage on one target. Arcane Blast builds up **Arcane Charges**, each of them gives +15 % Arcane Spell Power. Arcane Beam and Falling Star use them all up.',
    book='Tome of Arcane', power='Arcane Spell Power', villager='Wizard Merchant', chapter='Arcane Wizard', link=CQ,
    weapons=[('Wizard Staff', 'Arcane Blast, Pyroblast, Frostbolt or Lightning Bolt', 'one staff for the start'),
             ('Arcane Wand', 'Arcane Bolt', 'Arcane, Netherite'), ('Arcane Staff', 'Arcane Blast', 'Arcane, Netherite, Crystal')],
    spells=[('Arcane Missiles', 'a stream of piercing bolts', 'Arcane Explosion', 'damage all around you'),
            ('Arcane Beam', 'a strong beam that uses up your Arcane Charges', 'Arcane Barrage', 'emitters behind you shoot along'),
            ('Blink', 'teleport forward', 'Evocation', 'faster casts and more criticals, but you take more damage')],
    fifth=('Falling Star', 'a star from the sky, uses up your Arcane Charges'),
    armor=steps(WR, ('Arcane', 'wizards:arcane_robe', 'Wool, Ender Pearls'), ('Netherite Arcane', 'wizards:netherite_arcane_robe', NETH),
                ('Astral', 'armory_rpgs:astral_robe', EPIC + "Conqueror's Lost Crystal", '+10 % Arcane Spell Power', 'Arcane Beam hits 2 more times'),
                ('Tempest', 'armory_rpgs:tempest_robe', EPIC + "Conqueror's Forgotten Crystal", '+5 % Spell Haste', 'the emitters of Arcane Barrage last 5 s longer')),
    root='+1 % Arcane Spell Power',
    passives=[('Fissile Magic', 'hits can cause a small explosion', 'Arcane Radiance', 'hits can heal you'),
              ('Arcane Trap', 'a roll leaves a trap behind', 'Phase Shift', 'a roll makes you invulnerable for a moment'),
              ('Presence of Mind', 'Blink and Evocation can make your next spell instant', 'Arcane Ward', 'spells can give you a shield')])

cls('fire', 'Fire Wizard',
    role='Fire for whole groups. Big explosions, burning ground and summoned hydras.',
    book='Tome of Fire', power='Fire Spell Power', villager='Wizard Merchant', chapter='Fire Wizard', link=CQ,
    weapons=[('Novice Wand', 'Scorch', 'one wand for the start'), ('Wizard Staff', 'Arcane Blast, Pyroblast, Frostbolt or Lightning Bolt', 'one staff for the start'),
             ('Fire Wand', 'Fireball', 'Fire, Netherite'), ('Fire Staff', 'Pyroblast', 'Fire, Netherite, Ruby')],
    spells=[('Fire Breath', 'burn everything in front of you', 'Flame Slash', 'a wave of fire that grows while you charge it'),
            ('Meteor', 'a meteor hits the target and its surroundings', 'Firestorm', 'fire all around you'),
            ('Wall of Flames', 'a wall that burns whoever walks through', 'Fire Hydra', 'hydra heads fight for you')],
    fifth=('Flamerush', 'rush forward and leave a trail of fire'),
    armor=steps(WR, ('Fire', 'wizards:fire_robe', 'Wool, Blaze Powder'), ('Netherite Fire', 'wizards:netherite_fire_robe', NETH),
                ('Scarlet', 'armory_rpgs:scarlet_robe', EPIC + "Conqueror's Lost Crystal", '+10 % Fire Spell Power', 'Meteor has 5 % more Critical Chance'),
                ('Smouldering', 'armory_rpgs:smouldering_robe', EPIC + "Conqueror's Forgotten Crystal", '+5 % Spell Critical Chance', 'Firestorm reaches 1 block further')),
    root='+1 % Fire Spell Power',
    passives=[('Scorching Flames', 'targets take more and more fire damage', 'Hot Impact', 'hits can stun'),
              ('Flame Trap', 'a roll leaves a fire trap behind', 'Blazing Speed', 'a roll can make you faster'),
              ('Eruption', 'when you get hit, you can explode', 'Flame Ward', 'spells can give you a shield that burns attackers')])

cls('frost', 'Frost Wizard',
    role='Control. You slow and freeze enemies, and frozen enemies take more frost damage.',
    book='Tome of Frost', power='Frost Spell Power', villager='Wizard Merchant', chapter='Frost Wizard', link=CQ,
    weapons=[('Wizard Staff', 'Arcane Blast, Pyroblast, Frostbolt or Lightning Bolt', 'one staff for the start'),
             ('Frost Wand', 'Frost Shard', 'Frost, Netherite'), ('Frost Staff', 'Frostbolt', 'Frost, Netherite, Smaragdant')],
    spells=[('Frost Nova', 'freeze everyone around you', 'Frost Spikes', 'a line of spikes that freezes'),
            ('Frost Shield', 'blocks attacks, but slows you down', 'Ice Lance', 'a lance that pierces everything in its path'),
            ('Blizzard', 'ice rains down on an area', 'Frost Elemental', 'an elemental fights for you')],
    fifth=('Ray of Frost', 'a cold beam that slowly freezes the target'),
    armor=steps(WR, ('Frost', 'wizards:frost_robe', 'Wool, Prismarine Shards'), ('Netherite Frost', 'wizards:netherite_frost_robe', NETH),
                ('Glacier', 'armory_rpgs:glacier_robe', EPIC + "Vanquisher's Lost Crystal", '+10 % Frost Spell Power', 'Frost Shield also removes a harmful effect'),
                ('Rimeweave', 'armory_rpgs:rimeweave_robe', EPIC + "Vanquisher's Forgotten Crystal", '+10 % Spell Critical Damage', 'Ice Lance deals 25 % more Critical Damage')),
    root='+1 % Frost Spell Power',
    passives=[("Winter's Chill", 'targets take more damage from frost criticals', 'Frostbite', 'hits can freeze'),
              ('Frost Trap', 'a roll leaves a freezing trap behind', 'Arctic Reflex', 'after a roll, your next spell can be instant'),
              ('Cold Snap', 'when you get hit, your frost cooldowns can reset', 'Frost Ward', 'spells can give you a shield that slows attackers')])

# ---------------------------------------------------------------- My classes
cls('stormcaller', 'Stormcaller',
    role='Lightning that jumps from enemy to enemy, fast and loud. Its hits can **shock**: the target takes more lightning damage and is stunned for a moment, bosses are slowed instead. Strong against groups, weaker against a single target.',
    book='Tome of Lightning', power='Lightning Spell Power and Shock Chance', villager='Wizard Merchant', chapter='Stormcaller', link=CQ,
    weapons=[('Wizard Staff', 'Arcane Blast, Pyroblast, Frostbolt or Lightning Bolt', 'one staff for the start'),
             ('Lightning Wand', 'Spark', 'Lightning, Netherite'), ('Lightning Staff', 'Lightning Bolt', 'Lightning, Netherite, Amber')],
    spells=[('Chain Lightning', 'a bolt that jumps through a group', 'Lightning Nova', 'stun and push back everyone around you'),
            ('Static Shield', 'attackers get struck back, you take less damage', 'Lightning Strike', 'a bolt from the sky'),
            ('Thunderstorm', 'a storm cloud strikes every second', 'Storm Elemental', 'an elemental fights for you')],
    armor=steps(('Wizard', 'wizards:wizard_robe', 'Wool, Lapis Lazuli'),
                ('Lightning', 'stormcaller:lightning_robe', 'Wool, Copper Ingots'), ('Netherite Lightning', 'stormcaller:netherite_lightning_robe', NETH),
                ('Fulgurite', 'stormcaller:fulgurite_robe', "Smithing Table: Stormbringer Upgrade + Stormbringer's Lost Crystal", '+10 % Lightning Spell Power', 'Chain Lightning jumps once more and deals 10 % more damage'),
                ('Stormweave', 'stormcaller:stormweave_robe', "Smithing Table: Stormbringer Upgrade + Stormbringer's Forgotten Crystal", '+5 % Shock Chance', 'Thunderstorm lasts 2 s longer and is 1 block wider')),
    note='The Wizard Robe also gives +80 % Lightning Spell Power. Everything else about the class is in the [wiki of Stormcaller](https://github.com/Drehverschluss/Stormcaller/wiki): [all spells with their values](https://github.com/Drehverschluss/Stormcaller/wiki/Spells), [Shock](https://github.com/Drehverschluss/Stormcaller/wiki/Shock), [jewelry and relics](https://github.com/Drehverschluss/Stormcaller/wiki/Jewelry-and-Relics).',
    root='+1 % Lightning Spell Power',
    passives=[('Forked Spark', 'hits can jump to one more enemy', 'Galvanic Rush', 'hits can make you faster'),
              ('Static Trap', 'a roll leaves an electric field behind', 'Charged Roll', 'after a roll, your next hit is sure to shock'),
              ('Eye of the Storm', 'a cast can make your next spell instant', 'Storm Ward', 'a cast can give you a shield that shocks attackers')])

cls('blightcaller', 'Blightcaller',
    role='A hexer who lays **curses** on enemies and lets them rot. Every different curse on a target raises its curse level (up to 3), and several spells hit harder for it. Strong against bosses and in long fights, slow against small monsters.',
    book='Tome of Blight', power='Soul Spell Power and Curse Duration', villager='Wizard Merchant', chapter='Blightcaller', link=CQ,
    weapons=[('Wand', 'Hex Bolt', 'Blightcaller, Blight, Netherite, Dragonbone'), ('Grimoire', 'Blight Burst', 'Blightcaller, Blight, Netherite, Dragonbone')],
    spells=[('Soul Rot', 'a long curse with damage every second', 'Enfeeble', 'the target takes more damage from everything'),
            ('Gravebind', 'chains hold everyone around you', 'Drain Soul', 'a beam that hurts the target and heals you'),
            ('Pestilence', 'a plague that spreads from enemy to enemy', 'Last Rites', 'all your curses go off at once')],
    armor=steps(('Blightcaller', 'blightcaller:blightcaller_robe', 'Wool, Amethyst Shards'),
                ('Blight', 'blightcaller:blight_robe', 'Wool, Soul Sand or Soul Soil'), ('Netherite Blight', 'blightcaller:netherite_blight_robe', NETH),
                ('Blightspore', 'blightcaller:blightspore_robe', "Smithing Table: Gravemother Upgrade + Gravemother's Spore Crystal", '+5 % Curse Duration', 'Pestilence infects one more enemy and deals 10 % more damage'),
                ('Hexbinder', 'blightcaller:hexbinder_robe', "Smithing Table: Gravemother Upgrade + Gravemother's Bone Crystal", '+10 % Soul Spell Power', 'Last Rites deal 10 % more damage and are ready 3 s sooner')),
    note='Everything else about the class is in the [wiki of Blightcaller](https://github.com/Drehverschluss/Blightcaller/wiki): [all spells with their values](https://github.com/Drehverschluss/Blightcaller/wiki/Spells), [Curses](https://github.com/Drehverschluss/Blightcaller/wiki/Curses), [jewelry and relics](https://github.com/Drehverschluss/Blightcaller/wiki/Jewelry-and-Relics).',
    root='+1 % Soul Spell Power',
    passives=[('Soul Migration', 'when a cursed enemy dies, its curses move on', 'Deepening Rot', 'curses grow stronger with every tick'),
              ('Blightbloom', 'cursed enemies burst when they die', 'Vengeful Hex', 'enemies that hit you are enfeebled'),
              ('Infectious Curses', 'curses can jump to one more enemy', 'Coup de Grace', 'more curse damage below 30 % health')])

# ---------------------------------------------------------------- More RPG Classes
cls('berserker', 'Berserker',
    role='A huge axe and pure anger. **Rage** builds up in stacks (Wild Rage gives up to 10), makes you faster and lets you deal more damage the less health you have.',
    book='Ancient Rune Tome', power='Attack Damage and Rage Power', chapter='Berserker', link=CM,
    weapons=[('Raid Axe', 'Decapitate', 'Flint, Stone, Iron, Gold, Diamond, Netherite, then Ruby or Aeternium')],
    spells=[('Wild Rage', 'every hit builds up Rage for a while', 'Apprehend', 'pull enemies to you and lower their armor'),
            ('Bloody Strike', 'a strong hit that costs you health and gives absorption', 'Outrage', 'removes harmful effects and raises your damage'),
            ('Blood Reckoning', 'absorption for the health you are missing', 'Northerners Guillotine', 'leap at the target, stronger against weakened enemies')],
    armor=steps(('Wildling', 'berserker_rpg:wildling', 'Wolf Fur, Leather, Chains'),
                ('Northling', 'berserker_rpg:northling', 'Bear Fur, Leather, Chains'),
                ('Netherite Northling', 'berserker_rpg:netherite_northling', NETH),
                ('Norse Warlord', 'berserker_rpg:warlord', EPIC + "Ravager's Lost Crystal", '+5 % Attack Damage', 'Bloody Strike deals 10 % more damage')),
    root='+1 % Rage Power',
    passives=[('Cleave', "hits can deal extra damage based on the target's health", 'Bloodfrenzy', 'hits on bleeding targets raise your damage'),
              ('Spinning Slash', 'you slash while you roll', 'Burst of Aggression', 'a roll in Rage makes you faster and angrier'),
              ('Ragnarok', 'shake off harmful effects and run faster', 'Undying Rage', 'survive a deadly hit')])

cls('forcemaster', 'Forcemaster',
    role='A monk who fights with fists full of arcane force. Nen Sphere gives you **Arcane Overflow**, which adds arcane damage to your punches, and your last skills use it up.',
    book='Force Mastery', power='Attack Damage and Arcane Spell Power', chapter='Forcemaster', link=CM,
    weapons=[('Knuckle', 'Burstcrack', 'Wooden, Stone, Iron, Gold, Diamond, Netherite, then Ruby or Aeternium')],
    spells=[('Stonehand', 'punches can stun', 'Baraqijal Esna', 'a bolt that makes the target weak to arcane magic'),
            ('Belial Smashing', 'charge through all enemies in your path', 'Nen Sphere', 'a beam you charge up, gives Arcane Overflow'),
            ('Asalraalaikum', 'one devastating punch, uses up Arcane Overflow', 'Sonic Hand', 'five very fast punches, uses up Arcane Overflow')],
    armor=steps(('Oriene', 'forcemaster_rpg:oriene', 'Cobblestone, Leather, Wool'),
                ('Phasleb', 'forcemaster_rpg:phasleb', 'Leather, Amethyst Shards, Gold Ingots'),
                ('Aken', 'forcemaster_rpg:aken', NETH),
                ('Billporon', 'forcemaster_rpg:billporon', EPIC + "Ascetic's Lost Crystal", '+10 % Arcane Spell Power', 'Belial Smashing is ready 3 s sooner')),
    root='+1 % Arcane Power Fuse',
    passives=[('Blood Fists', 'punches can make the target bleed', 'Force Release', 'arcane hits raise Spell Haste and Critical Chance'),
              ('Flying Fists', 'a roll makes you punch faster', 'Calm Mind', 'a roll can shorten your arcane cooldowns'),
              ("Sury's Tenacity", 'below 30 % health you get faster and immune to harmful effects', "Sury's Grace", 'casting can raise your arcane power')])

cls('bard', 'Bard',
    role='Music as a weapon. You make your friends stronger and your enemies weaker, with a blade or an instrument.',
    book="Bard's Stories", power='Arcane Spell Power and Healing Power', villager='Luthier', chapter='Bard', link=CM,
    weapons=[('Rapier', 'Puncture', 'Iron, Golden, Diamond, Netherite, then Ruby or Aeternium'),
             ('Lute', "Troubadour's Minuet or Wanderer's Minuet", 'Wooden, Diamond, Netherite, Ruby'),
             ('Lyre', "Nature's Minne or Song of Celerity", 'Golden, Diamond, Netherite, Aeternium'),
             ('Harp Crossbow', '', 'Harp, Netherite, Ruby')],
    spells=[('Magical Ballad', 'hurts a line of enemies and strengthens friends', 'Vicious Mockery', 'insult a target until it is weaker and angry at you'),
            ("Warden's Paean", 'removes the next harmful effects', 'Encore', 'damage around you and shorter cooldowns for friends'),
            ("Army's Paeon", 'a buff for the whole group that grows in the fight', 'Crescendo', 'stun everyone in a line')],
    armor=steps(('Entertainer', 'bards_rpg:entertainer_garb', 'Leather, Wool, Purple Dye, Feather'),
                ('Troubadour', 'bards_rpg:troubadour_garb', 'Rabbit Hide, Gold Ingots, Wool'),
                ('Netherite Troubadour', 'bards_rpg:netherite_troubadour_garb', NETH),
                ('Storyteller', 'bards_rpg:storyteller_garb', EPIC + "Virtuoso's Lost Crystal", '+5 % Arcane Spell Power and Healing Power', 'Encore reaches 2 blocks further')),
    root='+1 % Speed',
    passives=[('Charismatic Performance', 'giving effects can raise your healing and Spell Haste', 'Irresistible Dance', 'damage has a small chance to stun'),
              ('Jolly Time', 'a roll can leave a zone that speeds up and heals friends', 'Dancing Feet', 'a roll can make you run and jump much better'),
              ('Melodic Protection', 'helping friends can block the next hit on you', 'Countercharm', 'damage can turn the target against its friends')])

ELEM = 'Before the real sets there is a cheap **Elemental Apprentice Robe** (Wool and Elemental Essence). It is a start for all three elements, but it has no upgrade.'
cls('aqua', 'Aqua Wizard',
    role='Water that heals your friends and drowns your enemies. The most supportive of the elemental wizards.',
    book='Tome of Water', power='Water Spell Power', chapter='Aqua Wizard', link=CM,
    weapons=[('Kelp Wand', 'Splash', 'a cheap start without upgrades'), ('Aqua Wand', 'Splash', 'Aqua, Netherite'), ('Aqua Staff', 'Water Whip', 'Aqua, Netherite, Crystal')],
    spells=[('Bubble Beam', 'a cone that hurts enemies and heals friends', 'Waterballs', 'several balls of water'),
            ('Springwater', 'heals friends and hurts enemies around you', 'Hydro Beam', 'a strong beam of water'),
            ('Healing Rain Cloud', 'a cloud that heals friends and hurts enemies', 'Tidal Wave', 'a wave that rolls back and forth')],
    armor=steps(('Elemental Apprentice', 'elemental_wizards_rpg:elemental', 'Wool, Elemental Essence'),
                ('Aqua', 'elemental_wizards_rpg:kelp', 'Wool, Kelp, Prismarine Crystals'), ('Netherite Aqua', 'elemental_wizards_rpg:netherite_kelp', NETH),
                ('Ocean', 'elemental_wizards_rpg:ocean_robe', EPIC + "Warden's Lost Crystal", '+10 % Water Spell Power', 'the healing of Springwater lasts 2 s longer')),
    root='+1 % Water Spell Power',
    passives=[('Second Wave', 'casts send a wave along the ground', 'Hydration', 'heals keep healing for a while'),
              ('Splashdown', 'a roll pushes enemies back', 'Soothing Mist', 'a roll can leave mist that removes harmful effects'),
              ('Torrent', 'below 30 % health your water magic gets much stronger', 'Calming Flow', 'hits and heals can shorten your cooldowns')])

cls('terra', 'Terra Wizard',
    role='Stone and weight. You are slower than others, but you trap enemies, protect your friends and are hard to bring down.',
    book='Tome of Earth', power='Earth Spell Power', chapter='Terra Wizard', link=CM,
    weapons=[('Clay Wand', 'Stone Throw', 'a cheap start without upgrades'), ('Terra Wand', 'Stone Throw', 'Terra, Netherite'), ('Terra Staff', 'Stone Spear', 'Terra, Netherite, Ruby')],
    spells=[('Stone Flesh', 'stone armor for you and your friends', 'Impale', 'a sharp stone holds one target'),
            ('Terra Circle', 'a ring of stone locks enemies in', 'Shattering Stone', 'a stone that bursts into fragments'),
            ('Earthquake', 'hits everything on the ground, grows while you charge it', 'Earth Golem', 'a golem fights for you')],
    armor=steps(('Elemental Apprentice', 'elemental_wizards_rpg:elemental', 'Wool, Elemental Essence'),
                ('Terra', 'elemental_wizards_rpg:dripstone', 'Wool, Pointed Dripstone, Dripstone Block'), ('Netherite Terra', 'elemental_wizards_rpg:netherite_dripstone', NETH),
                ('Mountain', 'elemental_wizards_rpg:mountain_robe', EPIC + "Warden's Lost Crystal", '+10 % Earth Spell Power', 'Terra Circle lasts 2 s longer')),
    root='+1 % Earth Spell Power',
    passives=[('Earthen Blessing', 'hits can raise your armor', 'Serrated Stones', 'extra damage on targets with a harmful effect'),
              ('Difficult Terrain', 'a roll can leave ground that slows and hurts', 'Seismic Entry', 'a roll can knock enemies up'),
              ('Stone Heart', 'spells can absorb a lot of damage', 'Aftershock', 'when you get hit, the ground can strike back')])

cls('wind', 'Wind Wizard',
    role='Throw enemies into the air and hit them while they are helpless. Lots of control and strong combos on one target.',
    book='Tome of Wind', power='Air Spell Power', chapter='Wind Wizard', link=CM,
    weapons=[('Feather Wand', 'Gust', 'a cheap start without upgrades'), ('Wind Wand', 'Gust', 'Wind, Netherite'), ('Wind Staff', 'Air Cutter', 'Wind, Netherite, Aeternium')],
    spells=[('Aeroblast', 'a blast that throws enemies up', 'Twister', 'a whirlwind that circles around'),
            ('Updraft', 'lift enemies up, they are vulnerable in the air', 'Windfield', 'a field of wind that hurts and slows'),
            ('Tornado', 'pulls enemies in and lifts them', 'Storm Draft', 'bursts of air that stun')],
    armor=steps(('Elemental Apprentice', 'elemental_wizards_rpg:elemental', 'Wool, Elemental Essence'),
                ('Wind', 'elemental_wizards_rpg:wind', 'Wool, Wind Charges, Gold Ingot'), ('Netherite Wind', 'elemental_wizards_rpg:netherite_wind', NETH),
                ('Hurricane', 'elemental_wizards_rpg:hurricane_robe', EPIC + "Warden's Lost Crystal", '+10 % Air Spell Power', 'Updraft has 5 % more Critical Chance')),
    root='+1 % Air Spell Power',
    passives=[('Impetus', 'hits can raise your Spell Haste', 'Eye of the Storm', 'weak targets take more criticals'),
              ('Tailwind', 'a roll can leave wind that makes you faster', 'Strongwind', 'a roll can call a twister that hunts enemies'),
              ('Air Bubble', 'spells can give you a shield that pushes attackers away', 'Wind Flurry', 'casts shoot extra piercing winds')])

# ---------------------------------------------------------------- Archer Expansion
BOWS = [('Bows, crossbows and spears', '', 'the same as the Archer')]
cls('war_archer', 'War Archer',
    role='An archer in heavy armor who holds the line with fire and explosions.',
    book='War Archery Instructions', power='Ranged Damage', chapter='ArcherExpansion', link=CM, weapons=BOWS,
    spells=[('Dual Shot', 'two arrows at once', 'Smoldering Arrow', 'your next shot explodes and burns'),
            ('Point-Blank Shot', 'the closer the target, the further it flies', 'Explosive Barrel', 'a barrel that blows up near enemies'),
            ('Pin Down', 'the target cannot move or jump', 'Scorched Earth', 'sets a line of ground on fire')],
    armor=steps(None, ('Bowman', 'archers_expansion:war_archer', 'Chains, Leather, Netherite Scrap, Iron Ingot'),
                ('Netherite Bowman', 'archers_expansion:netherite_war_archer', NETH),
                ('Sentinel Archer', 'archers_expansion:sentinel_archer', EPIC + "General's Lost Crystal", '+5 % Ranged Damage', 'Point-Blank Shot deals 10 % more damage')),
    root='+1 % Ranged Damage',
    passives=[('Bombardment', 'burning targets explode', 'Protector of the Tower', 'hits can raise your armor'),
              ('Reloading', 'a roll recharges Smoldering Arrow', 'Reposition', 'a roll can remove a harmful effect'),
              ('Rapid Fire', 'a chance to shoot 4 more arrows', 'Last Stand', 'below 30 % health you shoot faster and take less damage')])

cls('deadeye', 'Deadeye',
    role='A sneaky marksman with poison, decoys and very fast shots.',
    book="Deadeye's List", power='Ranged Damage and Draw Speed', chapter='ArcherExpansion', link=CM, weapons=BOWS,
    spells=[('Fast Shot', 'your next shots make you draw faster', 'Bouncing Arrow', 'an arrow that jumps between targets'),
            ('Disabling Shot', 'shoot, slow the target and jump back', 'Venom Cask', 'a poison cloud where it lands'),
            ('Choking Gas', 'a cloud of poison gas', 'Alter Ego', 'exploding decoys while you turn invisible')],
    armor=steps(None, ('Deadeye', 'archers_expansion:deadeye', 'Hardened Leather, Rabbit Hide, Gold Ingots, Spider Eyes'),
                ('Netherite Deadeye', 'archers_expansion:netherite_deadeye', NETH),
                ('Bounty Hunter', 'archers_expansion:bounty_hunter', EPIC + "General's Lost Crystal", '+5 % Ranged Damage', 'Disabling Shot lasts 2 s longer')),
    root='+1 % Draw Speed',
    passives=[('Barbed Arrows', 'arrows can make the target bleed', 'Withdraw', 'arrows can heal you and remove a harmful effect'),
              ('Poison Bomb', 'a roll can leave poison gas behind', 'Smoke Bomb', 'a roll can leave smoke that blinds enemies'),
              ('Heartseeker', 'arrows can deal more damage to wounded targets', 'Shadow Refuge', 'below 35 % health you heal and turn invisible')])

cls('tundra_hunter', 'Tundra Hunter',
    role='An archer of the cold. Your arrows frost and freeze the prey, and a polar bear hunts with you.',
    book='Tundric Hunting', power='Ranged Damage and Frost Spell Power', chapter='ArcherExpansion', link=CM, weapons=BOWS,
    spells=[('Frozen Shot', 'your next shots slow and freeze', 'Frozen Pact', 'more damage the colder the target is'),
            ('Arctic Volley', 'eight icy arrows', 'Frozen Fusillade', 'ice slows enemies and speeds up friends'),
            ('Enchanted Crystal Arrow', 'a big arrow that stuns and freezes', 'Polar Bearward', 'a polar bear fights for you')],
    armor=steps(None, ('Tundra', 'archers_expansion:tundra_hunter', 'Bear Fur, Prismarine Shards, Hardened Leather'),
                ('Netherite Tundra', 'archers_expansion:netherite_tundra_hunter', NETH),
                ('Polar Stalker', 'archers_expansion:polar_stalker', EPIC + "Ravager's Lost Crystal", '+2 Frost Spell Power', 'Arctic Volley is ready 3 s sooner')),
    root='+0.2 Frost Spell Power',
    passives=[('Hail', 'arrows can bring down icicles', 'Frozen Prey', 'hits on frosted targets heal you'),
              ("Winter's Cloak", 'after a roll, attackers can freeze', 'Terrain Mastery', 'a roll can make you immune to harmful effects'),
              ('Icy Rebirth', 'kills can leave icicles on the ground', 'Hunting Fever', 'hits can make you run and draw faster')])

GROUPS = [
    ('Fighters, archers and healers', 'These five come from the RPG Series.', ['warrior', 'rogue', 'archer', 'paladin', 'priest']),
    ('Wizards', 'These three come from the RPG Series as well. They share the Wizard Staff and the Wizard Robe as their start, and so does my Stormcaller.', ['arcane', 'fire', 'frost']),
    ('My own classes', 'I made these two classes myself. Both work with everything the RPG Series has to offer.', ['stormcaller', 'blightcaller']),
    ('More RPG Classes', 'These six come from the More RPG Classes mods.', ['berserker', 'forcemaster', 'bard', 'aqua', 'terra', 'wind']),
    ('Archer Expansion', 'Three ways to specialize as an Archer, each with its own book, armor and path in the skill tree. They use the weapons of the Archer, and their own armor starts at step 2, so wear the Archer set before.', ['war_archer', 'deadeye', 'tundra_hunter']),
]


def render(c):
    out = [c['role'], '']
    out += [f"- **Spell book:** {c['book']}", f"- **Gets stronger with:** {c['power']}"]
    if c.get('villager'):
        out.append(f"- **Villager:** {c['villager']}")
    out += [f"- **Quest chapter:** [{c['chapter']}](../start/{c['link']})", '']
    if any(w[1] for w in c['weapons']):
        out += ['**Weapons**', '', '| Weapon | Right-click | Tiers |', '|---|---|---|']
        out += [f"| {w} | {s or '-'} | {t} |" for w, s, t in c['weapons']]
    else:
        out += [f"**Weapons:** {c['weapons'][0][0]}, {c['weapons'][0][2]}."]
    out += ['', '**Spells of the book**, one per tier', '', '| Tier | Either | Or |', '|---:|---|---|']
    for tier, (a, at, b, bt) in zip((2, 3, 4), c['spells']):
        out.append(f'| {tier} | **{a}:** {at} | **{b}:** {bt} |')
    if c.get('fifth'):
        out.append(f"| 5 | **{c['fifth'][0]}:** {c['fifth'][1]} | |")
    out += ['', '**Armor**, values of the full set', '', '| Step | Set | Armor | Full set | Made from |', '|---|---|---:|---|---|']
    bonus = []
    for step, name, sid, made, *b in c['armor']:
        points, text = armor(sid)
        out.append(f'| {step} | {name} | {points} | {text} | {made} |')
        if b:
            bonus.append((name, *b))
    out += ['', '| Set of step 4 | 2 pieces | 4 pieces |', '|---|---|---|']
    out += [f'| {n} | {two} | {four} |' for n, two, four in bonus]
    if c.get('note'):
        out += ['', c['note']]
    out += ['', f"**Skill tree:** the root and each boost give {c['root']}. The passives are:", '', '| | Either | Or |', '|---|---|---|']
    for i, (a, at, b, bt) in enumerate(c['passives'], 1):
        out.append(f'| {i} | **{a}:** {at} | **{b}:** {bt} |')
    return out


lines = [START, '']
for title, intro, keys in GROUPS:
    lines += [f'### {title}', '', intro, '']
    for k in keys:
        lines += [f'=== "{CLASSES[k]["name"]}"', '']
        lines += [('    ' + l) if l else '' for l in render(CLASSES[k])]
        lines.append('')
lines.append(END)
page = open(PAGE, encoding='utf-8').read()
new = re.sub(re.escape(START) + '.*?' + re.escape(END), lambda m: '\n'.join(lines), page, flags=re.S)
open(PAGE, 'w', encoding='utf-8', newline='\n').write(new)
print(len(CLASSES), 'classes written')
