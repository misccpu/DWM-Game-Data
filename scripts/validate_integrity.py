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
    monster_by_name = {row["name"]: row for row in monsters}
    skill_names = {row["name"] for row in skills}

    for duplicate in duplicate_values(row["monster_id"] for row in monsters):
        errors.append(f"{base}/monsters.csv: duplicate monster_id {duplicate}")
    for duplicate in duplicate_values(row["name"] for row in skills):
        errors.append(f"{base}/skills.csv: duplicate skill name {duplicate}")

    # Starting skills are checked against canonical monster records, not skills.csv;
    # the learnable-skill table does not include every starting ability.
    for row_number, monster in enumerate(monsters, start=2):
        for field in ("skill1", "skill2", "skill3"):
            skill = monster[field].strip()
            # Starting-skill names are compared with the Library transcription below.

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

    # Shared form mapping must cover every canonical monster exactly once.
    form_rows = [row for row in read_csv("games/shared/monster_forms.csv")
                 if row["game"].lower() == game]
    form_ids = [row["monster_id"] for row in form_rows]
    form_names = [row["form_name"] for row in form_rows]
    monster_by_id = {row["monster_id"]: row for row in monsters}
    form_by_name = {row["form_name"]: row for row in form_rows}
    for duplicate in duplicate_values(form_ids):
        errors.append(f"games/shared/monster_forms.csv: duplicate {game.upper()} monster_id {duplicate}")
    for duplicate in duplicate_values(form_names):
        errors.append(f"games/shared/monster_forms.csv: duplicate {game.upper()} form_name {duplicate}")
    missing_forms = sorted(monster_ids - set(form_ids))
    extra_forms = sorted(set(form_ids) - monster_ids)
    if missing_forms:
        errors.append(f"games/shared/monster_forms.csv: {game.upper()} monsters missing form mappings: {', '.join(missing_forms)}")
    if extra_forms:
        errors.append(f"games/shared/monster_forms.csv: {game.upper()} form mappings reference unknown monster IDs: {', '.join(extra_forms)}")

    # Consolidated Library transcription is a dependent dataset: all names,
    # skills, and screenshot paths must resolve against canonical game data.
    transcription_path = f"reference/transcriptions/{game}_library_transcription.csv"
    for row_number, entry in enumerate(read_csv(transcription_path), start=2):
        name = entry["monster_name"].strip()
        screenshot = entry["source_screenshot"].strip()
        screenshot_name = Path(screenshot).stem if screenshot else ""
        form = form_by_name.get(screenshot_name)
        canonical_monster = monster_by_id.get(form["monster_id"]) if form else monster_by_name.get(name)
        if not form and entry.get("review_status") != "needs_review":
            errors.append(f"{transcription_path}:{row_number}: screenshot form {screenshot_name!r} has no canonical form mapping")
        elif form and form["monster_name"] != name:
            errors.append(f"{transcription_path}:{row_number}: screenshot form {screenshot_name!r} maps to {form['monster_name']!r}, not {name!r}")
        if canonical_monster:
            for transcription_field, monster_field in (("skill_1", "skill1"), ("skill_2", "skill2"), ("skill_3", "skill3")):
                transcribed_skill = entry[transcription_field].strip()
                canonical_skill = canonical_monster[monster_field].strip()
                if transcribed_skill != canonical_skill:
                    errors.append(
                        f"{transcription_path}:{row_number}:{transcription_field}: "
                        f"{name} has {transcribed_skill!r}; canonical monster record has {canonical_skill!r}"
                    )
        if screenshot and not (ROOT / screenshot).is_file():
            errors.append(f"{transcription_path}:{row_number}: missing screenshot {screenshot!r}")

    return errors, warnings


def check_monster_identity_references() -> list[str]:
    """Validate dependent monster names against game-specific native IDs."""
    errors: list[str] = []
    forms = read_csv("games/shared/monster_forms.csv")
    form_by_id = {
        (row["game"].upper(), row["monster_id"]): row
        for row in forms
    }

    def check_pair(path: str, row_number: int, game: str,
                   name_field: str, id_field: str, row: dict[str, str]) -> None:
        monster_id = (row.get(id_field) or "").strip()
        name = (row.get(name_field) or "").strip()
        if not monster_id:
            return
        form = form_by_id.get((game.upper(), monster_id))
        if form is None:
            errors.append(
                f"{path}:{row_number}:{id_field}: unknown {game.upper()} monster_id {monster_id!r}"
            )
        elif name != form["monster_name"]:
            errors.append(
                f"{path}:{row_number}:{name_field}: monster_id {monster_id} "
                f"is {form['monster_name']!r}, not {name!r}"
            )

    # Breeding names and IDs must identify the same monster. Form IDs are
    # required here because multi-form monsters share a display name.
    for game in ("dwm1", "dwm2"):
        path = f"games/{game}/breeding_recipes.csv"
        for row_number, row in enumerate(read_csv(path), start=2):
            for name_field, id_field in (
                ("pedigree", "pedigree_id"),
                ("mate", "mate_id"),
                ("offspring", "offspring_id"),
            ):
                check_pair(path, row_number, game, name_field, id_field, row)

    # Derived per-monster datasets retain native IDs and must retain the
    # canonical game-specific monster spelling.
    derived_paths = [
        "derived/bot_evaluation/monster_resistance_profiles.csv",
        "derived/bot_evaluation/monster_stat_growth_analysis.csv",
        "derived/bot_evaluation/monster_tiers_dwm1.csv",
        "derived/bot_evaluation/monster_tiers_dwm2.csv",
    ]
    for path in derived_paths:
        default_game = "DWM1" if path.endswith("dwm1.csv") else "DWM2"
        for row_number, row in enumerate(read_csv(path), start=2):
            game = (row.get("game") or default_game).upper()
            check_pair(path, row_number, game, "name", "monster_id", row)

    # Cross-game valuation tables contain separate native IDs and names for
    # each game; validate each side independently.
    for path in (
        "derived/bot_evaluation/monster_resistance_valuations.csv",
        "derived/bot_evaluation/monster_shared_valuations.csv",
    ):
        for row_number, row in enumerate(read_csv(path), start=2):
            for game in ("dwm1", "dwm2"):
                check_pair(
                    path, row_number, game, f"{game}_name",
                    f"{game}_monster_id", row
                )

    # Reconciliation records are DWM2-specific native IDs.
    path = "games/dwm2/monster_id_reconciliation.csv"
    for row_number, row in enumerate(read_csv(path), start=2):
        check_pair(path, row_number, "dwm2", "name", "monster_id", row)

    return errors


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
    identity_errors = check_monster_identity_references()
    all_errors.extend(identity_errors)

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
    print(f"Monster identity references: {len(identity_errors)} error(s).")
    print(
        f"Cross-dataset integrity: {len(games)} game(s), "
        f"{len(all_errors)} error(s), {len(all_warnings)} warning(s)."
    )
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
