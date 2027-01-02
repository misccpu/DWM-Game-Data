# Cross-Dataset Integrity Validation

Phase 2B supplements the CSV/JSON Schema checks in Phase 2A. Phase 2A verifies that each file is structurally valid; this layer checks selected relationships between files within each game.

Run all checks:

```bash
python scripts/validate_integrity.py
```

Run one game:

```bash
python scripts/validate_integrity.py --game dwm1
python scripts/validate_integrity.py --game dwm2
```

## Checks

- Monster IDs are unique within each game's monster dataset. DWM1 and DWM2 have independent ID spaces.
- Skill names are unique within each game's skill dataset.
- Both endpoints of every skill-upgrade relationship exist in that game's skill dataset.
- Combo skills and all populated combo prerequisites exist in that game's skill dataset.
- Every populated breeding pedigree/mate ID and every offspring ID refers to a monster in the same game's monster dataset.

## Warnings and intentional limits

- Monster starting-skill references are reported as warnings, not errors. The monster starting-skill fields have been reconciled against the in-game Library screenshots, but their printed names are not guaranteed to match the separate skill-acquisition table's naming exactly. The warning identifies those cross-table differences; it does not mean the Library transcription remains unreviewed.
- Resistance-to-skill mappings are not checked against the skill-acquisition table. The resistance dataset explicitly includes staff abilities and other names that are not necessarily learnable skill records.
- Blank pedigree/mate IDs are valid: those fields can identify a family or special category by name instead of a specific monster.
- Shared monster-form mappings must cover every canonical monster exactly once per game, with unique IDs and form names.
- Consolidated Library transcription monster names and starting skills must match the canonical monster records, and every referenced screenshot path must exist.
- This validator does not yet check every monster-name reference in every guide-derived or research dataset; those datasets have their own source semantics and require additional relationship-specific checks.
- A passing result means the relationships covered here are internally consistent; it does not establish that the underlying game research is complete or independently verified.

The validator is deliberately conservative: known incomplete or ambiguous data is surfaced without silently inventing values or blocking validation on relationships that the repository currently documents as unresolved.
