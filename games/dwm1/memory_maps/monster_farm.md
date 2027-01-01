# DWM1 Monster Farm Memory Map (Preliminary)

## Scope

Working map of the 20 monster records used by the DWM1 farm, plus separately identified RAM structures. This is a research artifact assembled from two community GameShark-code references and address-pattern analysis. It is not yet a verified live-RAM map.

- Game: Dragon Warrior Monsters 1 (DWM1); exact ROM revision applicability not established.
- Record count: 20
- Record size / stride: `0x95` (149 bytes), supported by the Woodus code address progression and independently reported by the banner88 disassembly research.
- Array base: `0xCAC1`
- Array end: `0xD664` (inclusive)

## Sources

Raw transcriptions are retained separately under [research/sources/dwm1](../../research/sources/dwm1/):

- `codes_woodus_dwm1.txt` — Woodus forum GameShark code collection.
- `codes_mcbick_dwm1.txt` — GameFAQs guide by mcbick, including the author's explanatory comments.

The sources are not silently reconciled. Where their claims conflict, the disagreement is called out below.

## Address calculation

For one-based monster slot number n:

```text
record_base(n) = 0xCAC1 + (n - 1) * 0x95
field_address(n, offset) = record_base(n) + offset
```

Each record spans offsets `0x00` through `0x94`, inclusive.

## Record field registry

The machine-readable field definitions are in [monster_farm_fields.csv](monster_farm_fields.csv). The table below includes fields identified by either source; source descriptions are not automatically treated as verified game semantics.

| Offset | Width | Field |
|---:|---:|---|
| `+0x09` | 1 | Species ID |
| `+0x0A` | 1 | Family ID |
| `+0x0B` | 1 | Gender |
| `+0x29–+0x30` | 8 | Learned skill slots |
| `+0x31–+0x49` | 25 | Skill roster / learning queue |
| `+0x4A` | 1 | Status (reported battle ailments) |
| `+0x4B` | 1 | Current level |
| `+0x4C` | 1 | Level cap |
| `+0x4D–+0x4F` | 3 | Experience |
| `+0x50–+0x61` | 18 | Current/max HP, current/max MP, ATK, DEF, AGL, INT, WLD (nine 16-bit values) |
| `+0x62` | 1 | Monster plus / breeding plus |
| `+0x63` | 1 | Egg state |
| `+0x64` | 1 | Charge battle-mode value |
| `+0x65` | 1 | Mixed battle-mode value |
| `+0x66` | 1 | Command battle-mode value |
| `+0x67` | 1 | Cautious battle-mode value |
| `+0x68–+0x81` | 26 | Resistance values (26 consecutive categories) |
| `+0x82` | 1 | Can-fly flag |

### Personality / battle-mode values

The GameFAQs source labels four consecutive bytes Charge, Mixed, Command, and Cautious. The user has clarified that these are battle modes a monster can be commanded to enter. Repeated commands can influence the monster's aptitude for acting intelligently in that mode; these values contribute to personality and its keyword.

The existing personality CSV reportedly represents the levels as low, medium, and high. The numeric encoding of those levels in game RAM is not yet known. Do not infer thresholds or numeric meanings from the GameFAQs code's generic `00–FF` range. When the representation is discovered, update the personality CSV and cite the RAM/disassembly evidence.

### Resistance fields

The GameFAQs source lists 26 consecutive resistance bytes, each with values 0=Weak, 1=Normal, 2=Strong, 3=Immune. It associates each byte with a group of skills/attacks. Preserve the source's grouping in research notes; exact internal semantics and any unused/reserved categories still need verification.

## Separate RAM structures

### Vault inventory

The preliminary 40-slot address registry is in [vault_inventory_slots.csv](vault_inventory_slots.csv).

The GameFAQs source lists 40 consecutive vault-item slots:

- First slot: `0xCA65`
- Last slot: `0xCA8C`
- One byte per slot; address increments by one.

This is separate from the monster-record array beginning at `0xCAC1`. The source does not establish the complete item-ID mapping or whether any additional vault metadata exists. The slots are a promising basis for a Virtual Farm vault view, potentially allowing the user to inspect vault contents without navigating to the in-game vault. Validate slot order, empty-slot encoding, and item-ID interpretation against live RAM before implementing writes or relying on it as authoritative state.

### Scripted encounter controls and IDs

