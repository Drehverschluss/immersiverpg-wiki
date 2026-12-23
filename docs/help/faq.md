---
description: "Answers to the questions I get most often: RAM, FPS, strong monsters, skill points, World Tier, flasks, runes, graves and servers."
---

# FAQ

These are the questions I get asked most often, sorted by topic. Click a question to open the answer. If you are new to the pack, [Getting Started](../start/getting-started.md) is the better place to begin.

## Installation and updates

??? question "How much memory (RAM) does the pack need?"
    At least 8 GB, and I recommend 12 GB. The pack comes with 10 GB. More than 12 GB does not help and can cause problems for Java. How to change it is explained under [Memory](../start/installation.md#memory).

??? question "The first start takes forever. Is that normal?"
    Yes. The game loads more than 400 mods, and that takes several minutes. Do not close the window, even if it looks frozen. More about it under [The first start](../start/installation.md#the-first-start).

??? question "Do I need a new world when the pack updates?"
    Usually not. Back up your world, then update in the CurseForge app. Newer changelogs have a section **Existing worlds** that tells you what changes for your world. If an update ever needs a new world, I say so clearly there and on Discord.

    New structures from an update only appear in areas you have not explored yet.

??? question "I updated, but my keys and settings are not the ones from the wiki"
    The pack sets its keys, resource packs and options only on a new installation. When you update, you keep your own. You can change every key yourself, the page [Controls](../start/controls.md) shows you the defaults.

??? question "The game does not run smoothly. What can I do?"
    Start with the shader, it costs the most. Press <kbd>O</kbd> and turn it off, or open **Shader Pack Settings** and pick another **Profile**, for example **High**. That turns off the colored light.

    Then check that the pack has enough [memory](../start/installation.md#memory) and add the [Java arguments](../start/installation.md#java-arguments).

    The whole list, with Distant Horizons and the video settings, is under [More FPS](../interface/graphics-and-performance.md#more-fps).

## Getting stronger

??? question "Monsters hit really hard, even in level 1 areas. Is that normal?"
    Yes, at the very start. Many monsters carry weapons or have a class with their own attacks, so even level 1 monsters hurt until you have better gear. The level of a monster depends on the place: it rises with the distance to spawn, and much faster below sea level. More under [Monsters and their level](../start/getting-started.md#monsters-and-their-level), and all the rules are on the page [Dungeons & Difficulty](../world/dungeons-and-difficulty.md).

??? question "How do I get stronger?"
    Follow the quest chapter of your class, get the second armor tier of your class, spend your skill points, and wear rings, necklaces and flasks. Roll out of the way instead of trading blows. All tips are under [How to get stronger](../start/getting-started.md#how-to-get-stronger).

??? question "I get XP, but no skill points"
    The skill tree has its own XP. You only earn it by defeating monsters, and stronger monsters give more. XP from mining, smelting, fishing, trading and quests counts for your normal XP level.

    If you defeat many monsters in the same spot, it stops giving skill XP for a few minutes. Move on, and it works again.

??? question "My crafted armor doesn't count for the World Tier quests"
    That is how Apotheosis works. The quests only count gear with an Apotheosis rarity: a colored rarity and affix lines in the tooltip. Crafted gear has none.

    For **Frontier**, you need such an item in all five slots: helmet, chestplate, leggings, boots and weapon. Some monsters spawn with one and drop it, chests have them too, and later you can give your own gear a rarity at the Reforging Table. See the quest chapter **Reforging, Salvaging & Sigils**.

??? question "Can I lower my World Tier again?"
    No. You raise it by claiming the reward of the matching quest in **Rarity & Progression**, and there is no way back down. <kbd>Ctrl</kbd> + <kbd>T</kbd> only shows you the tiers. So wait with the reward until you feel ready.

??? question "I need Wither Bones for Heart Canisters, but the Nether kills me"
    The Nether starts at level 35, so it is meant for later, once you have better armor, jewelry and some enchantments. 3 bones and 1 Wither Skeleton Skull make 6 Wither Bones, and the skulls drop from Wither Skeletons in Nether fortresses. How strong they are there is in the [examples](../world/dungeons-and-difficulty.md#examples).

    With Create, there is an optional early way: haunting turns cobblestone into blackstone, and Crushing Wheels turn blackstone into a skull about once in 100 tries. You do not need it to get stronger, the canisters can wait.

## Flasks

??? question "My flask keys show up in red in the controls menu"
    That is only the display. <kbd>Ctrl</kbd> is also the sprint key and the numbers are also your hotbar, so the menu marks them. In the game, <kbd>Ctrl</kbd> + <kbd>1</kbd> and <kbd>Ctrl</kbd> + <kbd>2</kbd> drink from your flasks and do not switch the hotbar.

    If you use **Sprint: Toggle**, every sip also toggles sprinting. Then you might want to move the flask keys to <kbd>Alt</kbd> + <kbd>1</kbd> and <kbd>Alt</kbd> + <kbd>2</kbd>.

??? question "Where do I get better flasks and flask templates?"
    You craft flasks of tier 1. Better flasks and flask templates drop from [bosses](../world/bosses.md), Renegades, Brutal Bosses and Apotheosis elites and Invaders, and they lie in chests, more often in big structures. The harder the place, the better the flask and the stronger the template. Details are in the [wiki of Flaskborne](https://github.com/Drehverschluss/Flaskborne/wiki/Where-Flasks-Come-From).

??? question "Can I reroll an affix on my flask?"
    No. Its value is rolled when the template drops and never changes. A new template replaces the affix of the same kind (prefix or suffix), and the rest of the flask stays. Templates you do not need break down into Flask Shards.

??? question "Do I lose my flasks when I die?"
    No. They stay in their slots and are full again after you respawn.

## Magic and combat

??? question "I can't find any runes"
    There are none in this pack. Spells cost **mana** instead, the blue orb on your screen. You start with 20 mana, and it refills on its own. The recipes for runes are removed, and in chests you find Potions of Mana instead.

??? question "My area spells don't hit my friends"
    That is on purpose. Other players count as friendly, and so do villagers, guards, golems, cats and the people of your colony. Friendly targets are only hit by direct hits, not by area damage, chain jumps, clouds or summons. So you can cast next to your friends without hurting them.

    If you want to fight against each other, see [Spells in PvP](#for-server-owners).

??? question "Spell Resistance doesn't seem to do anything"
    It works: 10 points block 33 % of spell damage, 20 points 50 % and 60 points 75 %. One way to get it is the [Gem of the Wardstone](../progression/apotheosis.md#spell-resistance) in your boots.

    If you test it with `/damage`, the chat message always shows the number you typed in. Check your health instead.

??? question "Why don't I get critical hits when I jump?"
    The pack uses one system for critical hits, the one of the RPG Series. Every hit can be critical, depending on your critical chance, and jumping does not matter.

??? question "My weapon is broken, but still there. What now?"
    Tools, weapons and armor are not destroyed in this pack. They lose some of their stats while they wear out, and at 0 durability they stop working. Repair them on an anvil with their material, and they are as good as before. Only the normal wooden shield still breaks for good.

??? question "Who are these human-looking enemies that hit so hard?"
    **Renegades**, a mod I made for this pack. They are rare adventurers with a class and its abilities, and even at level 1 they are a real fight. When you beat them, they drop parts of their gear. Right now they all use the default skin, and most of their look comes from the armor they wear. More about them is under [Renegades](../world/dungeons-and-difficulty.md#renegades).

## Death and travel

??? question "What do I lose when I die?"
    Half of your XP and 10 % of the full durability of the gear you keep. You keep your hotbar, offhand, armor and all accessories. The rest of your inventory goes into a grave. See [When you die](../start/getting-started.md#when-you-die).

??? question "Why can everyone open my grave?"
    Graves are open right away, and there is no Grave Key. Death should cost you something, so you have to make your own way back. On the other hand, your friends can get your things for you.

??? question "My items on the ground are gone"
    About every 10 minutes, the mod DarkTimer clears old items, so they do not slow down the game. It only takes items that have been on the ground for at least a minute and have no player within 64 blocks. A "dark mage" warns you in the chat 10 minutes, 1 minute and 10 seconds before.

    Items close to you are safe from it, but they disappear after 5 minutes, as in normal Minecraft. So put what you need into a chest. Your grave is safe.

??? question "How do I see structures and monster levels on my map?"
    Craft a **Structure Scanner** and a **Danger Scanner**. Hold them in your hands, or wear one of them in the accessory slot **Informational**. Everything you scan stays on your map.

    The map only knows places you have scanned. To add one you visited before, go there again with a Structure Scanner. All tiers and recipes are under [Structures and monster levels](../interface/hud-and-interface.md#structures-and-monster-levels).

??? question "How do I travel fast?"
    Build **Waystones** and activate the ones you find. Traveling between them costs XP levels: the further, the more, but never more than 27. Going to another dimension always costs 27. With a **Return Scroll** or a **Warp Scroll**, the trip is free.

??? question "How long is a day?"
    One full day takes 60 minutes instead of 20: the day lasts 50 minutes and the night 10.

## Crashes

??? question "The game crashed when I picked up a villager, and now my world doesn't load anymore"
    This is fixed since v0.10.0-Beta, so please update the pack.

    It only happened in older versions, if you had hidden layers in First-person Model, for example armor in first person. If you cannot update yet, clear the hidden layers in the settings of First-person Model, or set `"hiddenLayers": []` in `config/firstperson.json`. Then the world loads again.

## For server owners

??? question "Spells don't hurt other players in PvP"
    That is the default of Spell Engine: other players count as friendly, and area damage does not hit them. You have two options:

    - **Teams:** put the opposing players into different teams with `/team add` and `/team join`. Then every spell hits them, and your own team stays safe.
    - **Free-for-all:** set `"minecraft:player"` to `"NEUTRAL"` in `config/spell_engine/server.json5` and restart the server. Area heals then no longer heal players outside your team.

??? question "Can I turn off the Renegades?"
    Yes. Set `spawnChance = 0.0` in the section `[spawns]` of `config/renegades-server.toml`. Spawn eggs and commands still work. How to turn off single classes is in the [FAQ of Renegades](https://github.com/Drehverschluss/Renegades/wiki/FAQ).

??? question "Can I make spells cost more or less mana?"
    Yes, in `config/runelessrpg-server.toml`:

    - **All spells:** `spellsMultiplier`, or `tierCosts` for each spell tier.
    - **Channeled spells:** `channelCostMode = "START"` makes them pay the full cost when they start.

    For single spells, you need a small datapack. `/runelessrpg cost <spell>` shows you the full calculation. Everything else is in the [wiki of RunelessRPG](https://github.com/Drehverschluss/RunelessRPG/wiki/Spell-Costs).

Everything about your own server, from the first start to updates, is on the page [Server Setup](../server/index.md).

## Questions about my mods

Are you using one of my mods outside of this pack? Each of them has its own FAQ:

| Mod | FAQ |
|---|---|
| Stormcaller, also for Fabric and Minecraft 1.20.1 | [Stormcaller FAQ](https://github.com/Drehverschluss/Stormcaller/wiki/FAQ) |
| Blightcaller | [Blightcaller FAQ](https://github.com/Drehverschluss/Blightcaller/wiki/FAQ) |
| RunelessRPG | [RunelessRPG FAQ](https://github.com/Drehverschluss/RunelessRPG/wiki/FAQ) |
| RunelessRPG Mana Bridge, for Iron's Spells and Ars Nouveau | [Mana Bridge FAQ](https://github.com/Drehverschluss/RunelessRPG-Mana-Bridge/wiki/FAQ) |
| Flaskborne | [Flaskborne FAQ](https://github.com/Drehverschluss/Flaskborne/wiki/FAQ) |
| Renegades | [Renegades FAQ](https://github.com/Drehverschluss/Renegades/wiki/FAQ) |
| Hudscope | [Hudscope FAQ](https://github.com/Drehverschluss/Hudscope/wiki/FAQ) |
| Statscope | [Statscope FAQ](https://github.com/Drehverschluss/Statscope/wiki/FAQ) |
| Packscope | [Packscope FAQ](https://github.com/Drehverschluss/Packscope/wiki/FAQ) |
| Apothic Accessories Fix | [Apothic Accessories Fix FAQ](https://github.com/Drehverschluss/Apothic_Accessories_Fix/wiki/FAQ) |

All links to my mods are on the page [About & Credits](about.md#my-mods-in-the-pack).
