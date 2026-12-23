# Writes the unique tables of docs/progression/rarities.md between the comments "unique weapons" and "unique jewelry".
# Usage: python -X utf8 tools/gen_uniques.py "<pack instance>"
# Stats: config/jewelry/items_v8.json, additional_rpg_jewelry/items_v3.json, stormcaller + blightcaller/trinkets.json, arsenal/equipment_v2.json.
# Item list: BTL_UNIQUE_IDS in kubejs/server_scripts/pack/boss_tier_loot.js. Names: lang files in the jars.
# The passives of the weapons are written by hand (Arsenal 1.5.0, 18.12.2026), no config has them. A new unique weapon needs its line here.
import glob, json, os, re, sys, zipfile
I = sys.argv[1]
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'progression', 'rarities.md')
names = {}
for jar in glob.glob(os.path.join(glob.escape(I), 'mods', '*.jar')):
    if not re.match(r'(arsenal|jewelry|additional_rpg|stormcaller|blightcaller|bards_rpg|berserker_rpg|forcemaster_rpg|elemental_wizards)', os.path.basename(jar)): continue
    z = zipfile.ZipFile(jar)
    for n in z.namelist():
        if re.fullmatch(r'assets/[^/]+/lang/en_us\.json', n): names.update(json.loads(z.read(n).decode('utf-8-sig')))
RUNES = {'additional_rpg_jewelry:unique_rage_ring'}  # name is written in runes, no font on the page shows it nicely
def name(i): return names['item.' + i.replace(':', '.')].strip()
js = open(os.path.join(I, 'kubejs/server_scripts/pack/boss_tier_loot.js'), encoding='utf8').read()
ids = re.findall(r"'([^']+)'", re.search(r'BTL_UNIQUE_IDS = \[(.*?)\]', js, re.S).group(1))
cfg = lambda p: json.load(open(os.path.join(I, 'config', p), encoding='utf8'))

E = {'exploding_melee': 'Hits can cause a fiery explosion', 'radiance_melee': 'Hits can heal you and your friends nearby', 'rampaging_melee': 'Defeated enemies raise your damage for a while, stacks',
 'slowing_melee': 'Hits can slow the movement and attacks of the target', 'leeching_melee': 'Defeated enemies heal you', 'sundering_melee': 'Hits can lower the armor of the target',
 'wither_melee': 'Hits can cause strong Wither', 'flame_cloud_melee': 'Hits can set the ground around the target on fire', 'shockwave_melee': 'The last hit of a combo sends a shockwave forward',
 'swirling_melee': 'The last hit of a combo hits everyone around you', 'stunning_melee': 'Hits can stun the target', 'poison_cloud_melee': 'Hits can create a cloud of poison',
 'guarding_strike_melee': 'Defeated enemies lower the damage you and your friends take for a while',
 'flame_cloud_ranged': 'Arrows can set the ground around the target on fire', 'poison_cloud_ranged': 'Arrows can create a cloud of poison', 'bonus_shot_ranged': 'Arrows can shoot one more arrow',
 'radiance_ranged': 'Arrows can heal you and your friends nearby', 'wither_ranged': 'Arrows can cause strong Wither', 'rampaging_ranged': 'Defeated enemies raise your damage for a while, stacks',
 'spiked_shield': 'Blocking can hurt the attacker', 'guarding_shield': 'Blocking can lower the damage you take for a while', 'unyielding_shield': 'Blocking gives you knockback resistance and armor toughness for a while',
 'cooldown_shot_spell': 'Spell crits can reset your cooldowns', 'chain_reaction_spell': 'Spell crits launch a projectile that jumps on', 'flame_cloud_spell': 'Spells can set the ground around the target on fire',
 'leeching_spell': 'Defeated enemies heal you', 'shockwave_area_spell': 'Damaging spells with a long cooldown send shockwaves around you', 'frost_cloud_spell': 'Spells can create a freezing zone around the target',
 'rampaging_spell': 'Defeated enemies raise your spell crit chance for a while, stacks', 'radiance_spell': 'Casting can heal you and your friends nearby', 'guardian_heal': 'Healing someone below half health also gives them a shield',
 'cooldown_heal': 'Healing someone below half health can reset your cooldowns',
 'duelists_focus': 'Hits can mark a target: you deal 25 % more damage to it, and all others deal 25 % less to you', 'melody_of_the_meteor': 'Spells can call ruby meteorites down on the target',
 'spellthief': 'Spells can steal good effects and cast a spell of the target', 'eclipse_mantle': 'Your buffs can heal a friend and raise their evasion', 'lightning_strike_ranged': 'Arrows can call a lightning strike',
 'starshots': 'Arrows can get extra magic damage for a while, but you draw slower', 'carve_melee': 'Hits can lower the armor of the target and raise the damage it takes, stacks', 'lightning_strike_melee': 'Hits can call a lightning strike',
 'elemental_avatar': 'Damaging spells can trigger an extra effect of the elements', 'nen_focus': 'Enemies you defeat with spells let your attacks build up Arcane Overflow',
 'stormbringer': 'Casts Lightning Bolt and Ball Lightning. Hits on a shocked enemy can call a bolt from the sky', 'bone_spike': 'Hex Bolt can call a bone spike from the ground', 'grave_mould': 'Blight Burst leaves grave mould on the ground'}
