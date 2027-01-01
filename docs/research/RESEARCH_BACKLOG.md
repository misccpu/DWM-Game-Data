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
