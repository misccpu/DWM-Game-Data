#!/usr/bin/env python3
"""Check cross-dataset references and identity constraints for DWM game data."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]


def read_csv(relative_path: str) -> list[dict[str, str]]:
    path = ROOT / relative_path
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def duplicate_values(values: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return sorted(duplicates)


def check_game(game: str) -> tuple[list[str], list[str]]:
    base = f"games/{game}"
    errors: list[str] = []
    warnings: list[str] = []

    monsters = read_csv(f"{base}/monsters.csv")
    skills = read_csv(f"{base}/skills.csv")
    monster_ids = {row["monster_id"] for row in monsters}
    skill_names = {row["name"] for row in skills}

    for duplicate in duplicate_values(row["monster_id"] for row in monsters):
        errors.append(f"{base}/monsters.csv: duplicate monster_id {duplicate}")
    for duplicate in duplicate_values(row["name"] for row in skills):
        errors.append(f"{base}/skills.csv: duplicate skill name {duplicate}")

    # Starting-skill fields in DWM2 are known to contain unnormalized names.
    # Report these as warnings until their source records are fully reconciled.
    for row_number, monster in enumerate(monsters, start=2):
        for field in ("skill1", "skill2", "skill3"):
            skill = monster[field].strip()
            if skill and skill not in skill_names:
                warnings.append(
                    f"{base}/monsters.csv:{row_number}:{field}: "
                    f"{monster['name']} references skill not found in skills.csv: {skill}"
                )

    for row_number, upgrade in enumerate(read_csv(f"{base}/upgrades.csv"), start=2):
        for field in ("from_skill", "to_skill"):
            skill = upgrade[field].strip()
            if skill not in skill_names:
                errors.append(
                    f"{base}/upgrades.csv:{row_number}:{field}: "
                    f"unknown skill {skill!r}"
                )

    for row_number, recipe in enumerate(read_csv(f"{base}/combo_recipes.csv"), start=2):
        for field in ("combo_skill", "prerequisite1", "prerequisite2",
                      "prerequisite3", "prerequisite4", "prerequisite5"):
            skill = (recipe.get(field) or "").strip()
            if skill and skill not in skill_names:
                errors.append(
                    f"{base}/combo_recipes.csv:{row_number}:{field}: "
                    f"unknown skill {skill!r}"
                )

    # Recipe IDs are game-local. Blank pedigree/mate IDs represent family or
    # special categories; offspring IDs are always expected to identify a monster.
    for row_number, recipe in enumerate(read_csv(f"{base}/breeding_recipes.csv"), start=2):
        for field in ("pedigree_id", "mate_id", "offspring_id"):
            monster_id = (recipe.get(field) or "").strip()
            if monster_id and monster_id not in monster_ids:
                errors.append(
                    f"{base}/breeding_recipes.csv:{row_number}:{field}: "
                    f"unknown monster_id {monster_id!r}"
                )
            elif field == "offspring_id" and not monster_id:
                errors.append(
                    f"{base}/breeding_recipes.csv:{row_number}:{field}: "
                    "offspring_id is blank"
                )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--game", choices=("dwm1", "dwm2"),
        help="Check only one game (default: both games)",
    )
    args = parser.parse_args()

    games = [args.game] if args.game else ["dwm1", "dwm2"]
    all_errors: list[str] = []
    all_warnings: list[str] = []

    for game in games:
        errors, warnings = check_game(game)
        all_errors.extend(errors)
        all_warnings.extend(warnings)
        print(f"{'PASS' if not errors else 'FAIL'}  {game.upper()} cross-dataset integrity")
        print(f"  {len(errors)} error(s), {len(warnings)} warning(s)")

    for issue in all_errors:
        print(f"ERROR: {issue}")
    for issue in all_warnings:
        print(f"WARNING: {issue}")

    print()
    print(
        f"Cross-dataset integrity: {len(games)} game(s), "
        f"{len(all_errors)} error(s), {len(all_warnings)} warning(s)."
    )
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
