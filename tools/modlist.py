"""Builds docs/help/mod-list.md from the mod list of the pack.

Usage: python tools/modlist.py <path to Modliste.txt>

Parts A (server and client), B (client only) and C (resource packs and shaders) go into the page, everything else is
left out. Lines the script does not know are printed, so a new heading can be added to TITLES or GROUPS.
"""
import pathlib
import re
import sys

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "help" / "mod-list.md"

TITLES = {
    "A1": "Libraries", "A2": "Performance", "A3": "Gameplay", "A4": "Apotheosis & Equipment", "A5": "RPG Series",
    "A6": "Interface & Quests", "A7": "Create", "A8": "Bosses & Mobs", "A9": "World Generation", "A10": "Structures",
    "A11": "Loot Integration", "A12": "MineColonies", "B1": "Rendering & Performance", "B2": "Animations & Models",
    "B3": "EMF Compatibility", "B4": "Sound & Atmosphere", "B5": "HUD, Tooltips & Interface", "B6": "JEI Add-ons",
}
GROUPS = {
    "Kampf": "Combat", "Schwierigkeit": "Difficulty", "Erkundung & Fortbewegung": "Exploration & Travel",
    "Praktische Ausrüstung": "Practical Gear", "Lagerung": "Storage", "Essen & Farmen": "Food & Farming",
    "Angeln": "Fishing", "Sonstiges": "Other", "Realm RPG": "Realm RPG", "Partys & Teams": "Parties & Teams",
    "Grundlage": "Base", "RPG Series": "RPG Series", "RPG Series Plus / More RPG": "RPG Series Plus / More RPG",
    "Loot & Equipment (LNE)": "Loot & Explore (LNE)", "Shader": "Shaders", "Fresh Animations": "Fresh Animations",
    "Texturen": "Textures", "Interface & Icons": "Interface & Icons", "Titel": "Titles",
}
MINE = "★"
CHILD = "└─"
ENTRY = re.compile(r"^(?P<name>.+?)\s*(?:\.{2,}\s*|\s{2,}|\s(?=v?\d+\.\d\S*$))(?P<ver>\S.*)$")


def parse(text):
    """Returns (pack info, [(part, title, [(group, [(level, name, mine, version)])])])."""
    info = dict(re.findall(r"^\s+(Minecraft|Modloader|Stand) \.+ (.+)$", text, re.M))
    sections, unknown, part, skip_indent, gap = [], [], None, None, False
    for raw in text.splitlines():
        if m := re.match(r"\s*TEIL ([A-Z]) - ", raw):
            part = m[1]
            if part == "C":
                sections.append((part, "Resource Packs & Shaders", [[None, []]]))
            continue
        if part not in ("A", "B", "C"):
            continue
        if m := re.match(r"┌─ ([AB]\d+)\s", raw):
            if m[1] not in TITLES:
                unknown.append(raw)
            sections.append((part, TITLES.get(m[1], m[1]), [[None, []]]))
            continue
        line = raw.lstrip("│").rstrip()
        body = line.strip()
        if not body or re.match(r"[└┌]─{3}|═", body) or not sections:
            skip_indent = None
            gap = not body
            continue
        indent = len(line) - len(line.lstrip())
        if skip_indent is not None and indent > skip_indent:
            continue  # second line of a note
        skip_indent = None
        if body.startswith("⚠"):
            skip_indent = indent
            continue
        groups = sections[-1][2]
        if body in GROUPS and (part != "C" or indent == 2) and not (groups[-1][0] == GROUPS[body]):
            groups.append([GROUPS[body], []])
            gap = False
            continue
        child = body.startswith(CHILD)
        name = body.removeprefix(CHILD).strip()
        name, note = re.sub(r"\s+\((?:für|braucht|Iris-|Stimmen|Abhängigkeit|Jade-|ohne)[^)]*\)\s*$", "", name), name
        name = re.sub(r"\s*\.{2,}$", "", name)
        name = re.sub(r"^(\w+)\s+- ", r"\1 - ", name)  # "MNS  - Moog's ..." is one name
        m = ENTRY.match(name)
        if m:
            name, version = m["name"], m["ver"]
        elif part == "C" or name != note or child:
            version = "–"
        else:
            unknown.append(raw)
            continue
        if gap and groups[-1][0] and groups[-1][1] and not child:
            groups.append(["More", []])  # an empty line ends a group
        gap = False
        mine = MINE in name
        name = name.replace(MINE, "").strip()
        base = 2 if groups[-1][0] is None else 4
        level = (indent - base) // 4 + 1 if child else 0
        groups[-1][1].append((max(level, 1) if child else 0, name, mine, version.strip()))
    return info, sections, unknown


def page(info, sections):
    count = {p: sum(len(g[1]) for s in sections if s[0] == p for g in s[2]) for p in "ABC"}
    version = re.search(r"\((v[^)]+)\)", info["Stand"])[1]
    out = [
        "---", 'description: "All mods, resource packs and shaders of the pack with their versions, sorted by topic, with client-only mods and my own mods marked."', "---", "",
        "# Mod List", "",
        f"All mods of the pack in version **{version}**, sorted by topic. These are {count['A']} mods for client and server, "
        f"{count['B']} mods that only the client needs, and {count['C']} resource packs and shaders.", "",
        f"The pack runs on Minecraft {info['Minecraft']} with {info['Modloader']}.", "",
        "- **my mod** marks the mods and resource packs I made myself. You find them with links on the page [About & Credits](about.md#my-mods-in-the-pack).",
        "- **client only** marks mods a server does not need.",
        "- **↳** marks an add-on or a library of the mod above it.", "",
    ]
    heads = {"A": "Client and server", "B": "Client only", "C": "Resource packs and shaders"}
    last = None
    for part, title, groups in sections:
        if part != last:
            out += [f"## {heads[part]}", ""]
            last = part
        total = sum(len(g[1]) for g in groups)
        if part != "C":
            out += [f"### {title}", ""]
        out += [f'??? note "{title} ({total})"', ""]
        for group, rows in groups:
            if not rows:
                continue
            if group:
                out += [f"    **{group}**", ""]
            out += ["    | Name | Version | |", "    |---|---|---|"]
            for level, name, mine, ver in rows:
                tags = ", ".join(t for t, on in (("**my mod**" if part != "C" else "**my pack**", mine), ("client only", part == "B")) if on)
                safe = re.sub(r"([*_|\[\]<])", r"\\\1", name)
                out.append(f"    | {'&nbsp;&nbsp;&nbsp;' * max(level - 1, 0)}{'↳ ' if level else ''}{safe} | {ver.replace('_', chr(92) + '_')} | {tags} |")
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    info, sections, unknown = parse(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    OUT.write_text(page(info, sections), encoding="utf-8", newline="\n")
    for part, title, groups in sections:
        print(f"{part} {title}: {sum(len(g[1]) for g in groups)}")
    for line in unknown:
        print("left out:", line.strip())


if __name__ == "__main__":
    main()
