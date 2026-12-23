---
description: "How to get more FPS, shader profiles, Distant Horizons, video settings, all resource packs in their order and the performance mods."
---

# Graphics & Performance

The pack comes with a shader, a far view, new textures and animations, and everything is already set up. This page shows you what does what, and what you can turn down if you want more FPS.

## More FPS

Your game does not run smoothly? Work through this list from top to bottom. The first points make the biggest difference.

| | What to do | Where |
|---:|---|---|
| **1** | Choose the shader profile **High** or lower. This turns off the colored light. | [Shader profiles](#shader-profiles) |
| **2** | Turn the shader off | [Turn it on or off](#turn-it-on-or-off) |
| **3** | Lower the quality or the distance of the far view, or turn it off | [Change the far view](#change-the-far-view) |
| **4** | Lower the **Render Distance** and the **Simulation Distance** | [Video settings](#video-settings) |
| **5** | Lower **Entity Distance**, so creatures and items show up later | [Video settings](#video-settings) |
| **6** | Turn off animations and particles you do not need | [Sodium Extra](#sodium-extra) |

!!! tip "Is it really the graphics?"
    If the game freezes for a moment again and again, or gets slower the longer you play, look at the memory first. How much the pack needs and which Java arguments I recommend is under [Memory](../start/installation.md#memory) and [Java arguments](../start/installation.md#java-arguments).

    New installations are limited to 60 FPS. If your game never shows more, that is the reason. You change it with **Max Framerate** and **VSync** in the video settings.

## The shader

![The view over a frozen bay with the shader and the far view](../assets/images/interface/far-view.jpg){ width="1600" height="700" loading=lazy }

The pack uses **Complementary Unbound** with **Euphoria Patches**. It gives you real shadows, moving water, fog and light that has the color of its source. It is turned on from the first start, with the **Popular** preset of Euphoria Patches. This preset makes ores and Nether Wart glow, adds nebulas and shooting stars to the night, and puddles to the rain.

### Turn it on or off

1. Press <kbd>O</kbd>.
2. Click **Shaders: Enabled** at the top of the list.
3. Click **Done**.

When you switch or change the shader, the game builds it again. Your screen can freeze for up to a minute, so give it some time.

### Shader profiles

![The settings of the shader with the profile on the left](../assets/images/interface/shader-settings.jpg){ width="1000" height="520" loading=lazy }

A profile changes all settings that cost FPS at once. From **High** downwards, you lose the colored light and the puddles. The rest of the Popular preset stays, for example the glowing ores and the night sky.

1. Press <kbd>O</kbd> and click **Shader Pack Settings**.
2. Click **Profile** until it shows what you want. A left-click goes forward, a right-click goes back.
3. Click **Apply**.

In the pack, the profile shows **Custom**, because the Popular preset turns on the colored light. From there, the first click takes you to **Potato**, and **High** is the fifth click.

| Profile | Colored light | Shadows up to | Good to know |
|---|:-:|---:|---|
| **Potato** | - | - | No real shadows, the fastest one |
| **Very Low** | - | 64 blocks | |
| **Low** | - | 96 blocks | |
| **Medium** | - | 128 blocks | First profile with light rays in the fog |
| **High** | - | 192 blocks | Close to the look of the pack, only without colored light. **Try this one first.** |
| **Very High** | ✔ | 192 blocks | About what the pack uses |
| **Ultra** | ✔ | 224 blocks | Adds reflections of the world around you |
| **Complementary** | ✔ | 256 blocks | Everything at maximum, only for very fast graphics cards |

You want the look of the pack back? Open **Configure Euphoria Patches** in the same menu and click **Profile** at the bottom until it shows **Visual Settings: Popular**. Then click **Apply**.

??? note "Why are there two shaders in the list?"
    `ComplementaryUnbound_r5.10.1.zip` is the original shader. When the game starts, the mod **Euphoria Patcher** takes it, adds Euphoria Patches and saves the result next to it, with `+ EuphoriaPatches` in its name. That is the one the pack uses.

    Please keep both. Without the original, Euphoria Patcher has nothing to work with after an update.

## The far view

Normal Minecraft ends where your render distance ends. **Distant Horizons** shows you a simplified world behind that, so you see mountains and castles long before you get there.

![Forests, snowy hills and a frozen sea all the way to the horizon](../assets/images/interface/horizons.jpg){ width="1400" height="742" loading=lazy }

In this pack, the far view is built in two steps:

- **The rough surface** comes on its own. In a new world, stand still for three to five minutes, and the land around you shows up in the distance, still without trees and buildings.
- **The details**, such as trees, villages and castles, only come from land that **already exists**. No new land is generated just for the view. That keeps the game smooth, and the view fills up while you explore.

If you want to see everything from the start, generate an area in advance with Chunky. How that works is under [Distant Horizons](../start/installation.md#distant-horizons) on the installation page.

### Messages you can ignore

- **"DH is generating chunks"** above your hotbar does not mean that new land is generated in your world. Distant Horizons builds the rough surface around you and loads the land that is already there. The message goes away when it is done. To hide it, set **Show Generation Progress** to **Disabled**.
- **"Chunky detected"** in the chat only tells you that both mods are installed. If you ever see holes in the far view after using Chunky, go there once, and they fill up.

### Change the far view

Press <kbd>Esc</kbd> and open **Options**. The small button to the left of the **FOV** slider opens the settings of Distant Horizons.

![The settings of Distant Horizons](../assets/images/interface/horizons-settings.jpg){ width="1100" height="530" loading=lazy }

| Setting | In this pack | For more FPS |
|---|---|---|
| **Enable Rendering** | True | **False** turns the far view off completely |
| **LOD Chunk Render Distance Radius** | 256 chunks, that is about 4,000 blocks | Try 128 or 64 |
| **Quality Preset** | 2. Low | **1. Minimum** |
| **Show Generation Progress** | Overlay | Does not change the FPS |
| **Enable Cloud Rendering** | True | **False** saves a little |

I keep the quality of the far view low, so the game runs faster. If your PC has power to spare, choose **3. Medium** or higher as the **Quality Preset**.

Distant Horizons draws its own clouds, but only in the Overworld. That is why the normal clouds of Minecraft are off.

Are you running a server? The settings for it are on the page [Server Setup](../server/index.md#distant-horizons).

## Video settings

A new installation starts with these settings. If you updated an older one, you kept your own.

| Setting | In this pack | Good to know |
|---|---|---|
| **Render Distance** | 12 chunks | Behind it, the far view takes over. 8 is a good value for slower PCs. |
| **Simulation Distance** | 12 chunks | How far away monsters move and plants grow. Lower values help your processor, not your graphics card. |
| **Max Framerate** | 60 fps | Raise it if your screen can show more |
| **VSync** | On | Prevents torn pictures |
| **GUI Scale** | 2 | Menus like the character screen are made for it |
| **Clouds** | Off | The far view draws its own |
| **View Bobbing** | Off | Calmer with the shoulder camera |
| **Entity Distance** | 100 % | How far away you see creatures and items |

You find them under **Options → Video Settings**. The menu is sorted by mods on the left side, with a search field at the top:

- **Sodium** has the normal settings. In **Performance** everything useful is already on, so you can leave it alone.
- **Iris** takes you to the shader packs.
- **LambDynamicLights** and **More Culling** have a few settings of their own.

### Sodium Extra

In the same menu, **Sodium Extra** lets you turn off single things: animations of water, lava, fire and portals, every kind of particle, the sky, the stars, or rain and snow. In **Extras** you can also show your FPS in the corner of the screen. In the pack, everything is on and the FPS display is off.

## Resource packs

The pack comes with a whole list of resource packs. They give it the medieval look, move the monsters and bring the icons and titles.

!!! warning "The order matters"
    When two packs change the same texture, the one that is higher in the list wins. If you move packs around, icons, titles or animations can disappear. You are free to add your own packs, just leave the others in their order.

### Open the list

![The resource pack screen with the marks of Packscope](../assets/images/interface/resource-packs.jpg){ width="1600" height="848" loading=lazy }

Open **Options → Resource Packs**. The screen comes from the mod **Packed Packs**: on the left is everything you can turn on, on the right is what is active. You can search on both sides, and drag packs with the mouse.

The small marks on the right come from my mod **Packscope**. They show you which pack overrides another one:

| Mark | Meaning |
|---|---|
| **Gray check mark** | It overrides another pack or is overridden, and that is on purpose |
| **Green or red arrow** | It overrides another pack, or it is overridden by one |
| **Yellow or red warning sign** | Something is worth a look, for example a pack that is completely covered by others |

Hover over a mark to see the names, and click it to see every single file. All marks are explained in the [wiki of Packscope](https://github.com/Drehverschluss/Packscope/wiki/Status-Icons).

### The packs and their order

??? note "All active packs from top to bottom"
    The pack at the top wins. Packs marked as *built-in* come with a mod and have no file of their own.

    | Pack | What it does |
    |---|---|
    | Accessorify 1.21.1 Resource Pack (*built-in*) | Pictures for the accessory slots and the selection menu of Accessorify |
    | RunelessRPG Spell Infinity text (*built-in*) | Corrects the description of Spell Infinity, because spells cost mana here |
    | Villager Pack: More Villagers (*built-in*) | Textures for the additional villager jobs |
    | **Fresh Colonists** | My pack. The people of your colony move as lively as the villagers. |
    | Create: Food, four packs (*built-in*) | Matching textures for the food of Create: Food, Create, Farmer's Delight, Cultural Delights and Minecraft |
    | **More Biome Edition Traveler's Titles** | My pack. Titles for the biomes of BetterNether, BetterEnd, YUNG's Cave Biomes, Environmental and Autumnity. |
    | **Attribute Icons+Description Collection** | My pack. Icons and explanations for the attributes in tooltips and on the character screen. |
    | Jolly Tooltips | Frames for the tooltips |
    | RPG Series Icons | Icons for the attributes of the RPG Series |
    | Icons - Armor & Food Remover | Leaves out the icons in the names of armor and food |
    | Icons | Small icons in menus, for enchantments, effects and buttons |
    | Quark x Fresh Animations | Matching textures for the cows and pigs of Quark |
    | AL's Scorpions & Crabs x Fresh Animations | Turns some spiders into scorpions and crabs |
    | AL's Spiders Revamped x Fresh Animations | New models for spiders |
    | Fresh Patch - Variants and Ventures | Fresh Animations for the monsters of Variants & Ventures |
    | Fresh Animations: Extensions | More models and animations for many animals and monsters, and for chests, boats and minecarts |
    | Fresh Animations: Player Extension | New animations for your own character |
    | Fresh Animations | New movements for the animals and monsters of Minecraft |
    | Better Lanterns | Lanterns and chains in 3D |
    | Modded Omelet | Spawn eggs that look like their creature |
    | **Traveler's Titles Conflict Fix** | My pack. Makes the next two packs work together. |
    | Biome Edition Traveler's Titles | Painted titles for biomes |
    | Visual Titles | Painted titles for dimensions |
    | Eating Animations x Quark | Eating animations for the food of Quark |
    | Ashen + Eating Animation, AppleSkin and Falling Leaves Support | Three small packs that bring the Ashen look to these mods |
    | **Ashen 16x** | The base of the whole look: medieval textures for blocks, items and menus |
    | Moonlight Dynamic Resources, Eating Animations Compat, Supplementaries Beans and Town Talk (*built-in*) | Small additions from mods |
    | Mod Resources (*built-in*) | The textures, sounds and texts of all mods |
    | Fragmentum Layer (*built-in*) | Files of the library Fragmentum, which Afterwear and Loot Journal use |
    | Default (*built-in*) | Minecraft itself |
    | Serilum Mod Translations (*built-in*) | Translations for the mods of Serilum, for example Starter Kit |

    Jolly Tooltips and More Villagers are marked as made for another version of Minecraft. They work fine.

### Optional packs

These two are in the list on the left. Click the arrow on the picture of a pack to turn it on, and then **Apply Packs**.

| Pack | What it does |
|---|---|
| **ImmersiveRPG Style** | My own pack for this modpack. Chests, Shulker Boxes, Iron Chests, backpacks, Pocket Storage, the terminals of Tom's Simple Storage and the trash slot get the dark stone look of the HUD. It has to be above Ashen 16x, so leave it at the top. |
| **Hudscope Pixel Themes** | All looks of the HUD as classic pixel art |

![A chest with the pack ImmersiveRPG Style](../assets/images/interface/style-chest.png){ width="358" height="381" loading=lazy }

### My own resource packs

You can also use my packs outside of this modpack:

- [Attribute Icons+Description Collection](https://www.curseforge.com/minecraft/texture-packs/attribute-icons-description-collection)
- [Fresh Colonists](https://www.curseforge.com/minecraft/texture-packs/fresh-colonists)
- [More Biome Edition Traveler's Titles](https://www.curseforge.com/minecraft/texture-packs/more-biome-edition-travelers-titles)

## Animations, effects and sound

Many small mods make the world feel alive. If one of them bothers you, you find its settings under **Mods** in the pause menu.

??? note "Animations and models"
    | Mod | What it does |
    |---|---|
    | **Entity Model Features** and **Entity Texture Features** | Make Fresh Animations and the other animation packs possible |
    | **Entity Player Compat** and the seven **EMF Compat** mods | Make these animations work together with fights, Create, gliding, emotes and more |
    | **Not Enough Animations** | You see in third person what a player does: eating, reading a map, climbing a ladder |
    | **Eating Animation** | Food gets smaller while you eat it |
    | **First-person Model** | Your own body in first person |
    | **Item Physic Lite** | Dropped items lie flat on the ground instead of floating |
    | **Fancy World Animations** | Doors, trapdoors, levers and many other blocks move smoothly. To change it, open **Mods → Fancy World Animations → Config** |
    | **Shoulder Surfing Reloaded** | The [shoulder camera](hud-and-interface.md#camera) |

??? note "Light, weather and particles"
    | Mod | What it does |
    |---|---|
    | **LambDynamicLights** | A torch in your hand lights up the area around you, and so do burning and glowing creatures |
    | **Falling Leaves** | Leaves fall from the trees |
    | **Particle Rain** | Softer rain, snow and storms |
    | **Subtle Effects** | Many small details, for example sparks above valuable items |
    | **Visuality: Reforged** | More particles, for example when you hit something |
    | **Explosive Enhancement: Reforged** | Explosions with fire, smoke and a shock wave |
    | **Dyed Flames** | Burning things have the color of the fire that lit them |
    | **Teleport Animation** | A short animation when you travel with a Waystone |
    | **Loot Beams: Refork** | [Light beams](hud-and-interface.md#all-displays) above valuable items |

??? note "Sound"
    | Mod | What it does |
    |---|---|
    | **Sound Physics Remastered** | Echo in caves, and sounds behind a wall are muffled |
    | **AmbientSounds 6** | Wind, birds, crickets and caves, depending on the biome and the time of day |
    | **Sounds** | New sounds for menus, blocks and items |
    | **TownTalk** | Voices for the people of your colony |

## Performance mods

These mods work in the background. You do not have to set up anything.

??? note "Rendering, only for your PC (14)"
    | Mod | What it does |
    |---|---|
    | **Sodium** | A new graphics engine for Minecraft, the most important one for your FPS |
    | **Sodium Extra** | More switches in the video settings |
    | **Reese's Sodium Options** | The clearer menu for the video settings |
    | **Iris Shaders** | Makes shaders work together with Sodium |
    | **Euphoria Patcher** | Adds Euphoria Patches to the shader |
    | **ImmediatelyFast** | Draws the HUD, text and items faster |
    | **Entity Culling** | Does not draw creatures and chests that are hidden behind walls |
    | **More Culling** | The same for leaves, item frames, paintings and signs |
    | **BadOptimizations** | Skips calculations that would not change anything |
    | **ScalableLux** | Faster light calculation |
    | **fix GPU memory leak** | Frees graphics memory that Minecraft would forget |
    | **Create Better FPS** | Draws Create machines faster |
    | **Colorwheel** | Makes Create machines work with shaders |
    | **Borderless Window** | Fullscreen without a delay when you switch to another window |

??? note "World and server, for everyone (21)"
    | Mod | What it does |
    |---|---|
    | **Lithium** | Speeds up the whole game logic without changing how it works |
    | **FerriteCore** | Needs less memory |
    | **ModernFix** | Faster start, less memory and many fixes |
    | **Concurrent Chunk Management Engine (C2ME)** | Loads and generates chunks on several processor cores |
    | **Chunk Sending** | Sends chunks to players in an even flow |
    | **Fast Async World Save** | Saves the world in the background, so the game does not stutter |
    | **Connectivity** | Fixes lost connections and login problems |
    | **Limited Chunkloading - Chunk Cleanup** | Unloads chunks some time after a player has left |
    | **Packet Fixer** | Prevents errors with very large data packets |
    | **Let Me Despawn** | Monsters that picked something up can disappear again. They drop it first. |
    | **Fast Noise** | Faster world generation |
    | **Immersive Optimization** | Creatures far away think less often |
    | **Structure Layout Optimizer** | Places large structures faster |
    | **Clumps** | Joins XP orbs into one |
    | **Fast Leaf Decay** | Leaves disappear quickly after you cut down a tree |
    | **Get it Together, Drops** | Joins the same items on the ground into one stack |
    | **DarkTimer** | Clears old items on the ground every 10 minutes, see below |
    | **AI Improvements** | Faster thinking for creatures |
    | **Log Begone** | Keeps the log file short |
    | **Distant Horizons** | The [far view](#the-far-view) |
    | **Chunky** | Generates land in advance |

!!! warning "Items on the ground disappear"
    About every 10 minutes, **DarkTimer** clears items that have been on the ground for at least a minute and have no player within **64 blocks**. A "dark mage" warns you in the chat 10 minutes, 1 minute and 10 seconds before. Items close to you disappear after 5 minutes, as in normal Minecraft. So pick up what you need and put it into a chest. Your [grave](../character/death-and-graves.md) is safe, because it is a block and not a dropped item.
