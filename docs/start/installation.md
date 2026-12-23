---
description: "How to install the pack, how much RAM it needs, which Java arguments I recommend, what to expect on the first start and how to update."
---

# Installation & Requirements

This page shows you what the pack needs, how to install it and what to expect on the first start.

## Requirements

| What | Version |
|---|---|
| Minecraft | Java Edition **1.21.1** |
| Mod loader | NeoForge **21.1.268**, installed automatically with the pack |
| Java | **21**, the CurseForge app brings it along |
| Memory (RAM) for the pack | at least **8 GB**, I recommend **12 GB** |

The pack has more than 400 mods, so it needs clearly more memory and a longer start than normal Minecraft.

## Install with the CurseForge app

The CurseForge app is the way I recommend, because it installs the right mod loader and all mods for you.

1. Install the [CurseForge app](https://www.curseforge.com/download/app) and choose Minecraft.
2. Search for **ImmersiveRPG & MineColonies**, or open the [project page](https://www.curseforge.com/minecraft/modpacks/immersiverpg-minecolonies) and press **Install**.
3. Wait until the download has finished.
4. Set the [memory](#memory) and add the [Java arguments](#java-arguments).
5. Press **Play** and be patient, the [first start](#the-first-start) takes a while.

### Memory

This is the memory (RAM) you allocate to the game.

| Setting | Memory |
|---|---|
| Minimum | 8 GB |
| What the pack comes with | 10 GB |
| **Recommended** | **12 GB** |

!!! warning "Do not go above 12 GB"
    More does not make the pack faster, and it can cause problems for Java.

In the CurseForge app, you set it for this pack only:

1. Open the pack under **My Modpacks**.
2. Click the three dots next to **Play** and choose **Profile Options**.
3. Turn on your own memory setting, move the slider to 12 GB (about 12,000 MB) and confirm.

The setting for all packs is under **Settings → Minecraft → Java Settings**. The names can differ a little between versions of the app.

### Java arguments

I recommend these two arguments for smooth gameplay:

```
-XX:+UseZGC -XX:+ZGenerational
```

They switch Java to a different way of cleaning up memory, called Generational ZGC. It works while the game keeps running, so you get fewer small stutters. Put them into the field for additional Java arguments in the Java settings of your launcher.

## The first start

The first start takes **several minutes**, and that is normal. The game loads more than 400 mods and prepares their data. On my fast PC, it takes about two minutes to the title screen and about one more minute into a world. On slower PCs it takes longer.

The window can look frozen during that time. Let it work, and do not close it. Creating a new world also takes longer than in normal Minecraft, because the terrain is much more complex.

## Shaders

The pack comes with the shader **Complementary Unbound** with **Euphoria Patches**. It is already turned on and set to the **Popular** preset with colored light.

Does your game not run smoothly? Then start with the shader, because it makes the biggest difference. Press <kbd>O</kbd>, and click **Shaders: Enabled** to turn it off.

If you want to keep it, a lighter [profile](../interface/graphics-and-performance.md#shader-profiles) already helps a lot. All tips for a smooth game are under [More FPS](../interface/graphics-and-performance.md#more-fps).

## Distant Horizons

**Distant Horizons** shows the world far beyond your normal render distance. In a new world, stand still for three to five minutes, and it builds a rough surface around you. Details like trees and villages only come from areas that already exist. That keeps the game smooth, and it means your view fills up while you explore.

If you want a wide view with all details from the start, you can generate an area in advance with **Chunky**, which is included. This is optional.

??? note "Generate an area in advance in singleplayer"
    The commands need cheats. If your world does not have them, press <kbd>Esc</kbd>, choose **Open to LAN** and allow cheats there.

    ```
    /chunky world minecraft:overworld
    /chunky center 0 0
    /chunky radius 5000
    /chunky shape square
    /chunky start
    ```

    - The radius is in **blocks**.
    - `/chunky progress` shows how far it is, `/chunky pause` stops it and `/chunky continue` goes on.
    - For very large areas, restart the game every 40,000 to 50,000 chunks. Chunky continues where it stopped.

How far you see and how to change it is under [The far view](../interface/graphics-and-performance.md#the-far-view). For a server, there are more tips under [Generate the world in advance](../server/index.md#generate-the-world-in-advance).

## Updates

1. **Back up your world.** Click the three dots next to **Play**, choose **Open Folder** and copy your world from the `saves` folder to a safe place.
2. **Read the [changelog](../help/changelogs/index.md)** of the new version. Newer changelogs have a section **Existing worlds** that tells you what changes for your world.
3. **Update** the pack in the CurseForge app.

You usually do not need a new world. If an update ever needs one, I say so clearly in the changelog and on Discord. New structures only appear in areas you have not explored yet, and your key settings stay as they are.

## Other launchers

Some other launchers can import modpacks from CurseForge. That can work, but I only test the pack with the CurseForge app, so I cannot promise anything there. If you use another launcher, check the memory, Java 21 and the NeoForge version yourself.

## If the game does not start

1. Check that the pack has at least 8 GB of memory, and not more than 12 GB.
2. Close other big programs and start the pack again.
3. If you added or updated mods yourself, try it without your changes.
4. Still no luck? Open a post in the bug reports forum on my [Discord](https://discord.gg/Gv7RK8czWy).

Please attach these files to your post. You find them with **Open Folder** in the menu of the pack:

- the newest file in the `crash-reports` folder, if there is one
- `latest.log` from the `logs` folder

Also tell me the version of the pack and whether you changed anything.