P = dict(l.split() for l in '''unique_claymore_1 exploding_melee
unique_claymore_2 radiance_melee
unique_claymore_sw rampaging_melee
unique_dagger_1 slowing_melee
unique_dagger_2 leeching_melee
unique_dagger_sw sundering_melee
unique_double_axe_1 leeching_melee
unique_double_axe_2 wither_melee
unique_double_axe_sw rampaging_melee
unique_glaive_1 flame_cloud_melee
unique_glaive_2 shockwave_melee
unique_glaive_sw swirling_melee
unique_hammer_1 shockwave_melee
unique_hammer_2 exploding_melee
unique_hammer_sw radiance_melee
unique_heavy_crossbow_1 flame_cloud_ranged
unique_heavy_crossbow_2 poison_cloud_ranged
unique_heavy_crossbow_sw bonus_shot_ranged
unique_longbow_1 radiance_ranged
unique_longbow_2 wither_ranged
unique_longbow_sw rampaging_ranged
unique_longsword_sw sundering_melee
unique_mace_1 sundering_melee
unique_mace_2 stunning_melee
unique_mace_sw guarding_strike_melee
unique_shield_1 spiked_shield
unique_shield_2 guarding_shield
unique_shield_sw unyielding_shield
unique_sickle_1 poison_cloud_melee
unique_sickle_2 exploding_melee
unique_sickle_sw swirling_melee
unique_spear_1 slowing_melee
unique_spear_2 stunning_melee
unique_spear_sw leeching_melee
unique_staff_damage_1 cooldown_shot_spell
unique_staff_damage_2 chain_reaction_spell
unique_staff_damage_3 flame_cloud_spell
unique_staff_damage_4 leeching_spell
unique_staff_damage_5 shockwave_area_spell
unique_staff_damage_6 frost_cloud_spell
unique_staff_damage_sw rampaging_spell
unique_staff_heal_1 radiance_spell
unique_staff_heal_2 guardian_heal
unique_staff_heal_sw cooldown_heal
unique_rapier_0 radiance_melee
unique_rapier_1 duelists_focus
unique_lute_0 melody_of_the_meteor
unique_lute_1 spellthief
unique_lyre_0 radiance_spell
unique_lyre_1 eclipse_mantle
unique_harp_crossbow_0 lightning_strike_ranged
unique_harp_crossbow_1 starshots
unique_berserker_axe_1 carve_melee
unique_berserker_axe_2 lightning_strike_melee
unique_sword_1 carve_melee
unique_knuckle_0 nen_focus
unique_knuckle_1 carve_melee
unique_staff_1 elemental_avatar
staff_stormbringer stormbringer
wand_gravemother bone_spike
grimoire_gravemother grave_mould'''.split('\n'))
GROUPS = [('Melee', [('Claymore', 'unique_claymore'), ('Great Hammer', 'unique_hammer'), ('Mace', 'unique_mace'), ('Longsword', 'unique_longsword'), ('Sword', 'unique_sword'), ('Double Axe', 'unique_double_axe'),
  ('Raid Axe', 'unique_berserker_axe'), ('Glaive', 'unique_glaive'), ('Spear', 'unique_spear'), ('Dagger', 'unique_dagger'), ('Sickle', 'unique_sickle'), ('Rapier', 'unique_rapier'), ('Knuckles', 'unique_knuckle')]),
 ('Ranged', [('Longbow', 'unique_longbow'), ('Heavy Crossbow', 'unique_heavy_crossbow'), ('Harp Crossbow', 'unique_harp_crossbow')]),
 ('Magic and healing', [('Staff', 'unique_staff'), ('Staff', 'staff_stormbringer'), ('Wand', 'wand_gravemother'), ('Grimoire', 'grimoire_gravemother'), ('Lute', 'unique_lute'), ('Lyre', 'unique_lyre')]),
 ('Shields', [('Shield', 'unique_shield')])]
SCHOOL = {'arcane': 'Arcane', 'fire': 'Fire', 'frost': 'Frost', 'healing': 'Healing'}
ars = cfg('arsenal/equipment_v2.json')['weapons']
HINT = {'staff_stormbringer': 'Lightning', 'wand_gravemother': 'Soul', 'grimoire_gravemother': 'Soul', 'unique_staff_1': 'Aqua, Terra, Wind'}
weapons = [i for i in ids if not re.search(r'_(ring|necklace)$', i)]
out, done = [], set()
for tab, kinds in GROUPS:
    magic = tab.startswith('Magic')
    out += [f'=== "{tab}"', '', '    | Weapon | Kind | ' + ('School | ' if magic else '') + 'What makes it special |', '    |---|---|' + ('---|' if magic else '') + '---|']
    for kind, pre in kinds:
        for i in sorted(w for w in weapons if w.split(':')[1].startswith(pre)):
            if i in done: continue
            done.add(i); k = i.split(':')[1]; s = ''
            if magic:
                sch = HINT.get(k) or ', '.join(SCHOOL[a['attribute'].split(':')[1]] for a in ars.get(k, {}).get('attributes', []) if a['attribute'].split(':')[1] in SCHOOL) or '-'
                s = sch + ' | '
            out.append(f'    | **{name(i)}** | {kind} | {s}{E[P[k]]} |')
    out.append('')
