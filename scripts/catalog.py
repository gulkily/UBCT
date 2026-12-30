"""Run with Python 3. Use --check to verify the committed catalog."""
import csv
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def read(path, header):
    with (root / path).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == header.split(), path
        rows = list(reader)
    assert rows
    for row in rows:
        assert None not in row and None not in row.values()
        assert row["source"] == "UBCT" or re.fullmatch(
            r"https://github.com/gulkily/pollyanna/blob/[a-f0-9]{40}/[\w./-]+#L[1-9]\d*", row["source"])
    return rows


targets = read("browsers/registry.csv", "id family_id browser version context reason source")
notes = read("observations/pollyanna.csv", "target scope mark observation source")
related = read("browsers/related.csv", "client scope source")
ids = set()
families = {}
profiles = set()
for row in targets:
    key = row["id"]
    family = row["family_id"]
    assert re.fullmatch("t[0-9]{3,}", key) and key not in ids
    assert re.fullmatch("f[0-9]{3,}", family)
    assert row["browser"] and row["reason"]
    assert families.setdefault(family, row["browser"]) == row["browser"]
    profile = family, row["version"], row["context"]
    assert profile not in profiles
    profiles.add(profile)
    ids.add(key)
assert len(set(families.values())) == len(families)
for note in notes:
    assert note["target"] in ids and note["observation"] and note["scope"]
    assert note["mark"] in ("", "[ ]", "[1]", "[0]", "[x]", "[o]", "[-]", "[?]", "[~]")
    assert note["source"] != "UBCT"

lines = [
    "# Reference browsers", "",
    f"{len(families)} families · {len(ids)} targets · {len(notes)} historical entries",
    "", "Browse the [searchable registry](registry.csv), [historical notes](../observations/pollyanna.csv) or [related clients](related.csv). See the [reading guide](../docs/registry.md) for scope and test marks.",
    "", "Each heading groups candidate targets. A blank version leaves the release open. Source links identify nominations. Historical notes may cover a broader version range than the target.", ""
]
for family, name in sorted(families.items(), key=lambda pair: pair[1].lower()):
    lines.extend(["## " + name, ""])
    for row in targets:
        if row["family_id"] != family:
            continue
        key = row["id"]
        label = " · ".join(filter(None, [key, row["version"], row["context"]]))
        if row["source"] != "UBCT":
            label = f'[{label}]({row["source"]})'
        lines.extend([f'**{label}** — {row["reason"]}', ""])
        entries = [n for n in notes if n["target"] == key]
        if entries:
            lines.extend(["Reported scope | Mark | Pollyanna record", "---|---|---"])
            for n in entries:
                mark = "`" + n["mark"] + "`" if n["mark"] else "Note"
                lines.append(f'{n["scope"]} | {mark} | [{n["observation"]}]({n["source"]})')
            lines.append("")
output = root / "browsers/README.md"
content = "\n".join(lines)
if "--check" in sys.argv:
    if output.read_text(encoding="utf-8") != content:
        sys.exit("Regenerate with python3 scripts/catalog.py")
else:
    output.write_text(content, encoding="utf-8")
print(lines[2])
