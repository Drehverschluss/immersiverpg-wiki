# Writes the gem and affix tables of docs/progression/apotheosis.md between the comments "gems category", "gems apotheosis", "affixes jewelry", "affixes caster".
# Usage: python -X utf8 tools/gen_gems.py "<pack instance>"
# Merges data/*/gems, data/*/extra_gem_bonuses and data/*/affixes of all jars with kubejs/data (the pack wins) and respects the mod_loaded conditions.
import glob, json, os, re, sys, zipfile
I = sys.argv[1]
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'progression', 'apotheosis.md')
D = {'gems': {}, 'extra_gem_bonuses': {}, 'affixes': {}}; names = {}; mods = set()
def add(path, raw):
    m = re.search(r'^data/([^/]+)/(gems|extra_gem_bonuses|affixes)/(.+)\.json$', path)
    if m: D[m.group(2)][m.group(1) + ':' + m.group(3)] = json.loads(raw)
for jar in sorted(glob.glob(os.path.join(glob.escape(I), 'mods', '*.jar'))):
    z = zipfile.ZipFile(jar)
    for n in z.namelist():
        if n.startswith('data/') and n.endswith('.json') and re.search('/(gems|extra_gem_bonuses|affixes)/', n): add(n, z.read(n).decode('utf-8-sig'))
        if re.fullmatch(r'assets/(apotheosis|apothic_\w+|runelessrpg)/lang/en_us\.json', n): names.update(json.loads(z.read(n).decode('utf-8-sig'), strict=False))
        if n == 'META-INF/neoforge.mods.toml': mods |= set(re.findall(r'modId\s*=\s*"([^"]+)"', z.read(n).decode('utf8', 'replace').split('[[dependencies')[0]))
K = os.path.join(I, 'kubejs')
for f in glob.glob(glob.escape(K) + '/data/**/*.json', recursive=True): add(os.path.relpath(f, K).replace('\\', '/'), open(f, encoding='utf-8-sig').read())
for f in glob.glob(glob.escape(K) + '/assets/*/lang/en_us.json'): names.update(json.load(open(f, encoding='utf-8-sig')))
def ok(c):
    t = c['type'].split(':')[-1]
    return {'mod_loaded': lambda: c['modid'] in mods, 'not': lambda: not ok(c['value']), 'false': lambda: False,
            'and': lambda: all(map(ok, c['values'])), 'or': lambda: any(map(ok, c['values']))}.get(t, lambda: True)()
D = {k: {i: v for i, v in d.items() if v and all(map(ok, v.get('neoforge:conditions', [])))} for k, d in D.items()}

