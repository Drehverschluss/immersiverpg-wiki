---
description: "Monster levels, Area Level, zones and the six dungeon tiers, a list of 372 structures by tier, Renegades and the Frostsiege."
---

# Dungeons & Difficulty

Not every zombie is the same zombie. How strong a monster is depends on where you meet it. This page shows you how the danger is calculated, how to read it on your screen, and which tier every dungeon has.

**The short version:** look at the **Area Level** under your minimap. The further you travel, the deeper you dig and the harder the dungeon, the higher it gets. Better loot waits in the same places.

## What makes a monster strong

Several things come together. This is the whole list, and the sections below explain each of them:

| What | What it does |
|---|---|
| **The place** | Gives the monster its level: dimension, distance from spawn and depth |
| **The biome** | Up to 6 levels more |
| **Your skill tree** | Half a level for every point you have spent |
| **A dungeon** | 5 to 30 levels more, above every limit |
| **The zone** | More health, damage and armor in percent |
| **Your World Tier** | More armor for all monsters around you, see [World Tier](../progression/world-tier-and-power-level.md#what-a-world-tier-changes) |
| **More players** | A bit more health and damage for each of them |

## Monster levels

![A Husk and a Creeper with their level above the health bar](../assets/images/world/monster-level.jpg){ width="940" height="530" loading=lazy }

Every monster gets a level when it spawns, and it keeps this level. You see it next to its name when the health bar shows up.

### The level of the place

| Dimension | Starts at | Limit | Distance from spawn | Depth | Random |
|---|---:|---:|---|---|---|
| **Overworld** | 1 | 40 | +1 about every 256 blocks | +1 about every 4.5 blocks below Y 64 | - |
| **Nether** | 35 | 60 | +1 every 2,000 blocks | - | - |
| **End** | 55 | 80 | +1 every 1,250 blocks | - | 0 to 3 more |
| **Otherside** | 10 | 50 | +1 every 1,000 blocks | - | 0 to 5 more |
| **Eclipsed Realm** | 35 | 60 | +1 every 2,000 blocks | - | - |

So on the surface of the Overworld, you reach the limit of 40 at about 10,000 blocks. Each dimension continues roughly where the one before it ends.

!!! warning "Mining is dangerous, and that is on purpose"
    At Y -64, you are 128 blocks below sea level. That alone is 28 levels. Right under your spawn point, you meet monsters of level 29 and higher, while the grass above is still level 1. Good ores should come with a risk. Light up your mine, and go deeper when your gear is ready.

### Biomes

| Biomes | Levels |
|---|---:|
| Cold biomes and caves | +3 |
| Jungles, swamps and mountains | +4 |
| Hot and icy biomes | +5 |
| Spooky biomes like the Deep Dark, and mountain peaks | +6 |

The bonus for cold and hot biomes only counts in the Overworld. No biome lifts a monster above the limit of its dimension.

### Your skill tree

Monsters near you get half a level for every skill point you have **spent**. If several players are within 128 blocks, the average counts. This bonus stays below the limit too. More about it is in [Your skill tree makes monsters stronger](../character/classes-and-skills.md#your-skill-tree-makes-monsters-stronger).

### Dungeons

Every dungeon has a tier from 1 to 6, and every tier adds 5 levels: +5 in tier 1, +30 in tier 6. This is the only bonus that goes **above the limit** of the dimension.

| | Limit outside | In the hardest dungeons |
|---|---:|---:|
| **Overworld** | 40 | 70, in tier 6 |
| **Nether** | 60 | 85, in tier 5 |
| **End** | 80 | 110, in tier 6 |

So yes, you can meet level 70 monsters in the Overworld. I want you to find a real challenge there too, not only in the End.

### How it adds up

1. Start level of the dimension + distance + depth, rounded down
2. \+ biome + skill tree, but never above the limit
3. \+ 5 for each dungeon tier

### What a level does

| Each level gives a monster | |
|---|---|
| **Health** | +15 % of its basic health |
| **Damage** | +0.2 |
| **Arrows, magic and explosions** | +0.1 more damage |
| **Armor** | +0.05 |
| **XP for you** | +5 % |

A monster of level 1 has its normal values. At level 20, it has four times its basic health, at level 40 seven times. The damage grows much slower, because it is a fixed number and not a percentage.

### Who plays by other rules

- **Bosses** have a [fixed level](bosses.md#the-level-is-not-the-tier) that is the same everywhere.
- **Peaceful animals** like cows and chickens have no level. Animals that can fight, like wolves, do have one.
- **Guards** of villages are always level 99. They should be able to protect their village, no matter how far from spawn it is.
- **The citizens of your colony** have a level too, the game just does not show it. See [MineColonies](minecolonies.md#guards).

### Level up a creature

About 1 in 19 monsters from level 2 on drops a special item when you defeat it, and more of them do if you have the attribute **Luck**. Right-click a creature with it, and it goes up by one level. You can use it on a tamed wolf or an Iron Golem, for example.

| Item | Works up to level | Drops from monsters of level |
|---|---:|---|
| **Potion of Growth** | 20 | 2 and higher |
| **Elixir of Nurturing** | 40 | 2 and higher |
| **Draught of Ascension** | 60 | 2 and higher, more often from 40 on |
| **Essence of Vitality** | 80 | 20 and higher |
| **Crystal of Awakening** | 100 | 40 and higher, mostly from 80 on |

Nine of one kind make one of the next kind at the Crafting Table.

## Zones

The level is only one half of the danger. Dangerous places are also a **zone**, with a type and a level of its own. The zone makes every monster inside stronger in percent.

![A tier 6 dungeon: Area Level 40 and Dungeon 6 under the minimap](../assets/images/world/dungeon-tier-6.jpg){ width="1400" height="690" loading=lazy }

| Zone | Where | What it does |
|---|---|---|
| **Adventure** | The whole Nether, End and Eclipsed Realm, harsh biomes in the Overworld | Stronger monsters, better loot |
| **Dungeon** | Dungeons of tier 1 to 6 | Stronger monsters, better loot, faster spawners |
| **Heroic** | Ancient Cities, main island of the End | Stronger monsters, better loot |
| **Boss** | Boss arenas | Only better loot. The boss keeps its own strength |
| **Settlement** | Villages and inns in the Overworld | Nothing, it only shows you a safe place |
| **Ruins** | Ruins, shipwrecks and ruined portals in the Overworld | Nothing |

**Zone level 1 is the normal strength.** Each level above it adds this:

| Each zone level above 1 | Health | Damage | Armor | XP |
|---|---:|---:|---:|---:|
| **Adventure, Dungeon** | about +15 % | +10 % | +0.5 | +20 % |
| **Heroic** | about +25 % | +20 % | +0.5 | +30 % |

The health bonus has a bit of luck in it, so two zombies next to each other can differ slightly.

### Which zone is where

| Place | Zone |
|---|---|
| Overworld | None |
| Deserts, jungles, snowy and icy biomes in the Overworld | Adventure 1 |
| Dungeons in the Overworld | Dungeon 1 to 6 |
| Ancient Cities | Heroic 3 |
| Boss arenas in the Overworld | Boss 4 |
| Nether | Adventure 3 |
| Dungeons in the Nether | Dungeon 3 to 5 |
| Boss arenas in the Nether | Boss 5 |
| End | Adventure 4 |
| Main island of the End | Heroic 5 |
| Dungeons in the End | Dungeon 5 and 6 |
| Boss arenas in the End | Boss 6 |
| Eclipsed Realm | Adventure 3 |
| Boss arenas in the Eclipsed Realm | Boss 5 |
| Otherside | None, but the Ancient Temples add 15 levels like a tier 3 dungeon |

Villages and ruins in the Nether are no safe places. They count like the land around them.

## The six dungeon tiers

This table puts both halves together, the levels and the zone:

| Tier | Levels | Health | Damage | Armor | XP | Wave |
|---:|---:|---:|---:|---:|---:|---:|
| **1** | +5 | - | - | - | - | normal |
| **2** | +10 | +15 % | +10 % | +0.5 | +20 % | ×1.5 |
| **3** | +15 | +30 % | +20 % | +1 | +40 % | ×2 |
| **4** | +20 | +45 % | +30 % | +1.5 | +60 % | ×2.5 |
| **5** | +25 | +60 % | +40 % | +2 | +80 % | ×3 |
| **6** | +30 | +75 % | +50 % | +2.5 | +100 % | ×3.5 |

- **Health** is a part of the basic health of the monster. It is added to the bonus of the level.
- **Damage** works on everything the monster has: its own damage, the bonus of the level and its weapon.
- **Wave** is how many monsters a spawner creates at once. The pause until the next wave gets shorter too, by 10 % for each tier above 1. In tier 6, it is only half as long. Break them first, or use them: a farm in a dangerous place is supposed to pay off.

**When you enter a dungeon,** its name appears on your screen, and your HUD shows its tier. The **Explorer's Compass** shows you the tier before you go there.

!!! note "The zone is bigger than the dungeon"
    The zone covers the whole area around a dungeon, like a box. The extra levels only count inside the building itself. So right next to the walls, you can already see **Dungeon 3**, but the Area Level only jumps up once you step inside.

## Examples

I calculated these examples with the rules above, for one player on Haven and the difficulty Normal. A normal zombie has 20 health and 3 damage.

| Monster | How its level adds up | Level | Health | Damage |
|---|---|---:|---:|---:|
| Zombie on the surface, at spawn | 1 | 1 | 20 | 3 |
| Zombie at Y -64, right under spawn | 1 + 28 for the depth | 29 | 107 | 8.8 |
| The same zombie in a cave biome | 1 + 28 + 3 for the biome | 32 | 116 | 9.4 |
| Wither Skeleton with a Stone Sword in a Nether fortress close to the portal | 35 + 15 for dungeon tier 3 | 50 | 176 | 21.6 |
| Zombie in a tier 6 dungeon, 3,000 blocks from spawn | 1 + 11 for the distance + 30 | 42 | 161 | 17.1 |
| Zombie in a tier 6 dungeon, 10,000 blocks from spawn | 40 + 30 | 70 | 245 | 25.5 |
| Zombie on the main island of the End | 55 | 55 | 205 | 25.2 |

??? note "One example step by step"
    The zombie in the tier 6 dungeon, 3,000 blocks from spawn:

    - **Level:** 1 + 3,000 × 0.0039 = 12.7, rounded down to 12. Plus 30 for the dungeon: **42**.
    - **Health:** 20 × (1 + 42 × 0.15 + 0.75 for the zone) = **161**.
    - **Damage:** (3 + 42 × 0.2) × 1.5 for the zone = **17.1**.

Your armor lowers the damage that arrives. Monsters that carry a weapon hit harder than in the table.

## All dungeons by tier

Here you find all <!-- structure count -->372 structures that have a tier, with the names of the Explorer's Compass. Similar ones are in one line.

<!-- structures: start -->

=== "Tier 1"

    148 structures, +5 levels.

    | Mod | Structures |
    |---|---|
    | Minecraft | Igloo, Mineshaft, Mineshaft Mesa, Pillager Outpost, Swamp Hut |
    | Adventure Dungeons | Ruins (Desert, Snow, Standard) |
    | Apotheosis | Tower (Leaf, Main, Sand, Spruce) |
    | ChoiceTheorem's Overhauled Village | Pillager Outpost (Badlands, Beach, Dark Forest, Desert, Jungle, Mountain, Plains, Savanna, Snowy, Swamp, Taiga) |
    | Deeper Additional Structures | Deep Spawner 1 |
    | Dungeons and Taverns | Badlands Miner Outpost, Conduit Ruin, Deepslate Camp, Desert Ruins, Illager Camp, Jungle Ruins, Mangrove Witch Hut, Shrine Combat Tier 1, Wild Ruin |
    | Friends & Foes | Iceologer Cabin, Illusioner Shack |
    | Immersive Structures | Bandit Camp |
    | Loot & Explore | Frozen Outpost |
    | MineColonies | Amazon Camp, Barbarian Camp |
    | Mo' Structures | Ice Tower, Pillager Mines, Pirate Ship |
    | Moog's Mineshafts Reimagined | Mineshaft (Dark Oak, Desert, Jungle, Mesa, Mushroom, Snowy) |
    | Repurposed Structures | Igloo (Grassy, Mangrove, Mushroom, Stone), Mineshaft (Birch, Dark Forest, Desert, Icy, Jungle, Ocean, Savanna, Stone, Swamp, Taiga), Outpost (Badlands, Birch, Desert, Giant Tree Taiga, Icy, Jungle, Mangrove, Oak, Ocean, Savanna, Snowy, Taiga), Witch Hut (Birch, Dark Forest, Giant Tree Taiga, Mangrove, Oak, Taiga) |
    | Terralith | Frosted Dungeon, Mining Outpost, Old Refinery, Sunken Tower |
    | Towns and Towers | Pillager Outpost (Badlands, Beach, Birch Forest, Classic, Desert, Flower Forest, Forest, Grove, Iberian, Jungle, Meadow, Mediterranean, Mushroom Fields, Nilotic, Ocean, Old Growth Taiga, Oriental, Rustic, Savanna, Savanna Plateau, Snowy Beach, Snowy Plains, Snowy Slopes, Snowy Taiga, Sparse Jungle, Sunflower Plains, Swamp, Swedish, Taiga, Tudor, Wooded Badlands) |
    | When Dungeons Arise | Abandoned Temple, Bandit Village, Illager Campsite, Jungle Tree House, Mushroom Mines |
    | When Dungeons Arise: Seven Seas | Small Yacht |
    | YUNG's Better Dungeons | Skeleton Dungeon, Small Dungeon, Spider Dungeon, Zombie Dungeon |
    | YUNG's Better Mineshafts | Mineshaft (Acacia, Desert, Dripstone, Ice, Jungle, Lush, Mesa, Mushroom, Oak, Overgrown, Red Desert, Spruce, Spruce Snowy) |
    | YUNG's Better Witch Huts | Witch Circle, Witch Hut |

=== "Tier 2"

    84 structures, +10 levels.

    | Mod | Structures |
    |---|---|
    | Minecraft | Desert Pyramid, Jungle Pyramid, Mansion |
    | Adventure Dungeons | Trialrooms, Underground Camp |
    | Deeper Additional Structures | Deep Spawner 2 |
    | Dungeons and Taverns | Bunker, Creeping Crypt, Illager Hideout, Shrine Combat Tier 2, Shrine Tower, Witch Villa |
    | Friends & Foes | Illusioner Training Grounds |
    | Immersive Structures | Dark Tower, El Dorado, Pyramid |
    | Loot & Explore | Deadeye Hideout, Deadeye Treasure, Glacial Tomb, Holy Church, Holy Mosque, Holy Shrine, Monarch's Temple, Outpost (Ranger Oak, Tundra Hunter, War Archer, Warrior), Paladins Recruiting, Rogue Hideout, Small Holy Church, Thiefs Guild, Tower (Frost, War Archer, Wizards Arcane, Wizards Earth, Wizards Fire, Wizards Frost, Wizards Water, Wizards Wind), Warrior Turret, Wizards Caravan, Wizards Small Tower 1, Wizards Small Tower 2 |
    | Mo' Structures | Big Pyramid, Killer Bunny Castle, Pillager Factory, Sphinx |
    | Moog's Temples Reimagined | Temple (Badlands, Desert, Jungle) |
    | Repurposed Structures | Forest Pyramid Flower, Mansion (Birch, Desert, Jungle, Mangrove, Oak, Savanna, Snowy, Taiga), Ocean Temple, Pyramid (Badlands, Dark Forest, Giant Tree Taiga, Icy, Jungle, Mushroom, Ocean, Snowy), Taiga Temple |
    | Terralith | Mage Tower (Autumn, Spring, Summer, Winter) |
    | When Dungeons Arise | Bandit Towers, Bathhouse, Illager Windmill, Mining System, Monastery, Small Blimp, Thornborn Towers |
    | When Dungeons Arise: Seven Seas | Pirate Junk |
    | YUNG's Better Desert Temples | Desert Temple |
    | YUNG's Better Jungle Temples | Jungle Temple |

=== "Tier 3"

    43 structures, +15 levels.

    | Mod | Structures |
    |---|---|
    | Minecraft | Ancient City, Fortress, Monument, Stronghold, Trial Chambers |
    | Adventure Dungeons | Bygonedungeon, Murkydungeon |
    | Deeper Additional Structures | Deep Spawner 3 |
    | Deeper and Darker | Ancient Temple |
    | Dungeons and Taverns | Shrine Combat Tier 3, Stray Fort, Undead Crypt |
    | Friends & Foes | Citadel |
    | Loot & Explore | Arcane Monolith, Earth Monolith, Fire Monolith, Frost Monolith, Water Monolith, Wind Monolith |
    | Mo' Structures | The Castle In The Sky |
    | Moog's Mineshafts Reimagined | Deep Dark Mineshaft Underground |
    | Moog's Ocean Structures | Ocean Temple |
    | Moog's Temples Reimagined | Stronghold |
    | Repurposed Structures | Monument (Desert, Icy, Jungle), Ocean Ancient City, Overworld City |
    | Sea Dwellers | Dragon Seadwellers |
    | When Dungeons Arise | Illager Corsair, Illager Fort, Illager Galley, Infested Temple, Mechanical Nest, Plague Asylum, Scorched Mines, Undead Pirate Ship |
    | When Dungeons Arise: Seven Seas | Corsair Corvette, Unicorn Galleon, Victory Frigate |
    | YUNG's Better Nether Fortresses | Fortress |
    | YUNG's Better Ocean Monuments | Ocean Monument |
    | YUNG's Better Strongholds | Stronghold |

=== "Tier 4"

    64 structures, +20 levels.

    | Mod | Structures |
    |---|---|
    | Minecraft | Bastion Remnant, Nether Fossil |
    | Adventure Dungeons | Coldlair |
    | BetterNether | Ghast Hive, Jungle Temples, Nether City, Pyramid |
    | Dungeons and Taverns | Illager Manor, Nether Keep, Nether Port, Nether Skeleton Tower (Crimson, Soul, Warped, Waste), Piglin Camp, Piglin Donjon, Piglin Outstation, Shrine Combat Tier 4, Skeleton Camp (Crimson, Soul, Warped, Waste), Toxic Lair, Trident Trial Monument |
    | Eternal Nether | Catacomb, Piglin Manor |
    | Moog's Mineshafts Reimagined | Nether Mineshaft |
    | Moog's Nether Structures | Dragon Arena, Hanging Spire, Large Arena, Mega Fortress, Nether Tower, Small Arena, Warped Citadel, Warped Tower |
    | Moog's Temples Reimagined | Nether Temple |
    | Repurposed Structures | Jungle Fortress, Mineshaft (Basalt, Crimson, Nether, Soul, Warped), Nether Ancient City, Nether City, Nether Monument, Nether Pyramid, Nether Ruins, Nether Stronghold, Outpost (Basalt, Crimson, Nether Brick, Soul, Warped), Shipwreck (Crimson, Nether Bricks, Warped), Temple (Basalt, Crimson, Nether Wasteland, Soul, Warped), Underground Bastion |
    | When Dungeons Arise | Coliseum, Foundry |

=== "Tier 5"

    19 structures, +25 levels.

    | Mod | Structures |
    |---|---|
    | Minecraft | End City |
    | Dungeons and Taverns | End Lighthouse, End Ship, Lone Citadel, Shrine Combat Tier 5 |
    | Eternal Nether | Citadel |
    | Moog's End Structures | Enderkeep Courtyard, Enderwatch Tower, Starlight Voyager |
    | Repurposed Structures | End Ancient City, End Mineshaft, End Outpost, End Pyramid, End Ruined Portal, End Shipwreck, End Stronghold |
    | When Dungeons Arise | Heavenly Challenger, Keep Kayra, Typhon |

=== "Tier 6"

    14 structures, +30 levels.

    | Mod | Structures |
    |---|---|
    | Dungeons and Taverns | End Castle |
    | Moog's End Structures | Bloody Mary, Mega Ship (Basic, Crashed, Crashed 2, Crashed Deepslate, Deepslate, Deepslate 2, Deepslate 3), Phantom Citadel |
    | When Dungeons Arise | Aviary, Heavenly Conqueror, Shiraz Palace |

<!-- structures: end -->

**Boss arenas** have no tier. They are a zone of their own, and the monsters inside have the level of the land around them: Lich Tower, Monastery, Umvuthana Grove, Wrought Chamber, the resting place of Frostmaw, Void Blossom Cavern, Monarch's Castle, Cursed Pyramid, Ancient Factory, Sunken City, Frosted Prison, Acropolis, Gauntlet Arena, Burning Arena, Soul Blacksmith, Obsidilith Arena, Ruined Citadel, Hollow Citadel, Gravebound Catacombs and Forgotten Observatory. Who waits there is on the page [Bosses](bosses.md#all-bosses).

## What you get for the risk

- **Better gear in chests.** The Power Level of everything in a chest is the [Loot Level of the area](../progression/world-tier-and-power-level.md#how-a-drop-gets-its-power-level). In a tier 4 dungeon, that is 4.
- **Better gear from monsters.** For them, the level of the monster, the zone and your World Tier count, and the highest one wins.
- **More drops.** In a dungeon, monsters can drop an [extra item](../progression/rarities.md#dungeons), and every chest has a small chance for a Unique or a Mythical.
- **More XP.** A level 40 monster gives three times the normal XP. In a dungeon, it is even more.

## More players

Each further player makes all monsters a bit stronger. It counts how many players are in the world, not how many are next to you. After five players, it stays the same.

| Players | 1 | 2 | 3 | 4 | 5 and more |
|---|---:|---:|---:|---:|---:|
| Damage of monsters | - | +3 % | +6 % | +9 % | +12 % |
| Health of monsters | - | +5 % | +10 % | +15 % | +20 % |

## Area Level and zones on your screen

The two displays under your minimap come from my mod **Perilscope**:

- **Area Level** is the level of the monsters that spawn where you stand. It is always there, and its color goes from green to red.
- **The zone** only appears while you are inside one. Villages and ruins are green, everything else goes from yellow to red.

With scanners, you also get the structures and monster levels around you onto your map, see [Structures and monster levels](../interface/hud-and-interface.md#structures-and-monster-levels).

Press <kbd>Numpad /</kbd> to move them. Drag a display to another place, change its size with the mouse wheel, or hide it with a right-click. More about it is on the [GitHub page of Perilscope](https://github.com/Drehverschluss/perilscope).

The quest chapter **Peril & Power** explains the danger zones too, and gives you rewards for it.

## Special enemies

### Renegades

![Four Renegades: Archer, Wizard, Warrior and Paladin](../assets/images/world/renegades.jpg){ width="1280" height="470" loading=lazy }

Renegades are adventurers like you, only not friendly. They come from my mod **Renegades**, wear the armor of their class and fight with its skills.

- **Ten classes:** Warrior, Rogue, Paladin, Archer, Wizard, Priest, Elemental Wizard, Berserker, Bard and Forcemaster.
- **They are rare.** Every minute, each player has a chance of 3 % that one appears, 24 to 64 blocks away. That is about two per hour. Sometimes they bring company, but there are never more than three close to you.
- **They come at any time and nearly anywhere:** day and night, on the surface and in caves, in the Overworld, the Nether and the End. Only your colony is safe.
- **They do not disappear** when you walk away.
- **They get a level** like every other monster, and their gear gets a Power Level that fits it. So they are as strong as the loot they carry.
- **They drop what they wear,** each piece with a chance of 50 %. It is already used, with 25 to 75 % of its durability left. You have to be part of the fight.

They have a chance for rare loot too, see [What special enemies drop on top](../progression/rarities.md#what-special-enemies-drop-on-top). How each class fights is in the [wiki of Renegades](https://github.com/Drehverschluss/Renegades/wiki/Classes).

### Monsters with a class

In dungeons and other structures, **one in five** monsters has a class. It carries weapons and spells of the RPG classes: it can throw you back, root you, poison you or appear behind you. These monsters have more health and armor than their normal cousins, so deal with them first.

| Where | Who you meet |
|---|---|
| Most places in the Overworld | Fallen Paladin, Zombie Warrior, Zombie Brawler, Skeleton Ranger, Pillager Arbalist, Vindicator Berserker |
| Pillager outposts, mansions and other Illager buildings | Pillager Arbalist, Vindicator Berserker |
| Deserts and badlands | Desert Rogue |
| Swamps | Bogged Venomshot, Mire Reaver |
| Oceans, rivers and beaches | Tidecaller, Kelpguard |
| Snowy biomes, also outside of structures | Stray Frostcaller, Stray Tundra Hunter |
| Nether fortresses, soul sand valleys, basalt deltas | Ashen Pyromancer, Wither Crusader |
| Bastions and the rest of the Nether | Piglin Deadeye, Piglin Bard, Piglin Assassin |
| End | Void Arcanist, Void Warden, Void Priest |

- **Spawners** give you one too, about every twentieth time.
- **Villages and taverns** are free of them.
- They never drop the gear they carry.

### Monsters with a weapon

Monsters with a sword, an axe or another melee weapon fight like you do: they wind up and swing in an arc.

- **You see it coming.** An armed monster waits half a second before it swings. Use the time for a [dodge roll](../character/classes-and-skills.md#dodge-roll), a block or a step back.
- **The swing hits everyone in front of it,** also your pets and villagers.
- **Monsters without a weapon** need a moment too, about a third of a second. If you are out of reach by then, they miss. Stepping to the side is not enough.

Renegades and the citizens, guards and raiders of MineColonies have their own way of fighting.

### Elites, Invaders and Brutal Bosses

- **Elites and Invaders** come from Apotheosis. You meet them from the World Tier Frontier on, and they have a name above their head. See [Special enemies](../progression/apotheosis.md#special-enemies).
- **Brutal Bosses** guard chests in dungeons. See [Brutal Bosses](bosses.md#brutal-bosses).

## The Eternal Frostsiege

In the snow, trouble can come to you. When you stand under the open sky in a **snowy or icy biome** of the Overworld, a Frostsiege can start. First you feel a "frightening shivering cold aura", then portals open around you, and the soldiers of the Frost Monarch come out in waves.

| | Easy | Normal | Hard |
|---|---:|---:|---:|
| Chance, checked every minute | 0.5 % | 1 % | 1.5 % |
| Waves | 3 | 4 | 5 |
| Portals for one player | 2 | 3 | 4 |
| Loot bag for everyone who helped | I | II | III |

- After a siege, you have peace for at least **two hours** of playing time.
- Each further player adds one portal, up to four more.
- **A bad omen** makes the siege harder, and your bag gets one step better.
- **Bags I and II** contain materials, drinks, golden apples and enchanted gear. **Bag III** has a chance of 50 % for a piece of RPG gear or a spell scroll, and **bag IV** always has one.
- **You can call one.** The Monarch's Crown, which the Frost Monarch drops, has an ability (<kbd>Shift</kbd> and right-click). Each use raises your chance for a siege by 5 %, up to 50 %.

If you build your colony in the snow, plan for strong walls and guards. If you do not want sieges, build it somewhere warmer.
