# ImmersiveRPG & MineColonies Wiki

This is the source of the wiki for my modpack [ImmersiveRPG & MineColonies](https://www.curseforge.com/minecraft/modpacks/immersiverpg-minecolonies) (NeoForge 1.21.1).

**Read the wiki here: https://drehverschluss.github.io/immersiverpg-wiki/**

The site is built with [Zensical](https://zensical.org/). Every push to `main` builds and publishes it with GitHub Actions.

The changelogs of the pack are in the folder `changelogs/`. The script `tools/changelog_pages.py` builds their pages in the wiki from them, so these pages are not in the repository. `changelogs/next.md` is the coming version. It only shows up in the local preview.

## Build it locally

You need Python 3.11 or newer.

```
pip install -r requirements.txt
python tools/changelog_pages.py
zensical serve
```

The preview then runs at http://localhost:8000/immersiverpg-wiki/.

## License

All rights reserved. Images from other mods are used with permission.

The fonts Cinzel and Inter are licensed under the SIL Open Font License, the license texts are in `docs/assets/fonts/`.