The GameFAQs source also reports scripted encounter controls at `0xDA03–0xDA08`, a Traveler's Gate location at `0xC935`, a floor-change value at `0xC939`, an auto-join code at `0xD9EC`, and a post-battle experience code at `0xDC35`. These are separate from the monster record array and are not yet incorporated into a complete global RAM map.

Its scripted encounter monster-ID table is explicitly described as a different table from the ordinary monster species IDs. Keep those namespaces separate.

## Source disagreement: record spacing and ordering

The Woodus codes show repeated monster-record fields advancing by `0x95`, which is consistent across the 20 slots. The GameFAQs author says to use an offset of `0xA4` to modify Monster 2 and describes record ordering as dependent on farm/party sleep and recruitment order.

The `0xA4` claim conflicts with the `0x95` record stride. Do not use it to revise the record formula. It may reflect a transcription error, a different addressing convention, or a different data arrangement; the cause is unresolved. The reported ordering behavior is a useful test hypothesis, not a verified invariant.

## Reconstructed / completed entries

The regular `0x95` record formula fills missing or inconsistent Woodus source entries:

- Monster 8 stats: canonical offsets `+0x50–+0x61`; source block was one byte later than the record-derived positions.
- Monster 9 stats: canonical offsets `+0x50–+0x61`; source block was one byte later than the record-derived positions.
- Monster 15 maximum MP: `+0x56–+0x57`.
- Monster 16 current HP through maximum MP: `+0x50–+0x57`.
- Monster 14 skills: `+0x29–+0x30`; the source's listed `DC` addresses do not fall in the Monster 14 record, while the record-derived addresses use the `D2` page.

These are pattern-derived corrections/completions, not independent live-RAM observations.

## Unidentified regions

The following portions of each 0x95-byte record remain unmapped:

- `+0x00–+0x08)
- `+0x0C–+0x28)
- `+0x83–+0x94)

## Data interpretation

- Species, family, gender, learned skills, skill roster entries, level, level cap, status, plus, egg state, personality-mode values, resistance values, and flying flag are represented as byte-wide fields by the source codes.
- Stat fields are represented as two-byte little-endian values by the GameShark examples (999 is written as `E7 03`).
- Experience occupies three consecutive bytes. Its precise game semantics and byte interpretation remain to be confirmed.
- The GameShark code format in these sources places the value byte before the two-byte address (for example, `01E711CB` writes `E7` to `0xCB11`, subject to the code device's execution semantics).

## Record bases

| Slot | Base | End |
|---:|---:|---:|
| 1 | `0xCAC1` | `0xCB55` |
| 2 | `0xCB56` | `0xCBEA` |
| 3 | `0xCBEB` | `0xCC7F` |
| 4 | `0xCC80` | `0xCD14` |
| 5 | `0xCD15` | `0xCDA9` |
| 6 | `0xCDAA` | `0xCE3E` |
| 7 | `0xCE3F` | `0xCED3` |
| 8 | `0xCED4` | `0xCF68` |
| 9 | `0xCF69` | `0xCFFD` |
| 10 | `0xCFFE` | `0xD092` |
| 11 | `0xD093` | `0xD127` |
| 12 | `0xD128` | `0xD1BC` |
| 13 | `0xD1BD` | `0xD251` |
| 14 | `0xD252` | `0xD2E6` |
| 15 | `0xD2E7` | `0xD37B` |
| 16 | `0xD37C` | `0xD410` |
| 17 | `0xD411` | `0xD4A5` |
| 18 | `0xD4A6` | `0xD53A` |
| 19 | `0xD53B` | `0xD5CF` |
| 20 | `0xD5D0` | `0xD664` |

## Evidence and next steps

The Woodus address progression supports the 20-record, `0x95)-stride model. The GameFAQs Monster 1 fields align with many Woodus offsets and extend the map. Both are community GameShark references, not live-RAM captures. The banner88 disassembly research independently reports 20 records of 149 bytes and should be cross-checked against the target ROM build, noting its known modified-build contamination.

Priority validation:
1. Confirm record bases and field offsets against live RAM in the target ROM.
2. Verify the 25-byte skill roster and its relationship to skill learning.
3. Determine numeric encodings for the four personality battle-mode values and update the personality CSV when evidence is available.
4. Validate vault slot order, empty encoding, and item IDs for a read-only Virtual Farm vault view.
5. Resolve the reported `0xA4` monster-ordering offset conflict.

