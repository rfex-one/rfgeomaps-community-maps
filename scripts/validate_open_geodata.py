#!/usr/bin/env python3
"""Deterministic open-data provenance & schema validator for rfgeomaps-community-maps."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN_PATTERNS = [
    re.compile(r"\bB_LOCAL_ONLY\b", re.IGNORECASE),
    re.compile(r"_RFEX_QUARANTINE|QUARANTINE_DO_NOT_SHIP", re.IGNORECASE),
    re.compile(r"\bEOxCloudless\b", re.IGNORECASE),
    re.compile(r"\bFABDEM\b", re.IGNORECASE),
    re.compile(r"[A-Za-z]:\\"),
]


def main() -> int:
    errors: list[str] = []

    csv_path = ROOT / "community_clutter_20m" / "CLASS_DEFINITIONS.csv"
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != 14:
        errors.append(f"Expected 14 community clutter classes, found {len(rows)}")
    else:
        ids = [int(r["id"]) for r in rows]
        if ids != list(range(1, 15)):
            errors.append(f"Expected class IDs 1..14, got {ids}")

    manifest_path = ROOT / "LINEAGE_AND_LICENSE_MANIFEST.json"
    if not manifest_path.exists():
        errors.append("Missing LINEAGE_AND_LICENSE_MANIFEST.json")
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("release_track") != "A_PUBLIC":
            errors.append(f"Manifest release_track must be A_PUBLIC, got {manifest.get('release_track')}")
        eq = manifest.get("eq2025_sagaing_fault_quarantine", {})
        if eq.get("status") != "ACTIVE":
            errors.append("Manifest missing ACTIVE eq2025_sagaing_fault_quarantine policy")

    catalog_path = ROOT / "open_5city_showcase" / "catalog.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    if catalog.get("track") != "A_PUBLIC":
        errors.append(f"catalog.json track must be A_PUBLIC, got {catalog.get('track')}")
    if len(catalog.get("scenes", [])) != 5:
        errors.append(f"Expected 5 open showcase scenes, found {len(catalog.get('scenes', []))}")
    for scene in catalog.get("scenes", []):
        if not scene.get("attribution") or not scene.get("license"):
            errors.append(f"Scene {scene.get('scene_id')} missing license or attribution")

    attr_path = ROOT / "open_5city_showcase" / "attribution.json"
    attr = json.loads(attr_path.read_text(encoding="utf-8"))
    if len(attr.get("attributions", [])) != 5:
        errors.append("attribution.json must contain 5 scene entries")

    for path in ROOT.rglob("*"):
        if not path.is_file() or path.name == "validate_open_geodata.py" or ".git" in path.parts:
            continue
        if path.suffix.lower() in {".md", ".json", ".csv", ".qml", ".yml", ".yaml", ".txt"}:
            text = path.read_text(encoding="utf-8", errors="replace")
            for pat in FORBIDDEN_PATTERNS:
                if pat.search(text):
                    errors.append(f"Forbidden pattern {pat.pattern} found in {path.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print("[PASS] rfgeomaps-community-maps: 14 community classes, manifest + EQ2025 notice, 5 A_PUBLIC scenes, zero forbidden patterns.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
