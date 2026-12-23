---
description: "Set up your own server: download, first start, memory, Distant Horizons and Chunky, updates, parties, claimed chunks and Waystones."
---

# Server Setup

You want to play with friends on your own server? This page takes you from the download to the first join. After that, it shows you how to prepare the world, how to update and which settings are worth a look.

**The short version:** download the server files from CurseForge, unpack them into an empty folder, run the start script, accept the EULA and play. Everything else on this page is optional.

## What you need

| What | |
|---|---|
| **Java** | 21 |
| **Memory** | 8 GB for the server alone. This is what the server files are set to. |
| **System** | Windows or Linux, there is a start script for both |
| **Server files** | The same version as the pack of your players |

If you host the server on the PC you play on, you need the memory for both: 8 GB for the server and the [memory for the game](../start/installation.md#memory) on top.

### Get the server files

Every version of the pack has its own server files. You find them on CurseForge with the [files of the pack](https://www.curseforge.com/minecraft/modpacks/immersiverpg-minecolonies/files): open the version you play and look for the server file. Its name ends with `Server.zip`.

| In the zip | What it is |
|---|---|
| `mods/` | All mods a server needs. Mods that only matter for your screen are left out. |
| `config/` and `kubejs/` | The settings, recipes and loot of the pack |
| `startserver.bat` and `startserver.sh` | The start scripts for Windows and Linux |
| `neoforge-21.1.268-installer.jar` | The installer of the mod loader |
| `user_jvm_args.txt` | Memory and Java arguments |
| `Server-README.txt` | A short version of this page |

There is no world and no `server.properties` in it. The server creates both on the first start.

## First start

1. **Unpack** the zip into an empty folder.
2. **Start the script:** `startserver.bat` on Windows, `startserver.sh` on Linux. On the first start, it installs NeoForge, and that takes a moment.
3. **Accept the EULA.** The console shows `EULA:` and waits for you. Read the [Minecraft EULA](https://aka.ms/MinecraftEULA). If you agree, type `true` and press <kbd>Enter</kbd>. If your hoster has no console for that, write `eula=true` into the file `eula.txt` instead.
4. **Wait.** Creating the world can take a few minutes, depending on your PC. When the console says `Done`, the world is there. After that, the server still calculates the loot lists for your players. That takes about another minute, and until then it does not react to commands or to players who join.
5. **Make yourself an operator:** type `op <your name>` into the console. Then you can use commands in the game.
6. **Join:** your players enter the address of your server under **Multiplayer**. They need the same version of the pack.

To stop the server, type `stop` into the console. That saves the world. Never just close the window.

??? note "Linux: the script does not start"
    Make it executable once, then start it:

    ```
    chmod +x startserver.sh
    ./startserver.sh
    ```

### The automatic restart

Whenever the server stops, the script starts it again after 10 seconds, also after a crash. Press <kbd>Ctrl</kbd> + <kbd>C</kbd> during these 10 seconds if you want to end it for good.

You can change how the scripts behave with three environment variables:

| Variable | What it does |
|---|---|
| `IRPG_MC_JAVA` | The full path to Java, if Java 21 is not the default on your system |
| `IRPG_MC_RESTART=false` | The server stays off after it stops |
| `IRPG_MC_INSTALL_ONLY=true` | Only installs NeoForge and writes `server.properties`, without starting the server |

??? note "Example for Windows"
    Create a new file next to the script, for example `start.bat`, and start that one:

    ```
    set IRPG_MC_RESTART=false
    call startserver.bat
    ```

## Server settings

On the first start, the script writes a `server.properties` with the values below. It never touches a file that is already there.

| Setting | Value | What it means |
|---|---|---|
| `allow-flight` | `true` | Nobody gets kicked while gliding with a Paraglider or flying with wings. Please keep it. |
| `difficulty` | `normal` | The same as a new world in singleplayer |
| `max-tick-time` | `180000` | The server waits 3 minutes before it treats a long hang as a crash |
| `view-distance` | `8` | How many chunks the server sends to each player. Behind them, the [far view](#distant-horizons) takes over. |
| `simulation-distance` | `5` | How many chunks around a player are active, with monsters, plants and machines |
| `motd` | `IRPG&MC Server` | The text in the server list |

Everything else is the default of Minecraft: up to 20 players, PvP is on, and only operators can build within 16 blocks of the world spawn. Change the file only while the server is off.

You do not have to choose a world type. The pack sets its own one for the Overworld, the Nether and the End.

### Skill trees in an older world

New worlds load the skill trees in the right order on their own. If the classes of More RPG Classes are missing in the skill tree of an older world, their data pack loads too early. Type these two commands into the console once, the second one after the first is done:

```
/datapack disable "mod/mrpgc_skill_tree:resourcepacks/mrpgc_skill_tree_changes"
/datapack enable "mod/mrpgc_skill_tree:resourcepacks/mrpgc_skill_tree_changes" last
```

Each of them reloads all data packs, and the server stands still for about a minute. The order stays saved with the world.

## Memory and Java

Memory and Java arguments are in `user_jvm_args.txt`. The scripts read it on every start.

| Line | What it does |
|---|---|
| `-Xms8G` | Memory at the start |
| `-Xmx8G` | The most memory the server can use |
| `-Dfile.encoding=UTF-8` and `-Dterminal.ansi=true` | Correct letters and colors in the console |
| `-XX:+UseZGC` and `-XX:+ZGenerational` | The garbage collector I recommend, for an even speed |
| `-XX:+UnlockExperimentalVMOptions` | Allows experimental Java options |
| `-XX:+AlwaysPreTouch` | Reserves the memory right at the start |
| `-XX:SoftMaxHeapSize=6500M` | Java starts to clean up earlier. This helps Distant Horizons while you generate a large area. |

Give the server more than 8 GB if many players are online, or if you generate a large area. Change `-Xms` and `-Xmx` to the same value, and keep `-XX:SoftMaxHeapSize` about 1.5 GB below it. For 12 GB, that would be:

```
-Xms12G
-Xmx12G
-XX:SoftMaxHeapSize=10500M
```

!!! warning "Do not add `-XX:+DisableExplicitGC`"
    You find this argument in many lists on the internet. Distant Horizons warns against it together with this garbage collector.

## Distant Horizons

The server sends your players the [far view](../interface/graphics-and-performance.md#the-far-view). Like in singleplayer, the details, such as trees and villages, only come from land that **already exists**, and the server never generates new land for them. The more your world is explored, the more everyone can see.

You can change how fast the server sends it. Open `config/DistantHorizons.toml` and look for the section `[server]`:

| Setting | Value | What it means |
|---|---:|---|
| `playerBandwidthLimit` | `2500` | At most 2,500 KB per second for each player |
| `globalBandwidthLimit` | `5000` | At most 5,000 KB per second for all players together |

I chose these values so that a connection at home survives when several players join at once. 5,000 KB per second are about 40 Mbit/s of upload. If your connection is slower, lower both values. If your server has a fast one, raise them, and new players see the far view sooner.

!!! info "Is your server older than v0.11.0?"
    The server files of v0.9.0 and v0.10.0 had other values here by mistake, and the server generated the far view on its own. Replace `config/DistantHorizons.toml` with the file from the new server files.

### Generate the world in advance

If you want to see far from the first day, let **Chunky** generate an area before your players join. Chunky is included. It also makes exploring smoother, because the server does not have to create new land while people play.

Type the commands into the console of the server:

=== "Overworld"

    ```
    /chunky world minecraft:overworld
    /chunky center 0 0
    /chunky radius 5000
    /chunky shape square
    /chunky start
    ```

=== "Nether"

    ```
    /chunky world minecraft:the_nether
    /chunky center 0 0
    /chunky radius 625
    /chunky shape square
    /chunky start
    ```

- The radius is in **blocks**, counted from the center in every direction.
- One block in the Nether is eight blocks in the Overworld. So an eighth of the radius is enough: 625 instead of 5,000.
- Start the Nether when the Overworld is done.

| Command | What it does |
|---|---|
| `/chunky progress` | Shows how far it is and how long it will take |
| `/chunky pause` | Stops it and remembers the place |
| `/chunky continue` | Goes on, also after a restart |

**How long does it take?** A radius of 5,000 blocks is about 390,000 chunks. On my PC, that took just under two hours.

!!! warning "Restart the server in between"
    On a long run, Distant Horizons can run out of memory. Take a break every 40,000 to 50,000 chunks: type `/chunky pause` and then `stop`, let the server start again and type `/chunky continue`.

    Do it earlier if the console shows one of these:

    - `Distant Horizons: Insufficient memory detected`
    - more and more lines with `Can't keep up!`

When it is done, you can keep everyone inside the area. This border is 10,000 blocks wide, so 5,000 in every direction:

```
/worldborder set 10000
```

## Update the server

1. **Read the [changelog](../help/changelogs/index.md)** of the new version, above all the section **Existing worlds**. The section **Config Changes** lists every changed setting.
2. **Stop the server** with `stop`, and end the script during the 10 seconds.
3. **Back up** the whole folder, or at least `world`.
4. **Write down your own changes** in `config`. They are gone after the next step.
5. **Delete** the folders `mods`, `config` and `kubejs`, and copy the ones from the new server files into their place. Old mods have to go, so do not just copy the new files over them.
6. **Replace** the two start scripts and the NeoForge installer too. If you did not change `user_jvm_args.txt`, replace it as well.
7. **Enter your own changes** again and start the server.

These files stay where they are:

| Keep | What it is |
|---|---|
| `world` | Your world with all players |
| `server.properties` and `eula.txt` | Your settings. New default values from the pack do not change them. |
| `ops.json`, `whitelist.json`, `banned-players.json`, `banned-ips.json` | Who may do what |

Server and players always need the **same version**. Tell your players when you update, so they update the pack in the CurseForge app too.

??? note "Settings that survive an update"
    Some settings can live together with the world. Copy the file from `config` to `world/serverconfig/` and change it there. That copy wins, and an update does not touch it.

    This works for files that end with `-server.toml`, for example `renegades-server.toml` and `runelessrpg-server.toml`, and for `ftbchunks-world.snbt` and `ftbteams-server.snbt`.

    The other side of it: if the pack changes such a file later, you do not get the new values. So compare the two files after an update.

### Which changes matter for a server?

The changelogs mark changes to mods:

- **[Client Only]** only matters for your players.
- **[Server&Client]** has to be updated on both sides.

In the [Mod List](../help/mod-list.md), all mods a server does not need are marked with **client only**. Do not put them into the `mods` folder of the server, some of them keep it from starting.

## Settings for your community

The pack works for a group of friends without any changes. If you run a larger server, take a look at these.

### Parties

Players open the party menu with <kbd>Y</kbd>. The leader of a party decides what is turned on, and you set the limits in `config/better_party-common.toml`:

| Setting | Value | What it means |
|---|---|---|
| `maximumPartySize` | `10` | Players in one party, 10 is also the most the mod allows |
| `maxRadiusChunks` | `2` | Members share XP when they are within 2 chunks, that is 32 blocks |
| `allowed` in `friendlyFireProtection` | `true` | Leaders can turn off damage between members |
| `allowed` in `memberLocator` | `true` | Leaders can turn on the display that shows where everyone is |
| `persistentParties` | `true` | Parties stay after a restart |

**Parties and FTB Teams belong together.** When players form a party, they automatically become a team in FTB Teams, with the same members and the same leader. So they share their quests and their claimed chunks. Players leave the team by leaving the party.

I could only test parties alone so far. If something does not work, please tell me, see [Known Issues](../help/known-issues.md#parties-are-hardly-tested).

### Claimed chunks

With **FTB Chunks**, players protect their land. They open the map with <kbd>M</kbd> and click the chunks they want. The settings are in `config/ftbchunks-world.snbt`:

| Setting | Value | What it means |
|---|---|---|
| `max_claimed_chunks` | `500` | Chunks a player can claim |
| `max_force_loaded_chunks` | `25` | Chunks that stay active without a player nearby |
| `party_limit_mode` | `largest` | A team has the limit of its member with the highest one. More members do not mean more chunks. |
| `force_load_mode` | `default` | Force-loaded chunks turn off when nobody of the team is online |
| `max_idle_days_before_unclaim` | `0` | Claims never expire |
| `pvp_mode` | `always` | PvP works in claimed chunks too |

In claimed chunks, only the team and its allies can build, open chests and use things. Explosions and monsters do not damage them. Every team can change this for itself in its settings.

### Waystones

Traveling with Waystones costs XP levels. This is set in `config/waystones-common.toml`, in the line `warpRequirements`:

| Trip | Cost |
|---|---|
| Within a dimension | 1 level for every 100 blocks, at most 27 |
| To another dimension | 27 levels |
| With a Warp Scroll or Return Scroll, over a Warp Plate or to a global Waystone | Free |

If you want to make all trips free, set `enableCosts = false`. Parties can also travel together: every member is asked first, and the one who starts the trip pays, or everyone pays a share.

### World Tier

Every player has their own [World Tier](../progression/world-tier-and-power-level.md#world-tier) and raises it with quests. The reward of the quest does that on its own, so your players do not need to be operators.

### PvP, Renegades and mana

You find the answers to these questions in the FAQ, under [For server owners](../help/faq.md#for-server-owners): how spells hit other players, how to turn off Renegades and how to change the mana costs.

## If something does not work

| Problem | What to do |
|---|---|
| **"Minecraft 1.21 requires Java 21"** | The script found an older Java or none. Install Java 21, or set `IRPG_MC_JAVA` to its path. |
| **The server does not go on after `EULA:`** | It waits for your answer, see [First start](#first-start). Or write `eula=true` into `eula.txt`. |
| **Players cannot join because of mods** | Server and player have different versions of the pack |
| **Players outside of your home cannot connect** | Open the port 25565 in your router, or use the port you set in `server.properties` |
| **The skill trees look wrong** | [Fix the order](#skill-trees-in-an-older-world) of the data packs |
| **The server does not react after `Done`** | Give it a minute, it is still calculating the loot lists. This happens after every start. |
| **The far view is empty or has no trees and buildings** | Give it a few minutes. The details only come from land that exists. [Generate an area](#generate-the-world-in-advance) or explore. |

Still stuck? Open a post in the bug reports forum on [Discord](https://discord.gg/Gv7RK8czWy). Attach `latest.log` from the `logs` folder of the server. If it crashed, also attach the newest file from `crash-reports`.
