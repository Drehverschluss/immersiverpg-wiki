---
description: "A tour of your screen: the HUD with its two orbs, health bars, minimap, character screen, tooltips, inventory helpers and the camera."
---

# HUD & Interface

This page is a tour of your screen: what every part of the HUD means, what the other displays tell you, and how to read your character screen and the tooltips. You also learn how to move and change almost everything.

All keys are on the page [Controls](../start/controls.md). Here, I only name the ones you need right now.

## Your screen at a glance

![The whole screen with numbers on every display](../assets/images/interface/screen-tour.jpg){ width="1600" height="848" loading=lazy }

| | What it is | What it tells you |
|---:|---|---|
| **1** | [HUD](#the-hud) | Your life, mana, spells, hotbar, armor and level |
| **2** | Flask slots | Your two flasks and how full they are, see [Flasks](../character/mana-and-flasks.md#flasks) |
| **3** | Effects | Good effects on the left, bad ones on the right |
| **4** | [Creature panel](#health-bars) | Name, level, life and armor of the creature in front of you |
| **5** | [Health bar](#health-bars) | The life of a creature, right above its head |
| **6** | Info box | What you are looking at: the block or creature and the mod it comes from |
| **7** | [Minimap](#the-map) | The land around you, with the time, your position and the biome |
| **8** | Area Level | How strong monsters are here, see [Area Level and zones on your screen](../world/dungeons-and-difficulty.md#area-level-and-zones-on-your-screen) |
| **9** | Pickup list | What you just picked up and how many of it you have now |

## The HUD

The HUD comes from my mod **Hudscope**. It replaces the hearts, the hunger bar and the hotbar of normal Minecraft with two orbs and a belt. In this pack, mana, spells, dodge rolls and effects all have their place in it.

### The orbs

![The life orb in eight states: health, low health, absorption, freezing, poison, fatal poison, wither and riding](../assets/images/interface/orb-states.png){ width="1174" height="668" loading=lazy }

The **left orb** is your life. Its color tells you what is wrong with you:

| What you see | What it means |
|---|---|
| **Red** | Your life |
| **The orb pulses** | You have a quarter of your life or less |
| **A golden layer with `+12`** | Extra life from absorption, for example from a golden apple |
| **Green** | Poison |
| **Dark green** | Fatal Poison. Unlike normal poison, it can kill you. |
| **Dark gray** | Wither |
| **Ice blue** | You are freezing |

The **right orb** is your [mana](../character/mana-and-flasks.md#mana). It blinks when you do not have enough mana for a spell.

Both orbs have a thin ring around them:

| Ring | What it shows |
|---|---|
| **Left ring, orange** | Your **hunger**. The yellow line in it is your saturation. With food in your hand, it blinks and shows how much the food fills. |
| **Left ring, pink** | While you ride: the life of your mount |
| **Right ring, green** | Your **stamina** for the Paraglider, or for your wings while you fly |
| **Right ring, red** | You are exhausted and have to recover first |
| **Right ring, white** | Your **air** under water |

### The belt

![The belt with artifacts, cast bar and class resources above it](../assets/images/interface/belt.png){ width="1476" height="300" loading=lazy }

| Part | What it shows |
|---|---|
| **Shield** | Your armor as a number. The more armor toughness you have, the darker the shield gets from below. At 12 or more, it is completely dark. |
| **Upper row** | Up to nine spells with their keys. On cooldown, a slot is dark and counts the seconds. From one minute on, it shows minutes, like `2M`. |
| **Lower row** | Your offhand on the left, then your hotbar |
| **Medallion** | Your XP level. It fills up from below until the next level. |
| **Blue arrows with <kbd>R</kbd>** | Your dodge rolls |

The color of a spell slot tells you where the spell comes from:

| Frame | The spell comes from |
|---|---|
| **Blue** | Your weapon |
| **Purple** | Your spell book |
| **Gold** | A relic or another accessory |
| **Silver** | Your armor or a set bonus |
| **Gray** | Anything else |
| **Dashed** | Free slot |

While you hold <kbd>Left Alt</kbd>, the upper row turns dark. Then your number keys belong to the hotbar again.

### Above the belt

These parts only show up when there is something to show:

- **Cast bar:** appears in the middle while you cast, in the color of the magic school. Messages like "On Cooldown" or "Missing Mana" appear in the same place.
- **Artifacts on cooldown:** on the left. From four on, a number counts the rest.
- **Class resources:** on the right, with their stacks. The number turns gold when you have all of them.

| Class resource | Full at |
|---|---:|
| Arcane Charge | 3 |
| Stored Charge | 5 |
| Blessed Strikes | 6 |
| Rage | 10 |
| Slice & Dice | 10 |
| Arcane Overflow | 10 |

### Effects

Good effects sit to the left of the life orb with a green frame. Bad effects sit to the right of the mana orb with a red frame, and neutral ones next to them with a gray frame.

- The small bar at the bottom of an effect is the time it has left. In the last 10 seconds, the effect blinks.
- The number in the corner is the level of the effect, from level 2 on.
- Each side has room for nine effects. If there are more, the last place counts them, for example `+3`.

You find all effects with their names and exact times on your [character screen](#the-character-screen).

### The looks

![The HUD in the Overworld, in the Nether and in the End](../assets/images/interface/hud-looks.png){ width="1600" height="1027" loading=lazy }

The HUD changes its look with the dimension:

| Where you are | Look |
|---|---|
| **Nether** | Nether Fortress |
| **End** | End |
| **Everywhere else** | Forge |

There are ten looks to choose from: Forge, Nether Fortress, Archwood, Arcane Purple-Gold, Deepslate with Diamond, Deepslate with Ores, Geode, End, Vanilla and Vanilla (Riveted). You see all of them in the [wiki of Hudscope](https://github.com/Drehverschluss/Hudscope/wiki/Themes).

To pick another one, open the [settings](#change-the-hud) and click the button next to **Theme**. If you want to keep it in every dimension, turn off **Theme by Dimension**.

Do you like real pixel art better? Turn on the resource pack **Hudscope Pixel Themes**, it is already there. How that works is explained under [Optional packs](graphics-and-performance.md#optional-packs).

### Change the HUD

Type `/hudscope config` in the chat, or open **Mods → Hudscope → Config** in the pause menu. You see every change on your real HUD right away.

These are the settings most players ask for:

| Setting | In this pack | What you can change |
|---|---|---|
| **Numbers** | On | Hide the numbers in the orbs |
| **Low Health Pulse** | 25 % | When the life orb starts to pulse, or never |
| **Sloshing** | On | Turn it off for calm liquid in the orbs |
| **XP Display** | In the Medallion | Show a classic XP bar between the two rows instead |
| **Keys** | On | Hide the keys on the spell slots |
| **Cooldown Numbers** | On | Show only the dark veil without seconds |
| **Left Side** and **Right Side** | Beside the Orb | Show the effects above the orbs or in the upper corners |
| **Remaining Time** | Bar | Show the time of effects as a number, or not at all |
| **Lift the Chat** | Automatic | Always or never move the chat above the life orb |

### Move the parts of the HUD

![The layout editor with a frame and a name on every part](../assets/images/interface/layout-editor.jpg){ width="1308" height="736" loading=lazy }

With `/hudscope layout` you open the layout editor. Every part gets a frame with its name.

- **Drag** a part with the left mouse button. It snaps to edges, to the middle and to its old place.
- **Right-click** a part to detach it from the belt, to reset it or to hide it. The belt, the orbs and the cast bar cannot be hidden.
- **Arrow keys** move the selected part pixel by pixel.
- **Bring forward** and **Send backward** in the right-click menu decide which part lies in front. <kbd>Page Up</kbd> and <kbd>Page Down</kbd> do the same.
- Your dodge rolls are a part of their own, called **Roll Charges**. You can move, detach or hide them too.
- **Undo** takes back your last step, and **Reset All** brings back the layout of the pack.

The editor shows example data, so you can also place parts that are empty right now. Every detail is in the [wiki of Hudscope](https://github.com/Drehverschluss/Hudscope/wiki/Layout).

!!! info "The flask slots move separately"
    They belong to my mod Flaskborne. Open **Mods → Flaskborne → Config → Edit layout** to move them.

## More on your screen

### Health bars

The mod **Health Bars** shows you the life of every creature that is hurt, in two places:

- **Above its head:** name, level, life and a bar. Creatures with full life have no bar.
- **On the left edge of your screen:** a panel with a picture of the creature in front of you, its level, its life and its armor. It works up to 16 blocks away.

When you hit something, the damage jumps out as a red number. Green numbers are healing.

The color of the bar tells you what kind of creature it is:

| Color | Creature |
|---|---|
| **Red** | Monsters |
| **Green** | Friendly creatures |
| **Blue** | Water creatures |
| **Yellow** | Ambient creatures like bats |
| **White** | Everything else |

The people of your colony have no health bar, so your town does not turn into a forest of bars. Their names stay visible, thanks to my small mod **HealthBars NameTag Fix**.

In the shoulder camera, the panel shows the creature your character faces, and that is slightly left of your crosshair. More about it is under [Known Issues](../help/known-issues.md#health-bar-of-the-creature-you-look-at).

### The map

**JourneyMap** draws the round minimap in the upper right corner and the big map on <kbd>J</kbd>.

- Above the minimap you see the time of day, below it your position and the biome.
- Monsters, animals, villagers, pets and other players show up as icons.
- When you die, the map marks the place with a red cross.
- With scanners, you also see [structures and monster levels](#structures-and-monster-levels) on both maps.

The chunks you claim have their own map on <kbd>M</kbd>. FTB Chunks also has a minimap, but I turned it off, because one is enough.

#### Structures and monster levels

![The map with colored markers for structures, the legend and the monster levels](../assets/images/interface/journeyscope-map.webp){ width="1280" height="720" loading=lazy }

My mod **[Journeyscope](https://www.curseforge.com/minecraft/mc-mods/journeyscope)** marks the structures you discover on your map and colors the land by the level of its monsters. Light is low, dark red is high. In this pack, you need two scanners for it:

- The **Structure Scanner** finds structures around you.
- The **Danger Scanner** measures the monster levels around you.

| Tier | Structure Scanner | Danger Scanner |
|---|---|---|
| **1 Copper** | 24 blocks: kind, name and height | 2 chunks, only on the surface |
| **2 Brass** | 48 blocks, also the zone and the dungeon tier | 4 chunks, only on the surface |
| **3 Amethyst** | 80 blocks, also the monster level and the depth | 8 chunks, in caves and in the Nether 4 |
| **4 Grand Scanner**, both in one | 128 blocks, shows everything | 12 chunks, in caves and in the Nether 6, plus the layer above and below you |

- **Where it works:** in your main hand, in your offhand or in the accessory slot **Informational**, in the second tab of the small box on your [character screen](#the-character-screen). There is only one of these slots, and the Fish Finder uses it too. So wear one scanner and hold the other one. In your inventory, a scanner does nothing.
- **Only scanned places show up.** Once they are on the map, they stay there, even without a scanner. A "?" means that your scanner cannot recognize this yet, so come back with a better one.
- **Right-click a marker** to choose **Mark as Done** or **Create Waypoint**.
- **Buttons and legend:** the buttons on the right side of the big map show or hide structures, done structures and monster levels, and a click on a line in the legend hides that kind of structure.

![A scanner in the slot Informational, in the second tab of the small box on the character screen](../assets/images/interface/scanner-slot.png){ width="612" height="294" loading=lazy }

??? note "Recipes of the scanners"
    You can only craft scanners, there are none in chests.

    | Scanner | Ingredients |
    |---|---|
    | **Copper Structure Scanner** | 6 Copper Ingots, Glass, Redstone Dust, Compass |
    | **Copper Danger Scanner** | 6 Copper Ingots, Glass, Redstone Dust, Spider Eye |
    | **Brass Structure Scanner** | Copper Structure Scanner, 6 Gold Ingots, Diamond, Amethyst Shard |
    | **Brass Danger Scanner** | Copper Danger Scanner, 6 Gold Ingots, Diamond, Blaze Rod |
    | **Amethyst Structure Scanner** | Brass Structure Scanner, 4 Iron Ingots, 3 Amethyst Shards, Echo Shard |
    | **Amethyst Danger Scanner** | Brass Danger Scanner, 4 Iron Ingots, 3 Amethyst Shards, Echo Shard |
    | **Grand Scanner** | Both Amethyst Scanners, Nether Star and Ender Dragon Scales, which the [Ender Dragon](../world/bosses.md) drops |

Everything else about the map is in the [wiki of Journeyscope](https://github.com/Drehverschluss/Journeyscope/wiki).

### All displays

| Display | What you see | Mod |
|---|---|---|
| **Info box** | At the top of the screen: the block or creature you look at, its tool, its content or its growth. It also knows Create machines, the mining tiers of Silent Gear, and the people and fields of your colony. | Jade with its addons |
| **Area Level and zone** | Under the minimap: how dangerous this place is | Perilscope, [my mod](../world/dungeons-and-difficulty.md#area-level-and-zones-on-your-screen) |
| **Boss bars** | New bars at the top of the screen, many bosses have their own design | Enhanced Boss Bars |
| **Titles** | A large title when you enter a biome, a dimension or the area of a Waystone | Traveler's Titles |
| **Advancements** | A wide plaque at the top instead of the small box in the corner | Advancement Plaques |
| **Pickup list** | In the lower right corner: the items and XP you just picked up | Loot Journal |
| **Light beams** | A beam above valuable items on the ground, see below | Loot Beams: Refork |
| **Party** | The members of your party | Better Party |

??? note "Which items have a light beam"
    You can see from afar if a drop is worth the walk:

    | Item | Effect |
    |---|---|
    | Normal items and Common | None |
    | Uncommon, Rare and Epic | Sparks in the color of the rarity |
    | Legendary and Mythical | A light beam and sparks |
    | Unique | A **red** beam and red sparks |
    | Gear with affixes, and Apotheosis gems | Always a beam, in the color of the Apotheosis rarity |
    | Diamonds, Nether Stars, Totems of Undying, End Crystals and Wither Skeleton Skulls | Always a beam |

    What the rarities mean is on the page [Rarities, Uniques & Mythicals](../progression/rarities.md).

## The character screen

![The character screen with armor, accessories, flasks and attributes](../assets/images/character/character-screen-caster.jpg){ width="960" height="542" loading=lazy }

<kbd>E</kbd> opens the character screen of my mod **Gearscope**. It shows everything you wear, your inventory and all your attributes in one place, and it updates live while you change your gear.

- **Left strip:** your armor, your offhand and your backpack.
- **Around your character:** heart amulet, necklace, cape and wings at the top, rings and gloves at the hands, spyglass, belt, lantern and quiver at the waist, bracelets and shoes at the bottom.
- **Right strip:** hat, face, spell book, relic and totem.
- **Small box on the lower left:** everything else, sorted into tabs. Your flask slots are here too.
- **Crafting:** the 2×2 grid next to your inventory. A click on its arrow shows the recipes.

Good to know:

- **Hide an accessory:** every accessory slot has a small switch in its corner. It hides the item on your character, but you keep its effect.
- **Cosmetic slots:** the colored button above your character switches to slots that only change your look. They work for armor too.
- **Open your backpack:** right-click it with an empty cursor. When you close it, you are back on the character screen.
- **Close with <kbd>E</kbd>:** the key also closes chests, furnaces and backpacks.

### Attributes, resistances and effects

![The Resists tab with the tooltip of one damage type](../assets/images/interface/gearscope-resists.jpg){ width="1220" height="552" loading=lazy }

The scroll on the right has three tabs:

| Tab | What it shows |
|---|---|
| **Attributes** | All your values, sorted into groups. Green is better than the basic value, red is worse. Hover over a line to see where every point comes from. |
| **Resists** | How much less damage you take, for every kind of damage. Types with 0 % are listed too, so you see what you are missing. |
| **Effects** | All active effects with their level and time |

A click on the name of a group folds it up. With the small checkbox at the top, **Hide unchanged**, you only see the values your gear changes.

Armor can protect you less against big hits. So the tooltip in the **Resists** tab shows you what your armor takes away from hits of different sizes, from a quarter up to all of your life.

### Change the look

The character screen uses the **Hudscope** style to match your HUD. The button with the palette lets you switch to **Original**, **Vanilla** or **Ashen**. More about the screen is on the [GitHub page of Gearscope](https://github.com/Drehverschluss/Gearscope).

### The other screens

| Key | Screen |
|---|---|
| <kbd>Shift</kbd> + <kbd>E</kbd> | The normal Minecraft inventory |
| <kbd>X</kbd> (hold) | A small selection menu for Shulker Boxes and arrows |

There is no extra screen for accessories. All of their slots are on the character screen.

## Tooltips

![The tooltip of a weapon compared with the equipped one](../assets/images/interface/tooltip-compare.png){ width="688" height="649" loading=lazy }

My mod **Statscope** sorts the tooltips of weapons, armor, jewelry and tools into clear sections. They are always in the same order:

1. **Name and rarity** with its stars
2. **Kind of item**, its [Power Level](../progression/world-tier-and-power-level.md#power-level) and how many enchantments fit on it
3. **The most important value in large print**, for example attack damage or armor
4. **Affixes and effects**, see [Affixes](../progression/apotheosis.md#affixes)
5. **Sockets and enchantments**
6. **Set bonus and spells**
7. **Durability**

The icons in front of the attributes come from resource packs, among them my **Attribute Icons+Description Collection**.

### More details with a key

The last line of a tooltip tells you which keys work:

- <kbd>Left Alt</kbd> explains abilities and spells.
- <kbd>Left Ctrl</kbd> shows how good a roll is and where every number comes from.
- <kbd>Left Shift</kbd> compares the item with what you wear. ▲ is better, ▼ is worse, and red lines are what you would lose.

The whole list, also for Silent Gear items, is under [Reading tooltips](../start/controls.md#reading-tooltips).

### Change the tooltips

There are four styles, and the pack uses **Hybrid**. To switch while you play, give a key to **Tooltip: style** and **Tooltip: comparison mode** in the key settings. All styles with pictures are in the [wiki of Statscope](https://github.com/Drehverschluss/Statscope/wiki/Styles).

## Inventory and recipes

These helpers make your life easier. The keys for them are under [Inventory and storage](../start/controls.md#inventory-and-storage) and [Recipes](../start/controls.md#recipes-jei).

### Recipes

**Just Enough Items (JEI)** shows you every item on the right side of your inventory. Press <kbd>R</kbd> to see how to make it and <kbd>U</kbd> to see what it is good for. The green recipe book of Minecraft is gone, because JEI does its job better.

??? note "What the addons add to JEI"
    | Addon | What you can look up |
    |---|---|
    | **Advanced Loot Info** with ALI Compat | Where an item drops: chests, monsters, blocks and trades, with the chances |
    | **Advanced Worldgen Info** | Where and how deep ores and other blocks generate |
    | **Just Enough Resources** with JER Integration | Which enchantments an item can have |
    | **Just Enough Professions** | Which block gives a villager which profession |
    | **Just Enough Breeding** | What you breed every animal with |
    | **Just Enough Effect Descriptions** | What an effect does and where it comes from |
    | **Create JEI Compat** | Long Create recipes with several steps, spread over pages |
    | **Silent Gear JEI** | Silent Gear materials and parts |

??? note "All inventory helpers"
    | Mod | What it does |
    |---|---|
    | **Inventory Sorter** | Sorts the inventory under your mouse with a middle click |
    | **Mouse Tweaks** | Drag items with the mouse button held, and move single items with the mouse wheel |
    | **TrashSlot** | A slot for things you do not need. The last item stays in it, so you can take it back. |
    | **Item Highlighter** | Marks items you just picked up, until you hover over them |
    | **Immersive UI** | Small animations: the item under your mouse gets bigger, rare items sparkle, and all items of the same kind move together |
    | **Quark** | Buttons to sort chests and to move everything at once |
    | **Polymorph** | A button to choose the result, if the same recipe makes more than one item |
    | **AppleSkin** | Shows how much a food fills |
    | **Enchantment Descriptions** | Explains what an enchantment does |
    | **Beautiful Enchanted Books** | Every enchantment has its own book, so you find it at a glance |

??? note "Helpers in menus"
    | Mod | What it does |
    |---|---|
    | **Controlling** with **Searchables** | Search for keys in the key settings and find keys that are used twice |
    | **Better Advancements** | A larger screen for your advancements |
    | **Clickable Advancements** | Click an advancement in the chat to open it |
    | **YUNG's Menu Tweaks** | Right-click a button to go one step back, and move sliders with the mouse wheel |
    | **Certain Questing Additions** | Small visual improvements for the quest book |
    | **Explorer's Compass RPG** | Shows the difficulty of every structure in the Explorer's Compass, with filters for dimension and tier |
    | **Boss Checklist** with my **Boss Checklist Additions** | All bosses with their real stats, see [Bosses](../world/bosses.md) |
    | **QuarkPonders** | Animated guides for Quark, like the ones of Create |
    | **Packed Packs** with my **Packscope** | A better screen for [resource packs](graphics-and-performance.md#resource-packs) |

## Camera

You can play the pack in first person or with the **shoulder camera** of Shoulder Surfing Reloaded. It looks over the shoulder of your character, and you still have a crosshair. That helps in fights, because you also see what comes from the side.

- <kbd>F5</kbd> switches between first person, from behind, from the front and the shoulder camera.
- <kbd>U</kbd> switches to the other shoulder.
- The arrow keys, <kbd>Page Up</kbd> and <kbd>Page Down</kbd> move the camera.
- While you hold <kbd>Left Alt</kbd>, you can look around without turning your character.

| Mod | What it does |
|---|---|
| **First-person Model** | You see your own body in first person. <kbd>F6</kbd> turns it off. |
| **Freecam** | <kbd>F4</kbd> lets your camera fly away while your character stays where it is. It comes back as soon as you take damage. |

All camera keys are under [Camera](../start/controls.md#camera) on the page Controls.