ATT = {'generic.scale': 'Size', 'generic.attack_damage': 'Attack Damage', 'generic.attack_speed': 'Attack Speed', 'generic.max_health': 'Maximum Health', 'generic.armor': 'Armor', 'generic.armor_toughness': 'Armor Toughness',
 'generic.knockback_resistance': 'Knockback Resistance', 'generic.attack_knockback': 'Attack Knockback', 'generic.movement_speed': 'Speed', 'generic.luck': 'Luck', 'generic.step_height': 'Step Height', 'generic.gravity': 'Gravity',
 'generic.oxygen_bonus': 'Oxygen Bonus', 'generic.burning_time': 'Burning Time', 'player.block_interaction_range': 'Block Reach', 'player.entity_interaction_range': 'Attack Reach', 'player.submerged_mining_speed': 'Underwater Mining Speed',
 'player.block_break_speed': 'Mining Speed', 'player.mining_efficiency': 'Mining Efficiency', 'player.sneaking_speed': 'Sneaking Speed', 'neoforge:swim_speed': 'Swim Speed', 'generic.fall_damage_multiplier': 'Fall Damage', 'generic.safe_fall_distance': 'Safe Fall Distance',
 'generic.water_movement_efficiency': 'Speed in Water', 'player.sweeping_damage_ratio': 'Sweeping Damage',
 'apothic_attributes:armor_pierce': 'Armor Pierce', 'apothic_attributes:armor_shred': 'Armor Shred', 'apothic_attributes:prot_pierce': 'Protection Pierce', 'apothic_attributes:prot_shred': 'Protection Shred', 'apothic_attributes:experience_gained': 'XP Gained',
 'apothic_attributes:mining_speed': 'Mining Speed', 'apothic_attributes:overheal': 'Overheal', 'apothic_attributes:healing_received': 'Healing Received', 'apothic_attributes:life_steal': 'Lifesteal', 'apothic_attributes:current_hp_damage': 'Damage by Current Health',
 'apothic_attributes:arrow_damage': 'Arrow Damage', 'apothic_attributes:arrow_velocity': 'Arrow Velocity', 'apothic_attributes:draw_speed': 'Draw Speed', 'apothic_attributes:cold_damage': 'Cold Damage', 'apothic_attributes:fire_damage': 'Fire Damage', 'apothic_attributes:projectile_damage': 'Projectile Damage',
 'apothic_attributes:ghost_health': 'Ghost Health', 'apothic_attributes:cooldown_reduction': 'Cooldown Reduction', 'apothic_attributes:dodge_chance': 'Dodge Chance',
 'critical_strike:chance': 'Critical Chance', 'critical_strike:damage': 'Critical Damage', 'ranged_weapon:damage': 'Ranged Damage', 'ranged_weapon:haste': 'Draw Speed', 'ranged_weapon:velocity': 'Arrow Velocity',
 'spell_power:generic': 'Spell Power of all schools', 'spell_power:critical_chance': 'Spell Critical Chance', 'spell_power:critical_damage': 'Spell Critical Damage', 'spell_power:haste': 'Spell Haste', 'spell_power:resistance.generic': 'Spell Resistance', 'spell_power:healing': 'Healing Power',
 'spell_engine:evasion_chance': 'Evasion Chance', 'spell_engine:damage_taken': 'Damage Taken', 'spell_engine:healing_taken': 'Healing Taken',
 'mrpg_lib:rage_modifier': 'Rage Power', 'mrpg_lib:lifesteal_modifier': 'Lifesteal', 'mrpg_lib:spell_vampire': 'Spell Vampire', 'mrpg_lib:bleeding_chance': 'Bleeding Chance',
 'runelessrpg:max_mana': 'Maximum Mana', 'runelessrpg:mana_regen': 'Mana per second', 'runelessrpg:overcharge': 'Overcharge', 'runelessrpg:spell_mana_leech': 'Spell Mana Leech', 'runelessrpg:mana_leech': 'Mana Leech', 'runelessrpg:mana_cost': 'Mana Cost',
 'stormcaller:shock_chance': 'Shock Chance', 'blightcaller:curse_duration': 'Curse Duration'}
for s in 'arcane fire frost water earth air nature lightning soul'.split(): ATT['spell_power:' + s] = s.capitalize() + ' Spell Power'
# flat values that the game shows in percent
PCT = {'apothic_attributes:armor_shred', 'apothic_attributes:prot_shred', 'apothic_attributes:experience_gained', 'apothic_attributes:overheal', 'apothic_attributes:life_steal', 'apothic_attributes:current_hp_damage', 'apothic_attributes:cooldown_reduction',
 'generic.knockback_resistance', 'runelessrpg:overcharge', 'runelessrpg:spell_mana_leech', 'runelessrpg:mana_leech', 'runelessrpg:mana_cost', 'apothic_attributes:dodge_chance', 'apothic_attributes:healing_received'}
def short(a): return a.replace('minecraft:', '')
def num(x): return f'{round(x, 4):g}'
def span(lo, hi, pct):
    f = 100 if pct else 1; lo, hi = lo * f, hi * f; u = ' %' if pct else ''
    sg = '-' if hi < 0 or (hi == 0 and lo < 0) else '+'
    return f'{sg}{num(abs(lo))}{u}' if abs(lo - hi) < 1e-9 else f'{sg}{num(abs(lo))} to ' + ('-' if sg == '-' else '') + f'{num(abs(hi))}{u}'
def att(a, op, lo, hi):
    a = short(a); return span(lo, hi, op != 'add_value' or a in PCT) + ' ' + ATT[a]
CLS = {'melee_weapon': 'Melee and magic weapon', 'light_weapon': 'Melee and magic weapon, trident', 'weapons': 'Weapon', 'ranged_weapon': 'Bow, trident', 'bow': 'Bow', 'trident': 'Trident', 'helmet': 'Helmet', 'chestplate': 'Chestplate', 'leggings': 'Leggings', 'boots': 'Boots',
 'core_armor': 'Chestplate, leggings', 'lower_armor': 'Leggings, boots', 'armor': 'Armor', 'shield': 'Shield', 'breaker': 'Mining tool', 'tools': 'Mining tool, shears', 'weapon_or_tool': 'Weapon, mining tool', 'anything': 'Anything', 'ring': 'Ring', 'necklace': 'Necklace', 'curios': 'Jewelry'}
def cls(b):
    if b['type'] == 'apotheosis:bloody_arrow': return 'Bow'
    if b['type'] == 'apotheosis:leech_block': return 'Shield'
    g = b['gem_class']; return CLS[g['key'] if isinstance(g, dict) else g.split(':')[-1]]
