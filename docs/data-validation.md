# Data Validation

The repository uses JSON Schema Draft 2020-12 to validate parsed CSV records. CSV remains the canonical storage format for flat tabular datasets; validation does not convert or rewrite source files.

## Run validation

Install the development dependency:

```bash
python -m pip install -r requirements-dev.txt
```

Validate every registered dataset:

```bash
python scripts/validate_data.py
```

Validate one dataset:

```bash
python scripts/validate_data.py --dataset games/dwm1/monsters.csv
```

Run the validator's unit tests:

```bash
python -m unittest discover -s tests -v
```

## Dataset registry

`validation/datasets.json` is the explicit mapping between CSV files and schemas. Every tracked CSV intended for validation should have exactly one registry entry. Shared schemas may be used by multiple datasets where their record structures are intentionally the same (for example, the DWM1 and DWM2 monster tables).

When adding a dataset:
1. Add its schema under `schemas/`.
2. Add its CSV path and schema path to the registry.
3. Add or update tests when the validation behavior requires it.
4. Run the full validator and unit tests.

## Conversion behavior

CSV cells are converted to JSON values using each property's declared schema type. Integer and number fields are parsed numerically, booleans accept `true`/`false` and `1`/`0`, and string fields remain strings. Empty cells become JSON `null` only when the property schema explicitly allows null; otherwise they remain empty strings and are validated normally.

The validator checks schema validity, exact CSV header/property alignment, row width, and each record against its schema. It does not yet check cross-dataset references, uniqueness across rows, game-specific business rules, or dataset completeness. Those belong to the next integrity-validation layer.
