"""Writes the lists of tiered structures into docs/world/dungeons-and-difficulty.md (between the structure comments).

Usage: python -X utf8 tools/gen_structures.py "<pack instance>"
Source: kubejs/data/dungeon_difficulty/tags/worldgen/structure/level_1..6.json. Names like the Explorer's Compass: the
translation structure.<namespace>.<path> if there is one, otherwise the readable id. Structures no installed mod has are left out.
"""
import glob, json, os, re, sys, zipfile

INST = sys.argv[1].replace('\\', '/').rstrip('/') + '/'
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'world', 'dungeons-and-difficulty.md')
MODS = {
    'adventuredungeons': 'Adventure Dungeons', 'apotheosis': 'Apotheosis', 'betterdungeons': "YUNG's Better Dungeons",
    'bettermineshafts': "YUNG's Better Mineshafts", 'betterwitchhuts': "YUNG's Better Witch Huts", 'ctov': "ChoiceTheorem's Overhauled Village",
    'das': 'Deeper Additional Structures', 'dungeons_arise': 'When Dungeons Arise', 'dungeons_arise_seven_seas': 'When Dungeons Arise: Seven Seas',
    'friendsandfoes': 'Friends & Foes', 'imst': 'Immersive Structures', 'minecolonies': 'MineColonies', 'minecraft': 'Minecraft',
    'mmr': "Moog's Mineshafts Reimagined", 'mostructures': "Mo' Structures", 'nova_structures': 'Dungeons and Taverns',
    'repurposed_structures': 'Repurposed Structures', 'terralith': 'Terralith', 'towns_and_towers': 'Towns and Towers',
    'loot_n_explore': 'Loot & Explore', 'lne_archers': 'Loot & Explore', 'lne_paladins': 'Loot & Explore', 'lne_rogues': 'Loot & Explore',
    'lne_wizards': 'Loot & Explore', 'betterdeserttemples': "YUNG's Better Desert Temples", 'betterjungletemples': "YUNG's Better Jungle Temples",
    'mtr': "Moog's Temples Reimagined", 'betteroceanmonuments': "YUNG's Better Ocean Monuments", 'betterstrongholds': "YUNG's Better Strongholds",
    'deeperdarker': 'Deeper and Darker', 'mos': "Moog's Ocean Structures", 'seadwellers': 'Sea Dwellers', 'betterfortresses': "YUNG's Better Nether Fortresses",
    'betternether': 'BetterNether', 'eternalnether': 'Eternal Nether', 'mns': "Moog's Nether Structures", 'mes': "Moog's End Structures"}
# structures of one family are written once: "Pillager Outpost (Beach, Desert, ...)"
FAMILIES = ['Pillager Outpost', 'Mineshaft', 'Outpost', 'Igloo', 'Witch Hut', 'Mansion', 'Pyramid', 'Mega Ship', 'Skeleton Camp',
            'Nether Skeleton Tower', 'Mage Tower', 'Tower', 'Ruins', 'Deep Spawner', 'Shrine Combat Tier', 'Wizards Small Tower', 'Monument', 'Shipwreck',
            'Temple Nether', 'Temple']


def load():
    names, known = {}, set()
    for f in glob.glob(glob.escape(INST + 'mods') + '/*.jar'):
        try: z = zipfile.ZipFile(f)
        except zipfile.BadZipFile: continue
        for n in z.namelist():
            m = re.search(r'(?:^|/)data/([^/]+)/worldgen/structure/(.+)\.json$', n)
            if m: known.add(m[1] + ':' + m[2])
            if n.endswith('lang/en_us.json'):
                try: d = json.loads(z.read(n))
                except ValueError: continue
                for k, v in d.items():
                    if k.startswith('structure.'): names.setdefault(k, v)
    for f in glob.glob(glob.escape(INST) + 'kubejs/assets/*/lang/en_us.json'):
        names.update({k: v for k, v in json.load(open(f, encoding='utf-8')).items() if k.startswith('structure.')})
    return names, known


def name(sid, names):
    ns, path = sid.split(':')
    for k in (f'structure.{ns}.{path}', f"structure.{ns}.{path.replace('/', '.')}"):
        if k in names: return re.sub(r'^minecraft: ', '', names[k])
    return ' '.join(w[:1].upper() + w[1:] for w in path.split('/')[-1].replace('_', ' ').split())


def fold(items):
    items = {re.sub(r'\bforest\b', 'Forest', i) for i in items}
    # "Jungle Mineshaft Underground" next to "Jungle Mineshaft" is the same dungeon
    items = sorted(i for i in items if not (i.endswith(' Underground') and i[:-12] in items))
    out, used = [], set()
    for fam in FAMILIES:
        hit = {}
        for i in items:
            if i in used: continue
            if i == fam: hit[i] = ''
            elif i.startswith(fam + ' '): hit[i] = i[len(fam) + 1:]
            elif i.endswith(' ' + fam): hit[i] = i[:-len(fam) - 1]
        if len(hit) < 3: continue
        used |= set(hit)
        out.append(f"{fam} ({', '.join(sorted(r for r in hit.values() if r))})")
    return sorted(out + [i for i in items if i not in used])


def main():
    names, known = load()
    page = open(PAGE, encoding='utf-8', newline='').read()
    out, total = [], 0
    for t in range(1, 7):
        d = json.load(open(INST + f'kubejs/data/dungeon_difficulty/tags/worldgen/structure/level_{t}.json', encoding='utf-8'))
        mods, count = {}, 0
        for v in d['values']:
            sid = v['id'] if isinstance(v, dict) else v
            if sid not in known and not sid.startswith('minecraft:'):
                print('not installed, left out:', t, sid); continue
            count += 1
            mods.setdefault(MODS[sid.split(':')[0]], []).append(name(sid, names))
        total += count
        out += [f'=== "Tier {t}"', '', f'    {count} structures, +{t * 5} levels.', '', '    | Mod | Structures |', '    |---|---|']
        out += [f"    | {m} | {', '.join(fold(i))} |" for m, i in sorted(mods.items(), key=lambda x: (x[0] != 'Minecraft', x[0].lower()))] + ['']
        print('tier', t, count)
    block = '<!-- structures: start -->\n\n' + '\n'.join(out) + '\n<!-- structures: end -->'
    page, n = re.subn(r'<!-- structures: start -->.*?<!-- structures: end -->', lambda m: block, page, flags=re.S)
    assert n == 1, 'comments not found'
    page = re.sub(r'(<!-- structure count -->)[\d,]+', rf'\g<1>{total}', page)
    open(PAGE, 'w', encoding='utf-8', newline='').write(page)
    print('total', total)


if __name__ == '__main__':
    main()