PUR = ['cracked', 'chipped', 'flawed', 'normal', 'flawless', 'perfect']
FX = {'strength': 'Strength', 'regeneration': 'Regeneration', 'resistance': 'Resistance', 'absorption': 'Absorption', 'speed': 'Speed', 'bleeding': 'Bleeding', 'sundering': 'Sundering', 'weakness': 'Weakness', 'slowness': 'Slowness', 'wither': 'Wither', 'poison': 'Poison', 'vitality': 'Vitality', 'grievous': 'Grievous Wounds',
 'detonation': 'Detonation', 'knowledge': 'Ancient Knowledge', 'fire_resistance': 'Fire Resistance', 'haste': 'Haste', 'jump_boost': 'Jump Boost', 'water_breathing': 'Water Breathing'}
TG = {'hurt_self': 'When you get hit: {} for you', 'hurt_attacker': 'When you get hit: {} for the attacker', 'attack_target': 'On a hit: {} for the target', 'attack_self': 'On a hit: {} for you', 'arrow_self': 'On a hit: {} for you', 'arrow_target': 'On a hit: {} for the target', 'block_self': 'When you block: {} for you', 'block_attacker': 'When you block: {} for the attacker', 'break_self': 'When you mine: {} for you'}
def low(v):  # lowest and highest purity of a value table
    k = [p for p in PUR if p in v]; return v[k[0]], v[k[-1]], k[0]
def bonus(b):
    t = b['type'].split(':')[-1]; note = ''
    if 'values' in b:
        a, z, first = low(b['values'])
    if t == 'attribute': r = att(b['attribute'], b['operation'], a, z)
    elif t == 'multi_attribute':
        ms = [(m['attribute'], m['operation'], *low(m['values'])) for m in b['modifiers']]; first = ms[0][4]
        sch = [m for m in ms if m[0].startswith('spell_power:') and m[0].split(':')[1] in SCH]
        if len(sch) > 3: r = att(ms[0][0], ms[0][1], ms[0][2], ms[0][3]) + ' and Spell Power of all schools'
        else: r = ', '.join(att(m[0], m[1], m[2], m[3]) for m in ms)
    elif t == 'mob_effect':
        n = FX[b['mob_effect'].split(':')[-1]]; lvl = ' II' if z['amplifier'] == 1 else ' III' if z['amplifier'] == 2 else ''
        s = lambda x: num(x['duration'] / 20)
        r = TG[b['target']].format(n + lvl + f" ({s(z)} s)"); r += f", every {num(z['cooldown'] / 20)} s" if z.get('cooldown') else ''
        if b.get('stack_on_reapply'): r += ', stacks'
    elif t == 'enchantment':
        e = b['enchantment'].split(':')[-1].replace('_', ' ').title(); r = span(a, z, False) + (' level on all its enchantments' if b.get('mode') == 'global' else f' {e}' + (', if the item has it already' if b.get('mode') == 'existing' else ''))
    elif t == 'damage_reduction': r = span(-a, -z, True) + f" {b['damage_type'].replace('_', ' ')} damage taken"
    elif t == 'durability': r = 'Ignores ' + span(a, z, True)[1:] + ' of the durability loss'
    elif t == 'bloody_arrow': r = f"Every {num(z['cooldown'] / 20)} s, a shot costs {num(a['health_cost'] * 100)} to {num(z['health_cost'] * 100)} % of your health and deals {num(a['damage_mult'] * 100)} to {num(z['damage_mult'] * 100)} % damage"
    elif t == 'leech_block': r = f"Blocking heals you for {num(a['heal_factor'] * 100)} to {num(z['heal_factor'] * 100)} % of the damage, every {num(z['cooldown'] / 20)} s"
    elif t == 'all_stats': r = span(a, z, True) + ' to all stats'
    elif t == 'anti_gravity_arrow': r, first = 'Arrows fly straight, without gravity', b['min_purity']
    elif t == 'mageslayer': r = f'Ignores {num(a * 100)} to {num(z * 100)} % of magic damage and heals you for the same amount'
    elif t == 'radial': r = f"Mines an area of {a['x']}×{a['y']} up to {z['x']}×{z['y']} blocks"
    elif t == 'omnetic': r = 'The tool works on everything'
    elif t == 'drop_transform': r = f'{num(a * 100)} to {num(z * 100)} % chance for Raw Gold from copper ore'
    else: raise SystemExit('unknown bonus ' + t)
    return r, first
