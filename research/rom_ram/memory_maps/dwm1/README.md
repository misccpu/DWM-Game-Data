# DWM1 memory map

DWM1 is the first target for memory-map and RAM-structure research.

## Files

- [Address registry](address_registry.csv): authoritative CSV index of investigated DWM1 address ranges, structures, and fields.
- [Registry guide](../REGISTRY_GUIDE.md): schema, controlled statuses, address conventions, and evidence requirements.

## Current state

The registry is intentionally empty apart from its header. No DWM1 RAM addresses or structures have been asserted here yet.

## Research order

1. Establish the CPU memory map and relevant cartridge banking behavior.
2. Identify reliable emulator RAM capture procedures.
3. Create controlled before/after experiments.
4. Locate candidate monster records and verify their fields.
5. Expand to party, farm/stable, Library, and progression structures.

All addresses must be tied to the exact DWM1 ROM identity in `rom_manifest/roms.csv`. Keep ROM file offsets, CPU addresses, and bank context separate.
