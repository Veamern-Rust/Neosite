#!/usr/bin/env python3
"""Scan Kollekta/Notes/ and write Kollekta/notes.json.
 
Run from the repo root:  python3 Kollekta/build_notes_index.py
"""
import json
import re
from pathlib import Path
 
BASE = Path(__file__).resolve().parent          # .../Kollekta
NOTES = BASE / "Notes"
OUT = BASE / "notes.json"
ALLOWED = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg",
           ".pdf", ".musicxml", ".mxl", ".xml"}
 
 
def natural_key(s):
    # "sax 2" sorts before "sax 10"
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]
 
 
def scan(folder: Path):
    node = {"name": folder.name, "folders": [], "files": []}
    for item in sorted(folder.iterdir(), key=lambda p: natural_key(p.name)):
        if item.name.startswith("."):
            continue
        if item.is_dir():
            node["folders"].append(scan(item))
        elif item.suffix.lower() in ALLOWED:
            node["files"].append({
                "name": item.name,
                # path relative to notes.html
                "path": item.relative_to(BASE).as_posix(),
            })
    return node
 
 
if __name__ == "__main__":
    tree = scan(NOTES)
    OUT.write_text(json.dumps(tree, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {OUT}")
