---
description: "Problems I already know about in the current version of the pack, and what you can do until they are fixed."
---

# Known Issues

These are the problems I know about in **v0.10.0-Beta**, and what you can do until they are fixed. Yours is not here? Please tell me in the bug reports forum on [Discord](https://discord.gg/Gv7RK8czWy).

## Raids are harder than planned

**What happens:** MineColonies raids run with the raid difficulty 5, and raiders dig through blocks to get into your colony. Both are the defaults of MineColonies. I had planned a difficulty of 3 and raiders that only break doors, but an update of MineColonies renamed the settings.

**What you can do:** set these two values in `config/minecolonies-server.toml` and restart the game or the server. The next version of the pack has them again.

```
raidDifficulty = 3
raidersbreakblocks = false
```

## Health bar of the creature you look at

**What happens:** the option **Picked Entity** of the Health Bars mod should only show the health bar of the creature you look at. With the shoulder camera, it does not find the right one.

**What you can do:** leave the option off, or switch to first person with <kbd>F5</kbd>.

## Parties are hardly tested

**What happens:** nothing that I know of. But I work alone, so I could only test Better Party solo. That includes the party chat, shared XP and the protection against friendly fire.

**What you can do:** if something in a party does not work, please report it. That helps me a lot.

## Requests between several warehouses

**What happens:** if your colony has more than one warehouse, they do not request items from each other. The Pathfinding Edition turned that off for now, because MineColonies itself can get stuck in an endless loop of requests there.

**What you can do:** stay with one warehouse for now, or carry the items over yourself.

## Text runs over the flask slots

**What happens:** the two flask slots sit above the left part of the HUD. Long item names, often from Apotheosis, briefly run over the second slot when you switch items. Cooldowns of Artifacts show on top of it while they run.

**What you can do:** move the flask slots. Open **Mods → Flaskborne → Config → Edit layout** and drag them where you like. An update of my mod Hudscope will fix this for good.
