# Research Backlog

This file tracks research questions and verification work that support the repository's research and records halves. It is not a canonical game-data source.

## High priority

### Dream Egg mechanics — DWM2

**Priority:** High  
**Status:** Not yet investigated; important for future bot functionality  
**Primary source lead:** Prima's Official Strategy Guide, printed page 43

Understand the Dream Egg system experimentally rather than treating the guide's short description as a complete specification.

Questions to resolve:

- Where and how is a Dream Egg obtained, and what game state identifies it?
- Which item-feeding actions and item quantities affect the eventual monster?
- How are family, monster identity, and any stat outcomes selected?
- Are feeding effects cumulative, weighted, threshold-based, order-dependent, or partly random?
- What data is stored in the Egg's save/RAM record after each feeding?
- What exact Game Link trade sequence causes the Egg to hatch?
- Is the result determined before the trade, during link negotiation, or after a trade-state transition?
- Can the process be repeated deterministically with controlled save states and recorded RAM snapshots?
- What bot workflow is required to feed a target Egg and coordinate the trade/hatching step?

**Expected approach:** Capture baseline and post-feeding save/RAM states; vary one item/action at a time; record item order and quantities; inspect trade-related state transitions; repeat experiments to separate deterministic effects from randomness. Preserve untouched save states as controls.

### Prima breeding-pattern comparison

**Priority:** High  
**Status:** Pending  
**Source:** Prima's Official Strategy Guide, printed pages 41–42

Compare the guide's Basic Breeding by Family, Monster × Family, and Monster-Specific patterns against the existing canonical breeding datasets:

- `games/dwm1/breeding_recipes.csv`
- `games/dwm2/breeding_recipes.csv`

Do not create duplicate recipe datasets. Identify only missing records, conflicting parent/result mappings, different conditions, or guide errors. Preserve the guide's Base Monster/Mate Monster order and record discrepancies with page references. DWM2 coverage is known to need further completeness verification.

## Additional follow-up

- Verify the retained `resources/guides/prima_dwm2/breeding_plus_levels.csv` table against in-game behavior or ROM code.
- Complete the final Prima guide transcription audit: spelling, version-color assignments, page references, duplicates, and uncertain entries.
### DWM2 monster classification fields: sex, flying, and metal

**Priority:** High  
**Status:** Existing DWM2 fields are incomplete or not yet independently established

Investigate the source and in-game meaning of the DWM2 `sex`, `fly`, and `metal` fields in `games/dwm2/monsters.csv`.

- Determine whether every DWM2 species has a defined sex-ratio code and whether blank values are meaningful, unavailable, or transcription gaps.
- Establish the actual sex-ratio behavior represented by each code through controlled recruitment/breeding experiments and, where possible, ROM/RAM or disassembly evidence.
- Determine the authoritative source and behavior for flying classification, including any gameplay effects and species-specific exceptions.
- Identify how the game determines metal classification, including all species flagged as metal and any version-specific behavior.
- Compare DWM1 and DWM2 representations without assuming that similarly named fields share identical encodings or semantics.
- Update canonical records only when supported by evidence; record provenance and confidence.

### DWM2 breeding compilation: investigate the 145,924 figure

**Priority:** High  
**Status:** Count/source not established

Investigate the reported compilation of approximately 145,924 DWM2 breeding combinations. The current `games/dwm2/breeding_recipes.csv` contains 1,273 records, so the larger figure must not be described as 145,924 explicitly listed game recipes without establishing what it counts.

- Locate the original source and determine whether 145,924 counts explicit recipes, generated parent pairings, possible breeding outcomes, permutations, or a search-space expansion.
- Establish whether parent order is significant and whether family/special-category rules were expanded into individual monster pairings.
- Reconcile the source's raw record count with the 1,273 records currently in the canonical DWM2 CSV.
- Identify duplicates, impossible or ineligible pairs, version differences, and whether the compilation includes all game rules or only a derived expansion.
- Preserve the original source and methodology; do not import expanded combinations as canonical recipes unless each row's meaning is clear.

### DWM1/DWM2 breeding completeness and source reconciliation

**Priority:** High  
**Status:** Pending source comparison

- DWM1 currently has 1,022 records in `games/dwm1/breeding_recipes.csv`, including default-table and explicit-list records. Confirm the coverage boundary and source completeness rather than equating record count with every possible parent pairing.
- DWM2 currently has 1,273 records in `games/dwm2/breeding_recipes.csv`, sourced from a community compilation. Establish completeness against primary game behavior, ROM/disassembly, and the Prima patterns.
- Compare Prima's family-by-family, Monster × Family, and Monster-Specific patterns against both canonical files. Record only discrepancies and missing information; do not create a duplicate canonical dataset.

### DWM1 personality and vault encoding

**Priority:** Medium  
**Status:** Open RAM hypotheses

- Determine the numeric encoding and thresholds for the low/medium/high personality levels in `shared/personalities.csv`; use live RAM with known personality states rather than inferring values from third-party code descriptions.
- Validate the 40 DWM1 vault item slots: ordering, item-ID mapping, empty-slot encoding, and whether additional vault metadata exists.
- Resolve the reported `0xA4` second-monster offset against the supported `0x95` monster-record stride and test the claimed farm/party ordering behavior.

### DWM2 growth data verification

**Priority:** Medium  
**Status:** Research dependency

Verify DWM2 growth behavior across the full level range, including the previously identified level 0–31 growth-table work. Keep observed game behavior separate from derived or inferred growth parameters.

