#!/usr/bin/env python3
"""Generate RetailForever/Route.lua from the hand-edited route source.

    route/alliance.toml  (hand-edited: prose, order, which quest line and achievement)
        + raw/wago/{QuestLine,QuestLineXQuest,Achievement,CriteriaTree,Criteria}.csv
        └─ gen_route.py → RetailForever/Route.lua  (generated; never hand-edit)

The game data supplies each chapter's quests, in Blizzard's quest-line order, and the
storyline achievement's chapter names. The prose is checked against the writing rules in
README § The narrator; the generator refuses a route that breaks them.

Usage (from projects/retail-forever):
    python3 tool/gen_route.py            # write Route.lua
    python3 tool/gen_route.py --check    # exit 1 if Route.lua is out of date or a rule fails
"""
import csv
import re
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
REPO = PROJECT.parent.parent
SOURCE = PROJECT / "route" / "alliance.toml"
OUT = PROJECT / "RetailForever" / "Route.lua"
WAGO = REPO / "raw" / "wago"
TABLES = ("QuestLine", "QuestLineXQuest", "Achievement", "CriteriaTree", "Criteria")

# Achievement.Faction: -1 either faction, 0 Horde, 1 Alliance.
FACTION_CODE = {"Horde": "0", "Alliance": "1"}
CRITERIA_QUEST = "27"

INTRO = {"sentences": 3, "chars": 320}
GREETING = {"sentences": 4, "chars": 420}
HISTORY = {"lines": 3, "chars": 140}


class RouteError(Exception):
    pass


def sentences(text):
    return len([s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s])


def check_prose(where, text, limit):
    if "|" in text:
        raise RouteError(f"{where}: '|' is an escape character in game text; remove it")
    if len(text) > limit["chars"]:
        raise RouteError(f"{where}: {len(text)} characters, limit {limit['chars']}")
    n = sentences(text)
    if n > limit["sentences"]:
        raise RouteError(f"{where}: {n} sentences, limit {limit['sentences']}")


def check_history(where, lines):
    if len(lines) > HISTORY["lines"]:
        raise RouteError(f"{where}: {len(lines)} history lines, limit {HISTORY['lines']}")
    for i, line in enumerate(lines, 1):
        text, source = line.get("text", ""), line.get("source", "")
        if not text:
            raise RouteError(f"{where} history {i}: no text")
        if "|" in text:
            raise RouteError(f"{where} history {i}: '|' is an escape character; remove it")
        if len(text) > HISTORY["chars"]:
            raise RouteError(f"{where} history {i}: {len(text)} characters, limit {HISTORY['chars']}")
        if not source.startswith("https://"):
            raise RouteError(f"{where} history {i}: every History line needs a source URL")


class GameData:
    def __init__(self, folder):
        missing = [t for t in TABLES if not (folder / f"{t}.csv").exists()]
        if missing:
            fetch = "; ".join(f"uv run python -m wowkb.wago {t}" for t in missing)
            raise RouteError(f"missing game data in {folder}. From tools/: {fetch}")
        read = lambda t: list(csv.DictReader(open(folder / f"{t}.csv", encoding="utf-8")))
        self.questlines = {r["ID"]: r for r in read("QuestLine")}
        self.lines = defaultdict(list)
        for r in read("QuestLineXQuest"):
            self.lines[r["QuestLineID"]].append(r)
        self.achievements = {r["ID"]: r for r in read("Achievement")}
        self.tree = {}
        self.children = defaultdict(list)
        for r in read("CriteriaTree"):
            self.tree[r["ID"]] = r
            self.children[r["Parent"]].append(r)
        self.criteria = {r["ID"]: r for r in read("Criteria")}

    def questline(self, line_id):
        key = str(line_id)
        if key not in self.questlines:
            raise RouteError(f"quest line {line_id} is not in the game data")
        rows = sorted(self.lines[key], key=lambda r: int(r["OrderIndex"]))
        return self.questlines[key]["Name_lang"], [int(r["QuestID"]) for r in rows]

    def chapters(self, ach_id, faction):
        """The storyline achievement's chapters as (name, final quest ID)."""
        ach = self.achievements.get(str(ach_id))
        if ach is None:
            raise RouteError(f"achievement {ach_id} is not in the game data")
        if ach["Faction"] not in ("-1", FACTION_CODE[faction]):
            raise RouteError(f"achievement {ach_id} ({ach['Title_lang']}) is the other faction's")
        nodes = sorted(self.children[ach["Criteria_tree"]], key=lambda r: int(r["OrderIndex"]))
        out = []
        for node in nodes:
            crit = self.criteria.get(node["CriteriaID"])
            if crit is None or crit["Type"] != CRITERIA_QUEST:
                raise RouteError(
                    f"achievement {ach_id} chapter '{node['Description_lang']}' is a group of "
                    "quests; chapters made of several quests aren't supported yet")
            out.append((node["Description_lang"], int(crit["Asset"])))
        return out


