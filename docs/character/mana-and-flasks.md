---
description: "What spells cost, how you get more mana, mana potions, and how flasks refill in battle, with all tiers, affixes and drop chances."
---

# Mana & Flasks

Spells and skills cost mana, and flasks keep your life and mana up in a fight. This page shows you what everything costs, how you get more mana, how flasks refill and when a potion is the better choice.

Both systems are my own mods: [RunelessRPG](https://github.com/Drehverschluss/RunelessRPG/wiki) for the mana and [Flaskborne](https://github.com/Drehverschluss/Flaskborne/wiki) for the flasks. Here you find how they are set up in this pack, the wikis have every detail.

## Mana

The **blue orb on the right** of your HUD shows your mana: how much you have and how much fits in. Everyone starts with the same values:

| | At the start |
|---|---:|
| Maximum mana | 20 |
| Regeneration | 0.5 per second |

So an empty orb needs 40 seconds to fill up again. After a death, you come back with full mana.

**You will run out of mana at the start, and that is on purpose.** A few spells, and the orb is empty. A good mana pool is something you earn step by step, with armor, jewelry, enchantments and potions.

Normal attacks with a sword, an axe or a bow never cost mana.

### What spells cost

The tier of a spell decides its price. The skills of fighters are cheaper than the spells of casters:

| Tier | Where you find it | Spells | Class skills | Weapon skills |
|---:|---|---:|---:|---:|
| 0 | Wands | 4 | | |
| 1 | Staves, instruments, melee weapons | 5 | 3.75 | 2.5 |
| 2 | Books | 7 | 5.25 | |
| 3 | Books | 10 | 7.5 | |
| 4 | Books | 14 | 10.5 | |
| 5 | Books | 18 | 13.5 | |

- **Spells:** all Wizards, Stormcaller, Blightcaller, Priest and Paladin.
- **Class skills:** Warrior, Rogue, Archer with its three specializations, Berserker, Forcemaster and Bard.
- **Weapon skills:** the skill on the right-click of your [melee weapon](classes-and-skills.md#every-weapon-has-its-own-skill).
- The abilities of **relics** are free.

A few spells have their own price:

| Spell | Class | Mana |
|---|---|---:|
| Frostbolt | Frost Wizard | 3.5 |
| Lightning Bolt | Stormcaller | 3.5 |
| Arcane Missiles | Arcane Wizard | 10.5 |
| Fire Breath | Fire Wizard | 14 |
| Arcane Beam | Arcane Wizard | 20 |
| Firestorm | Fire Wizard | 20 |
| Blizzard | Frost Wizard | 28 |
| Hex Bolt | Blightcaller | 3.5 |
| Blight Burst | Blightcaller | 4 |
| Soul Rot | Blightcaller | 4 |
| Enfeeble | Blightcaller | 5 |
| Pestilence, Last Rites | Blightcaller | 10 |
| Drain Soul | Blightcaller | 20 |

Hold <kbd>Left Alt</kbd> over a spell book or a weapon to see the price for you. It is green when you can pay it right now.

**Not enough mana?** Then the spell is not cast at all, and you lose nothing.

### Channeled spells

Spells you hold, like Arcane Beam, Blizzard or Whirlwind, pay bit by bit while they run. If you stop early, you pay less. If your mana runs out, the spell ends. So you can start a Blizzard even if you do not have the full 28 mana.

### Make spells cheaper

Some gear lowers the **Mana Cost**. All of it adds up, but a spell never costs less than **half** of its price. The enchantment **Spell Infinity** on your weapon helps twice: it counts as another -20 % Mana Cost, and it moves the limit from 50 % down to 30 %.

**Overcharge** does the opposite: your spells cost more and get stronger for it. With 20 % Overcharge, a spell costs 20 % more mana and deals 10 % more damage or healing.

## Get more mana

### Armor

The armor of casters is the most reliable source. These are the values of a **full set**:

| Step | Casters | Paladin, Forcemaster, Bard |
|---|---|---|
| 1 | +20 mana, +0.4 per second | +16 mana, +0.2 per second, 1 % Mana Leech |
| 2 | +32 mana, +0.6 per second | +24 mana, +0.3 per second, 1 % Mana Leech |
| 3 | +40 mana, +0.8 per second | +32 mana, +0.4 per second, 1 % Mana Leech |
| 4 | +48 mana, +1 per second | +40 mana, +0.5 per second, 1 % Mana Leech |

- **Casters** are all Wizards, Stormcaller, Blightcaller and Priest. The steps are the ones from the [armor tables](classes-and-skills.md#the-classes-in-detail) of the classes.
- **Warrior, Rogue, Berserker and all archers get no mana from their armor.** They use enchantments, jewelry, Mana Leech and potions instead.
- A higher [Power Level](../progression/world-tier-and-power-level.md#power-level) raises the mana and the regeneration of a piece by 10 % per level.

### Mana Leech

Mana Leech gives you back a part of the damage you deal as mana. It is the best way for fighters and archers, because they hit all the time.

- **Mana Leech** works with weapon damage. It gives you at most 2.5 mana per second.
- **Spell Mana Leech** works with direct spell hits and has no such limit.
- If you hit several enemies at once, the first one counts fully and all others only a quarter.

### Enchantments

| Enchantment | Goes on | Effect per level |
|---|---|---|
| **Manafused** | Armor | +3 mana |
| **Lucid** | Armor | +0.05 mana per second |
| **Mana-Stabilized** | Armor | -2 % Mana Cost |
| **Cerulean** | Magic weapons | +6 mana |
| **Resplendent** | Magic weapons | +0.1 mana per second |
| **Azure** | Magic weapons | -4 % Mana Cost |
| **Inspired** | Magic weapons | +5 % Overcharge |
| **Mana-Thirsty** | Melee weapons, bows, crossbows | 1.5 / 2.5 / 3.5 % Mana Leech |
| **Resonant** | Magic weapons | 1 / 2 / 3 % Spell Mana Leech |

- In loot you find them up to level V. A strong Enchanting Table goes higher.
- **Mana-Thirsty** and **Resonant** only come from loot and end at level III.
- Lucid and Resplendent are half as strong here as in the wiki of the mod.

### Jewelry and relics for mana

![Lapis Band, Amethyst Charm, Bound Mana Shard, Echoing Bell and Lens of Clarity](../assets/images/character/mana-starter.png){ width="612" height="132" loading=lazy }

**For the start,** two pieces are craftable and cost almost nothing. The three relics are loot of the first tier:

| Item | Slot | What it gives | How you get it |
|---|---|---|---|
| **Lapis Band** | Ring | +4 mana | 3 Copper Ingots and 1 Lapis Lazuli |
| **Amethyst Charm** | Necklace | +0.15 mana per second | String, Copper Ingot and Amethyst Shard |
| **Bound Mana Shard** | Relic | +6 mana, +0.1 mana per second | Loot |
| **Echoing Bell** | Relic | 10 % chance on a hit to get 5 mana, every 20 seconds at most | Loot |
| **Lens of Clarity** | Relic | Use it: -25 % Mana Cost for 8 seconds, every 60 seconds | Loot |

With two Lapis Bands and an Amethyst Charm, you start with 28 mana instead of 20.

![The unique rings and necklaces of RunelessRPG](../assets/images/character/mana-jewelry.png){ width="492" height="252" loading=lazy }

**Later,** you can find unique jewelry. It is loot only, and you can wear each piece once:

| Item | Slot | What it gives |
|---|---|---|
| **Wellspring Band** | Ring | +20 % mana, +8 mana, +0.2 mana per second |
| **Tranquil Pendant** | Necklace | +12 mana, +10 % regeneration, -6 % Mana Cost |
| **Hungering Band** | Ring | +2 % Mana Leech, +5 % Attack Speed, +8 mana |
| **Arcane Echo** | Necklace | +1.5 % Spell Mana Leech, +8 % Spell Power, +3 % Spell Critical Chance |

And there are two sets of a ring and a necklace. The bonus needs both pieces:

| Set | For | Ring | Necklace | Set bonus |
|---|---|---|---|---|
| **Ascendant** | Casters | +10 % Overcharge, +4 % Spell Haste | +15 mana, +10 % Spell Critical Damage | Every cast gives a charge with +8 % Overcharge, up to 5. They are gone 4 seconds after your last cast |
| **Bloodprice** | Fighters and archers | +6 % Attack Damage, +1.5 % Mana Leech | +4 maximum health, +10 mana | When your mana is empty, you pay with health: 1 health for 2 mana. It stops at 30 % of your health |

More about them is in the wiki of the mod: [jewelry and sets](https://github.com/Drehverschluss/RunelessRPG/wiki/Jewelry-and-Sets) and [relics](https://github.com/Drehverschluss/RunelessRPG/wiki/Relics).

Where you find all these pieces is on the page [Rarities, Uniques & Mythicals](../progression/rarities.md#jewelry-for-your-mana).

[Affixes](../progression/apotheosis.md#affixes-for-casters) and [gems](../progression/apotheosis.md#the-gems-of-this-pack) on your gear can give mana too. Look for the **Gem of the Wellspring** and the **Gem of Flux**.

## Mana potions

You brew them at a normal **Brewing Stand**. Start with a Potion of Mana, it is the base for all others:

| Potion | What it does | Brewed from |
|---|---|---|
| **Potion of Mana** | 25 % of your mana at once | Awkward Potion + Lapis Lazuli |
| **Potion of Mana II** | 50 % of your mana at once | Potion of Mana + Glowstone Dust |
| **Magical Stability** | -15 % Mana Cost for 3 minutes | Potion of Mana + Amethyst Shard |
| **Magical Stability**, long | -15 % Mana Cost for 8 minutes | Magical Stability + Redstone |
| **Borrowed Power** | For 30 seconds, you can keep casting below zero, down to minus half of your maximum | Potion of Mana + Fermented Spider Eye |
| **Mana Harvest** | Defeated monsters drop mana orbs for 3 minutes, with a chance of 50 % | Potion of Mana + Rabbit's Foot |
| **Mana Harvest**, long | The same for 8 minutes | Mana Harvest + Redstone |
| **Mana Harvest II** | The same with a chance of 100 %, for 90 seconds | Mana Harvest + Glowstone Dust |

Splash and lingering potions work too, so you can help your friends. You also find mana potions in chests, and the **Wizard Merchant** sells them: Mana for 2 emeralds, Magical Stability for 3 and Mana II for 4.

!!! warning "Mana Sickness"
    After a mana potion, you have **Mana Sickness** for 20 seconds. In that time, further mana potions only give you a quarter of their normal amount. Milk does not help. The cloud of a lingering potion and mana flasks do not cause it.

!!! danger "Borrowed Power strikes back"
    If you are still below zero when the effect ends, it hurts: 10 % of your maximum health for every 10 % of mana you owe, up to half of your health. Armor does not help.

### Mana orbs

![Mana orbs of different sizes, the biggest one sparkles](../assets/images/character/mana-orbs.jpg){ width="1000" height="340" loading=lazy }

These small blue orbs only drop while you have **Mana Harvest**. Walk over one to get **3 % of your mana**. Orbs that lie close together merge, up to five of them. They stay on the ground for 30 seconds, and your friends can pick them up too.

If you defeat several monsters in the same moment, for example with an area spell, only the first one has the full chance. Every other one has a quarter of it. This also goes for Mana Harvest II.

Bosses drop none when they die. Instead, your hits on a boss have a chance of 10 % to create one near you, or 20 % with Mana Harvest II.

## Why are there no runes?

The class mods normally use runes: every spell needs a stone from your inventory. In this pack, mana replaces them completely. So you do not have to craft stacks of stones and carry them around, and you plan your spells in the fight instead.

- The recipes for runes and rune pouches are gone.
- Where a chest would have runes, you find a **Potion of Mana** instead.
- The Wizard Merchant sells mana potions instead of runes.
- The **Rune Crafting Altar** still exists. It is the workstation of the Wizard Merchant.

## Flasks

A potion is gone after one sip, a flask is not. You carry **up to two flasks**, and every monster you defeat refills them.

| Key | What it does |
|---|---|
| <kbd>Ctrl</kbd> + <kbd>1</kbd> | Drink from the first flask |
| <kbd>Ctrl</kbd> + <kbd>2</kbd> | Drink from the second flask |

- **Right-click** with a flask in your hand puts it into a free slot. On the character screen, both slots are in the small box to the left of your inventory. In your HUD, they are above the left end.
- Drinking takes no time and does not slow you down.
- Sips add up. You can drink again while the last one still works, or from both flasks at once.
- You can wear two flasks of the same kind.

The keys are red in the settings, but they work, see [Controls](../start/controls.md#why-the-flask-keys-are-red).

### The kinds of flasks

![All 16 flasks with their four tiers, and the materials for quality](../assets/images/character/flasks.png){ width="1200" height="618" loading=lazy }

- **Life or Mana:** what it restores.
- **Flask or Vial:** a flask gives more, but over 5 seconds. A vial gives less, but at once.

All of them restore a **share of your maximum**, so they grow with you. With 20 health, a Corked Life Flask heals 5. With 100 health, it heals 25.

| Tier | Name | Flask, over 5 seconds | Vial, at once | Charges | Full sips |
|---:|---|---:|---:|---:|---:|
| 1 | Corked | 25 % | 15 % | 30 | 3 |
| 2 | Silvered | 30 % | 18 % | 30 | 3 |
| 3 | Blacksteel | 35 % | 21 % | 40 | 4 |
| 4 | Gilded | 40 % | 24 % | 40 | 4 |

Every sip costs 10 charges.

### Craft your first flask

Tier 1 needs no special station. Put the three things anywhere into the crafting grid:

| Ingredients | You get |
|---|---|
| Glass Bottle + Glistering Melon Slice + Redstone | Corked Life Flask |
| Glass Bottle + Glistering Melon Slice + Sugar | Corked Life Vial |
| Glass Bottle + Lapis Lazuli + Redstone | Corked Mana Flask |
| Glass Bottle + Lapis Lazuli + Sugar | Corked Mana Vial |

Make one of them right at the start, together with the quest chapter [Flaskborne](../start/quest-chapters.md#gameplay).

### Refill your flasks

Only flasks in a flask slot get charges, and both get the full amount.

| What you defeat | Charges |
|---|---:|
| Monster | 2 |
| Animal without an owner | 1 |
| **Renegade** | 10 |
| **Apotheosis elite or Invader** | 10 |
| **Brutal Boss** | 10 |
| Miniboss | 15 |
| Boss | 30 |
| A hit on a boss, every 2 seconds at most | 2 |

- So five normal monsters give you one sip back.
- Kills with arrows, spells, pets and summons count for you as well.
- Normal monsters and animals give at most 10 charges per second. If your fire storm kills twenty zombies at once, you do not get 40.
- Renegades, elites, Invaders and Brutal Bosses only give charges when you defeat them, not for hits.
- Machines, farms and colony guards do not refill your flasks.

### Better flasks

You cannot craft tier 2 to 4, and you cannot upgrade a flask to the next tier. You have to find it.

**Bosses.** Every boss can drop one flask and one flask template. Minibosses have half the chance.

| Boss tier | Flask | Chance | Template | Value of the template |
|---|---|---:|---:|---|
| 1 | Silvered | 25 % | 30 % | anything |
| 2 and 3 | Blacksteel | 30 % | 40 % | the upper three quarters |
| 4 to 6 | Gilded | 35 % | 50 % | the upper half |

**Special enemies.** Normal monsters never drop flasks, but these do:

| Enemy | Flask | Template |
|---|---:|---:|
| Apotheosis Invader | 25 % | 25 % |
| Brutal Boss | 15 % | 25 % |
| Apotheosis elite | 10 % | 4 % |
| Renegade | 10 % | 3 % |

Here the tier depends on the level of the enemy and on your [World Tier](../progression/world-tier-and-power-level.md#world-tier), the better one counts. The value of a template follows the same tiers as with bosses.

| Tier | Level of the enemy | Or your World Tier |
|---|---|---|
| Silvered | up to 44 | Haven, Frontier |
| Blacksteel | 45 to 74 | Ascent |
| Gilded | 75 and higher | Summit, Pinnacle |

**Chests.** Nearly every chest in a structure can have flasks, shards and templates, except the ones in villages:

| Chest | Flask | Tier | Shards | Template |
|---|---:|---|---:|---:|
| Any chest in the Overworld | 4 % | Silvered, sometimes Blacksteel | 8 % | 3 % |
| Dungeons, temples, mineshafts and many bigger structures | 8 % | Silvered | 8 % | 6 % |
| Strongholds, mansions, ancient cities, Nether fortresses and other hard places | 6 % | Blacksteel | 15 % | 10 % |
| End cities, bastion treasure rooms, ominous vaults and the best treasure rooms | 5 % | Gilded | 15 % | 12 % |
| Any other chest in the Nether | 5 % | Blacksteel, sometimes Gilded | 15 % | 4 % |
| Any other chest in the End | 5 % | Gilded | 15 % | 5 % |

In some big structures, the real chance is a bit lower, because their chests hold only a limited number of items.

Where the bosses are is on the page [Bosses](../world/bosses.md#all-bosses), and which structure is how dangerous is on the page [Dungeons & Difficulty](../world/dungeons-and-difficulty.md#all-dungeons-by-tier).

### Affixes

A flask can carry one **prefix** and one **suffix**. Prefixes change the flask itself, suffixes help you for about 5 seconds after a sip. You get them from **Flask Templates**.

![A template, a flask and a Tempered Bead in the Smithing Table](../assets/images/character/flask-affix.png){ width="706" height="336" loading=lazy }

Put the **template**, your **flask** and a **Tempered Bead** into a Smithing Table. A new prefix replaces the old prefix, a new suffix the old suffix.

Some examples:

| Affix | Kind | What it does |
|---|---|---|
| **Generous** | Prefix | 10 to 20 % more healing or mana |
| **Thrifty** | Prefix | 10 to 25 % fewer charges per sip |
| **Welling** | Prefix | The flask refills on its own, 10 to 20 charges per minute |
| **Desperate** | Prefix | Only for Life Flasks, not for vials. Below 35 % life, the whole sip works at once, but it gives 15 % less. The rarest one |
| **of the Wind** | Suffix | 10 to 20 % more speed |
| **of Stone Skin** | Suffix | 6 to 12 % less damage taken |
| **of Clean Blood** | Suffix | Removes poison and keeps it away |

The value is rolled when the template drops, and **you cannot reroll it**. Better sources give better values. All 17 affixes are in the [wiki of Flaskborne](https://github.com/Drehverschluss/Flaskborne/wiki/Affixes).

### Shards, beads and quality

Old flasks are not useless. Put one alone into the crafting grid to break it down into **Flask Shards**:

| You break down | Shards |
|---|---:|
| Corked flask | none |
| Silvered flask | 1 |
| Flask Template | 2 |
| Blacksteel flask | 3 |
| Gilded flask | 5 |

1. Nine shards make an **Unfired Bead**.
2. A furnace turns it into a **Tempered Bead**.
3. Put your flask and the bead into a Smithing Table and leave the place for the template empty. The flask gets **+1 % quality**.

Quality goes up to **+20 %** and raises both the amount of a sip and the charges. A Gilded Life Flask with full quality heals 48 % instead of 40 %, and it holds 48 charges. That takes 20 beads, so it is a goal for the long run. You need one bead for every affix too.

### What happens when you die?

Your flasks stay in their slots, and after the respawn they are **full** again. Everything else about dying is on the page [Death & Graves](death-and-graves.md).

## Flask or potion?

Normal potions still exist, and both have their place.

| | Flask | Potion |
|---|---|---|
| Use | Again and again | Once |
| Space | Its own slot | Your hotbar |
| Life | 15 to 40 % of your maximum | Healing: 4 health, Healing II: 8 health |
| Mana | 15 to 40 % of your maximum, no Mana Sickness | 25 or 50 % at once, then Mana Sickness |
| Speed | At once, also while you fight | You have to stop and drink |

- **At the start,** Healing II gives you more than your first flask, so keep a few for emergencies. With every extra heart, the flask gets better and the potion stays the same.
- **For bosses,** take both. Flasks refill with your hits, and a Potion of Mana II gives you half of your mana in the moment you need it.
- **For long trips,** flasks win. Every fight refills them.
- **Only potions** give you effects like Regeneration, Magical Stability or Mana Harvest.

**Which two flasks?** A life flask is always a good idea. Casters usually take a mana flask as the second one. Fighters can take a life vial next to their flask, for the moment when 5 seconds are too long.