SCH = 'arcane fire frost healing water earth air nature lightning soul'.split()
extra = {}
for k, v in D['extra_gem_bonuses'].items(): extra.setdefault(v['gem'], []).extend(v['bonuses'])
def table(ids):
    out = []
    for i in ids:
        g = D['gems'][i]; base = g.get('min_purity', 'cracked'); rows = []
        for b in g['bonuses'] + extra.get(i, []):
            r, first = bonus(b)
            rows.append((cls(b), r + (f' (from {first.capitalize()})' if first != base else '')))
        out += [f"    **{names['item.apotheosis.gem.' + i]}**" + ('' if g.get('unique') else ' (you can put several into one item)'), '', '    | In | Cracked to Perfect |' if base == 'cracked' else f'    | In | {base.capitalize()} to Perfect |', '    |---|---|']
        out += [f'    | {a} | {r} |' for a, r in rows] + ['']
    return '\n'.join(out).rstrip()
OWN = ['precision', 'fury', 'bleeding_blade', 'phantom', 'bulwark', 'wardstone', 'conduit', 'voidcaller', 'cinderlord', 'rimewarden', 'mercy', 'swift_hand', 'armor_breaker', 'blood_magic', 'stormlord', 'gravelord', 'wellspring', 'flux']
own = ['apotheosis:core/' + x for x in OWN]
core = sorted(i for i in D['gems'] if i.startswith('apotheosis:core/') and i not in own)
dim = [i for d in ('overworld', 'the_nether', 'the_end') for i in sorted(D['gems']) if i.startswith(f'apotheosis:{d}/')]
assert set(own) | set(core) | set(dim) == set(D['gems']), set(D['gems']) - set(own) - set(core) - set(dim)
def aff(v, r):
    x = v['values'].get('apotheosis:' + r)
    if x is None: return '-'
    if isinstance(x, (int, float)): lo = hi = x
    else: lo, hi = x['min'], x.get('max', x['min'] + x.get('step', 0) * x.get('steps', 0))
    if short(v['attribute']) == 'spell_power:generic': lo, hi = lo / 100, hi / 100  # base value is 100, so one point is one percent
    return span(lo, hi, v['operation'] != 'add_value' or short(v['attribute']) in PCT or short(v['attribute']) == 'spell_power:generic')
RAR = ['common', 'uncommon', 'rare', 'epic', 'mythic']
def afftable(items):
    o = ['    | Affix | ' + ' | '.join(r.capitalize() for r in RAR) + ' |', '    |---|' + '---:|' * 5]
    for v in items: o.append(f"    | {ATT[short(v['attribute'])]} | " + ' | '.join(aff(v, r).replace(' %', '&nbsp;%') for r in RAR) + ' |')
    return '\n'.join(o)
A = {k: v for k, v in D['affixes'].items() if v['type'].split(':')[-1] == 'attribute'}
jew = sorted((v for v in A.values() if any(c == 'apothic_compats:ring' for c in v['categories'])), key=lambda v: ATT[short(v['attribute'])])
cast = [v for k, v in A.items() if k.startswith(('rpg_affixes:spell/', 'runelessrpg:'))]
one = [v for v in cast if short(v['attribute']).split(':')[1] in SCH]; ref = one[0]['values']
assert all(v['values'] == ref for v in one)
wl = [dict(one[0], attribute='x')] + [v for v in cast if v not in one]; ATT['x'] = 'Spell Power of one school'
order = {'runelessrpg:max_mana': 8, 'runelessrpg:mana_regen': 9}
wl.sort(key=lambda v: order.get(v['attribute'], 1))
for v in wl:  # mana on armor gets its own label
    if v['attribute'] in order: ATT[v['attribute'] + '_a'] = ATT[v['attribute']] + ' (armor)'; v['attribute'] += '_a'
s = open(PAGE, encoding='utf8').read()
for key, t in (('gems category', table(own)), ('gems apotheosis', table(core)), ('gems dimensions', table(dim)), ('affixes jewelry', afftable(jew)), ('affixes caster', afftable(wl))):
    a, b = [f'<!-- {key}: {x} -->' for x in ('start', 'end')]; assert a in s, a
    s = re.sub(re.escape(a) + '.*?' + re.escape(b), lambda m: f'{a}\n\n{t}\n\n    {b}', s, flags=re.S)
open(PAGE, 'w', encoding='utf8', newline='\n').write(s)
print(len(own), 'own gems,', len(core), 'core,', len(dim), 'dimension;', len(jew), 'jewelry affixes,', len(cast), 'caster affixes')
