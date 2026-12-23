# Writes a draft of the page docs/start/quest-chapters.md: all chapters with their groups and number of quests.
# Usage: python -X utf8 tools/gen_quests.py "<pack instance>" <output file>
# The page was edited by hand since then. Write to a temporary file and take over only the numbers.
import sys,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from snbt import load
I=sys.argv[1]+'/config/ftbquests/quests/'; L=load(I+'lang/en_us.snbt'); G=[g['id'] for g in load(I+'chapter_groups.snbt')['chapter_groups']]
C=[load(p) for p in glob.glob(I+'chapters/*.snbt')]; cl=lambda t:t.replace('\\&','&')
D={
'a_new_awakening':'Welcome to the pack: the starter kit, the interface, rarities, the map, light, graves, accessories and how danger grows.',
'world_generation':'How this world is built, and how far you can see it.',
'rpg_overview':'A pure overview without real tasks: gear, classes, the Spell Binding Table, mana, danger zones, bosses and World Tiers.',
'tools_tech__logistics':'The core tools, storage and processing that everyone needs, no matter which path you take.',
'minecolonies_overview':'An introduction to building and running a colony.',
'the_way_of_the_warrior':'The Path of Steel. Heavy weapons and strong armor, with Double Axe and Glaive.',
'rogue':'The Path of Shadows. Speed and precision, with Dagger and Sickle.',
'archer':'The Path of the Hunt. Keep your distance, with Bow, Crossbow and Spear.',
'paladin':'The Path of Justice. Steel and faith, with Claymore, Great Hammer, Mace and Kite Shield.',
'priest':'The Path of Light. Keep everyone alive, with Holy Wand and Holy Staff.',
'arcane_wizard':'The Path of Arcane. Raw magic, with Wand and Staff.',
'frost_wizard':'The Path of Frost. Cold, precise and unforgiving, with Wand and Staff.',
'fire_wizard':'The Path of Fire. Controlled devastation, with Wand and Staff.',
'lightning_wizard':'The Path of Lightning. Fast and loud, its bolts leap from foe to foe. The class comes from my mod [Stormcaller](https://github.com/Drehverschluss/Stormcaller/wiki).',
'blightcaller':'The Path of Blight. A hexer who stacks curses, with Wand and Grimoire. The class comes from my mod [Blightcaller](https://github.com/Drehverschluss/Blightcaller/wiki).',
'jewelry':'The jeweler\'s craft: where to find gemstones, and every ring and necklace you can make from them.',
'miscellaneous':'Gear that works for every class.',
'berserker':'Blood and Iron. A heavy axe and a rage that grows the closer you get to death.',
'forcemaster':'Master of Raw Power. Fights with Knuckles, and every punch carries arcane force.',
'bard':'A Song for Every Occasion. Helps allies and weakens enemies, with Rapier, Lute, Lyre and Harp Crossbow.',
'terra_wizard':'Master of the Earth. Slow but unbreakable, controls the battlefield with stone.',
'wind_wizard':'Master of the Winds. Crowd control and hard combos on a single target.',
'aqua_wizard':'Master of the Waters. Heals allies and drowns enemies.',
'archerexpansion':'Three ways to specialize as an Archer: War Archer, Deadeye and Tundra Hunter.',
'rarity__progression':'Item rarities and the five World Tiers: Haven, Frontier, Ascent, Summit and Pinnacle. This is also where you raise your World Tier.',
'gems__sockets':'Find, cut and refine gems, and socket them into your gear.',
'reforging_salvaging__sigils':'Break down gear you do not need, reroll affixes and improve the ones you have.',
'rogue_spawners':'Pick up spawners, change what they spawn and push their stats.',
'enchanting':'The Apothic Enchanting Table, its stats and its shelves.',
'tomssimplestorage':'Connect all your chests into one searchable network.',
'sophisticatedbackpacks':'Backpacks from leather to netherite, and their upgrades.',
'sophisticatedstorage':'Chests, barrels and shulker boxes that grow with you.',
'functional_storage':'Drawers for items and fluids, with compacting, controllers and upgrades.',
'ironchest__pocketstorage':'Bigger chests, and storage for your pocket that picks up items on its own.',
'create':'Rotational power, belts, presses and trains, tier by tier.',
'silent_gear':'Build your own tools, weapons and armor from separate parts.',
'productivemetalworks':'A foundry to melt and cast metal.',
'peril__power':'How dangerous a place is, how to read it, and how to raise the Power Level of your gear.',
'flaskborne':'Life and mana flasks that refill in battle. They come from my mod [Flaskborne](https://github.com/Drehverschluss/Flaskborne/wiki).',
'baubley':'Collect hearts and make Heart Canisters for more health.',
'paraglider':'The paraglider, stamina, Spirit Orbs and the statues.',
'minecolonies':'From the first supply drop to a fully staffed settlement, step by step.',
'cookingforblockheads':'A connected kitchen that shows you what you can cook.',
'practical_gear':'Small gear that makes every day easier, like the Tool Belt and the compasses.',
'artifactrelics':'Two collections of curios to find: 48 Artifacts and 20 Relics.',
'tide_fishing':'Fishing with its own progression: rods, hooks, bait and special catches.',
'when_dungeons_arise':'Find and explore the big structures of When Dungeons Arise.',
'boss_hunt':'A bestiary of 38 bosses, minibosses and guardians, sorted by tier and by place.',
}
U={'2756A3D28D5C7A65':'You start with **A New Awakening**. Its quest **Ready for More?** opens the four overview chapters.',
'310D92CD020F982A':'Opens with the quest **Onwards** in **RPG Overview**.',
'6C31F3A2402690DB':'Opens with the quest **Onwards** in **RPG Overview**. ArcherExpansion opens later, with the quest **Master the Archer Path** in **Archer**.',
'609C42398A9B109F':'**Rarity & Progression** opens with the quest **Onwards** in **RPG Overview**. Its first quest then opens the other four chapters.',
'48F63B05CA695C23':'Opens with the quest **Ready to Build** in **Tools, Tech & Logistics**.',
'3985BC166AC54E34':'Opens with the quest **Ready to Build** in **Tools, Tech & Logistics**.',
'7FAADDC6827D2676':None,
'4ADF464D9BDA92E9':'Opens with the quest **Onward** in **World Generation**.'}
UG={'peril__power':'RPG Overview','flaskborne':'RPG Overview','baubley':'RPG Overview','artifactrelics':'RPG Overview','when_dungeons_arise':'RPG Overview','paraglider':'World Generation','tide_fishing':'World Generation','minecolonies':'MineColonies Overview','cookingforblockheads':'Tools, Tech & Logistics','practical_gear':'Tools, Tech & Logistics'}
tot=sum(len(c['quests']) for c in C); o=[]; w=o.append
def title(c): return cl(L['chapter.'+c['id']+'.title'])
w('# Quest Chapters\n'); w(f'The quest book is the best guide to this pack. It has **{len(C)} chapters** with **{tot:,} quests** in {len(G)} groups, and this page lists all of them in the order of the book.\n')
w('''## How the quest book works

- **Open it** with the quest button in your inventory (++shift+e++), or bind a key to **Open Quests** in the [Controls](controls.md).
- **Chapters unlock step by step.** A new world only shows the first chapter. The last quest of each overview chapter opens the chapters that belong to it.
- **Overview chapters are short.** You only tick off what you have read, and the quests between the first and the last one are optional reading.
- **Collect your rewards.** Nearly every quest gives XP, and you have to click the reward to get it.
- **You play together.** Quests belong to your FTB team, so the whole team shares the progress. Boss kills count for everyone on the team who helped in the fight.

<!--SHOT-->

## Recommended order

1. **A New Awakening** shows you the interface and the basics.
2. **RPG Overview** explains classes, mana and zones. Its last quest opens everything about your character.
3. **The chapter of your class.** It shows every armor and weapon tier of the class in order.
4. **Flaskborne** for your first flask and **Jewelry** for your first rings. Both are cheap and help right away.
5. **Peril & Power** to understand the levels of monsters and places before you travel far.
6. **Tools, Tech & Logistics** and then a storage chapter, as soon as your chests overflow.
7. **Rarity & Progression** when you find your first items with colored affix lines.
8. **World Generation** opens **Boss Hunt**. Start with the bosses of Tier 1 once you wear iron gear.

**MineColonies**, **Create** and **Tide** do not depend on your fighting skills. Start them whenever you like.
''')
w('## All chapters\n')
for g in G:
    cs=sorted([c for c in C if c.get('group')==g],key=lambda c:c['order_index']); n=sum(len(c['quests']) for c in cs)
    w(f"### {cl(L['chapter_group.'+g+'.title'])}\n")
    if U[g]: w(U[g]+'\n')
    if g=='7FAADDC6827D2676':
        w('The chapters of this group open with different overview chapters.\n'); w('| Chapter | Quests | What it is about | Opens with |\n|---|---:|---|---|')
        for c in cs: w(f"| **{title(c)}** | {len(c['quests'])} | {D[c['filename']]} | {UG[c['filename']]} |")
    else:
        w('| Chapter | Quests | What it is about |\n|---|---:|---|')
        for c in cs: w(f"| **{title(c)}** | {len(c['quests'])} | {D[c['filename']]} |")
    w(f'\n{len(cs)} chapter{"s" if len(cs)>1 else ""}, {n} quests.\n')
assert len(D)==len(C)
open(sys.argv[2],'w',encoding='utf-8',newline='\n').write('\n'.join(o).rstrip()+'\n'); print(len(C),tot)