def build(route, data):
    faction = route.get("faction")
    if faction not in FACTION_CODE:
        raise RouteError(f"faction must be one of {sorted(FACTION_CODE)}")
    greeting = route.get("guide", {}).get("greeting", "")
    check_prose("guide greeting", greeting, GREETING)

    expansions = {}
    for e in route.get("expansion", []):
        if e.get("warmth") not in (1, 2, 3, 4):
            raise RouteError(f"expansion {e.get('id')}: warmth must be 1-4")
        if not isinstance(e.get("stop"), int):
            raise RouteError(f"expansion {e.get('id')}: stop must be a level")
        expansions[e["id"]] = {"name": e["name"], "warmth": e["warmth"], "stop": e["stop"]}

    chapters, order = {}, []
    ids = {c["id"] for c in route.get("chapter", [])}
    for c in route.get("chapter", []):
        cid = c["id"]
        if c.get("expansion") not in expansions:
            raise RouteError(f"chapter {cid}: unknown expansion {c.get('expansion')}")
        if c.get("next") is not None and c["next"] not in ids:
            raise RouteError(f"chapter {cid}: next '{c['next']}' is not a chapter")
        check_prose(f"chapter {cid} intro", c.get("intro", ""), INTRO)
        check_history(f"chapter {cid}", c.get("history", []))
        line_name, quests = data.questline(c["questline"])
        if "achievement" in c:
            parts = []
            for name, quest in data.chapters(c["achievement"], faction):
                if quest not in quests:
                    raise RouteError(f"chapter {cid}: '{name}' ends on quest {quest}, "
                                     f"which is not in quest line {c['questline']}")
                parts.append({"name": name, "last": quests.index(quest) + 1})
            if [p["last"] for p in parts] != sorted(p["last"] for p in parts):
                raise RouteError(f"chapter {cid}: the achievement's chapters are out of quest-line order")
        else:
            parts = [{"name": line_name, "last": len(quests)}]
        chapters[cid] = {
            "id": cid, "expansion": c["expansion"], "map": c["map"],
            "name": c.get("name", line_name), "intro": c["intro"],
            "history": [{"text": h["text"], "source": h["source"]} for h in c.get("history", [])],
            "quests": quests, "parts": parts, "next": c.get("next"),
        }
        order.append(cid)
    return {"faction": faction, "guide": {"greeting": greeting},
            "expansions": expansions, "order": order, "chapters": chapters}


def lua(value, indent=""):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'
    inner = indent + "  "
    if isinstance(value, list):
        if all(isinstance(v, int) for v in value):
            return "{ " + ", ".join(str(v) for v in value) + " }"
        return "{\n" + "".join(f"{inner}{lua(v, inner)},\n" for v in value) + indent + "}"
    items = [(k, v) for k, v in value.items() if v is not None]
    key = lambda k: k if re.fullmatch(r"[A-Za-z_]\w*", k) else f"[{lua(k)}]"
    return "{\n" + "".join(f"{inner}{key(k)} = {lua(v, inner)},\n" for k, v in items) + indent + "}"


def render(route):
    head = (f"-- Generated by tool/gen_route.py from route/{SOURCE.name}. Do not edit;\n"
            "-- edit the route source and run the generator.\n"
            "local _, ns = ...\n\n")
    return head + "ns.Route = " + lua(route) + "\n"


def main():
    check = "--check" in sys.argv[1:]
    try:
        text = render(build(tomllib.loads(SOURCE.read_text(encoding="utf-8")), GameData(WAGO)))
    except RouteError as e:
        print(f"gen_route: {e}", file=sys.stderr)
        return 1
    if check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print(f"gen_route: {OUT.name} is out of date; run python3 tool/gen_route.py", file=sys.stderr)
            return 1
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