assert done == set(weapons), set(weapons) - done
W = '\n'.join('    ' + l if l else '' for l in out).rstrip(); nw = len(weapons)

L = {'generic.attack_damage': 'Attack Damage', 'generic.attack_speed': 'Attack Speed', 'generic.max_health': 'Maximum Health', 'generic.armor_toughness': 'Armor Toughness', 'generic.knockback_resistance': 'Knockback Resistance',
 'spell_power:generic': 'Spell Power of all schools', 'spell_power:critical_chance': 'Spell Critical Chance', 'spell_power:critical_damage': 'Spell Critical Damage', 'spell_power:haste': 'Spell Haste',
 'critical_strike:chance': 'Critical Chance', 'critical_strike:damage': 'Critical Damage', 'ranged_weapon:damage': 'Ranged Damage', 'ranged_weapon:haste': 'Draw Speed', 'ranged_weapon:velocity': 'Arrow Velocity',
 'combat_roll:count': 'Dodge Roll', 'combat_roll:recharge': 'Dodge Roll Recharge', 'mrpg_lib:rage_modifier': 'Rage Power', 'mrpg_lib:lifesteal_modifier': 'Lifesteal', 'mrpg_lib:spell_vampire': 'Spell Vampire',
 'stormcaller:shock_chance': 'Shock Chance', 'blightcaller:curse_duration': 'Curse Duration'}
for s, t in (('arcane', 'Arcane'), ('fire', 'Fire'), ('frost', 'Frost'), ('water', 'Water'), ('earth', 'Earth'), ('air', 'Air'), ('nature', 'Nature'), ('lightning', 'Lightning'), ('soul', 'Soul')): L['spell_power:' + s] = t + ' Spell Power'
L['spell_power:healing'] = 'Healing Power'
stats = {}
for f in ('jewelry/items_v8.json', 'additional_rpg_jewelry/items_v3.json', 'stormcaller/trinkets.json', 'blightcaller/trinkets.json'):
    for k, v in cfg(f)['items'].items(): stats[k] = ((v.get('conditional_attributes') or {}).get('attributes')) or v['attributes']
def stat(a):
    i = (a.get('id') or a.get('attribute')).replace('minecraft:', ''); v = a['value']
    return (f'+{v:g} ' if a['operation'] == 'ADD_VALUE' else f'+{v*100:g} % ') + L[i]
JG = [('Fighters', 'jewelry:unique_attack jewelry:unique_crit jewelry:unique_dex additional_rpg_jewelry:unique_rage additional_rpg_jewelry:vampire'),
 ('Archers', 'jewelry:unique_archer'), ('Protection', 'jewelry:unique_tank'), ('All casters', 'jewelry:unique_spell additional_rpg_jewelry:spell_vampire'), ('Healing', 'jewelry:unique_healing'),
 ('Arcane', 'jewelry:unique_arcane'), ('Fire', 'jewelry:unique_fire'), ('Frost', 'jewelry:unique_frost'), ('Lightning', 'stormcaller:stormheart stormcaller:thunderstrike'), ('Soul', 'blightcaller:rotheart blightcaller:witchbone'),
 ('Water', 'additional_rpg_jewelry:unique_ocean'), ('Earth', 'additional_rpg_jewelry:unique_earth'), ('Air', 'additional_rpg_jewelry:unique_sky'), ('Nature', 'additional_rpg_jewelry:unique_forest')]
rows, seen = ['    | For | Ring | Necklace | What it gives |', '    |---|---|---|---|'], set()
for g, pres in JG:
    for p in pres.split():
        r, n = p + '_ring', p + '_necklace'; seen |= {r, n}
        a, b = [', '.join(map(stat, stats[x])) for x in (r, n)]
        rows.append(f'    | {g} | **{name(r)}**{" (its name is written in runes)" if r in RUNES else ""} | **{name(n)}** | {a if a == b else "Ring: " + a + "<br>Necklace: " + b} |')
jew = {i for i in ids if i not in weapons}
assert seen == jew, seen ^ jew
J = '\n'.join(rows)
s = open(PAGE, encoding='utf8').read()
for key, t in (('unique weapons', W), ('unique jewelry', J)):
    a, b = [f'<!-- {key}: {x} -->' for x in ('start', 'end')]
    pre = re.search('( *)' + re.escape(a), s).group(1)
    s = re.sub(re.escape(a) + '.*?' + re.escape(b), lambda m: f'{a}\n\n{t}\n\n{pre}{b}', s, flags=re.S)
open(PAGE, 'w', encoding='utf8', newline='\n').write(s)
print(nw, 'weapons,', len(jew), 'jewelry')
