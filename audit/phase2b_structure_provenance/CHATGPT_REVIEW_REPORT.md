# Phase 2B Structure Identity, Duplicate, and Provenance Review

## Decision: **NOT READY**

This read-only audit extracted **96 full-JSON Ni records**, **96 ZIP records**, and **192 historical EXTXYZ records**. The six candidate material IDs are historical. No candidate slab group is demonstrated independent of all historical splits.

## Identity and comparison method

Each structure was represented by element symbols, atom count, source lattice matrix, wrapped fractional coordinates, periodic comparison flags, labels, and source/member/mp/config/parent IDs. Atom order and global translation were normalized through species-aware periodic matching. No arbitrary rotation or equivalent-cell transform was applied. Direct cell tolerance was 5e-4 A; EXACT tolerance was 1e-05 A RMS/max; NEAR tolerance was 0.02 A RMS/max. See `STRUCTURE_IDENTITY_METHOD.md`.

## JSON versus ZIP

JSON records: 96. ZIP records: 96. Geometry matches: **96**; see `JSON_ZIP_STRUCTURE_MATCHES.csv` for identifiers, RMS/max displacement, cell mismatch, label differences, and identity checks. Payload hashes are serialization hashes, not physical identity.

## Duplicate/leakage

Discovered pair matches: **528**. Candidate-vs-historical matches: **208**. Full-JSON unique geometry components: **92**; exact duplicate components: **4**; near-only components: **0**. See `STRUCTURE_DUPLICATE_PAIRS.csv` and `HISTORICAL_LEAKAGE_CHECK.csv`. Historical test was included only for leakage detection, never model selection. Direct-cell non-match cannot prove independence because equivalent cells, rotations, symmetry, and lineage can be missed.

## Lineage

`CONFIGURATION_LINEAGE.csv` preserves source/member/mp/config/parent IDs. Raw JSON parent IDs identify the source material but do not prove an independent trajectory. No verified independent trajectory group was found. Notebook/log/audit context documents the historical 53/7/36 workflow and earlier manual/exploratory and 67/14/15 experiments, but no new independent slab lineage.

## Group independence

| Quantity | Result |
|---|---:|
| Unique full-JSON Ni records | 96 |
| ZIP-view records | 96 |
| Duplicate/leakage pair records | 528 |
| Unique full-JSON geometry components | 92 |
| Exact duplicate components within full JSON | 4 |
| Near-only duplicate components | 0 |
| Verified parent/trajectory groups | 0 |
| Candidate groups with unknown/unverified independence | 6 |
| Independently sourced slab groups | 0 |
| Future-validation-eligible candidates | 0 |

## Labels

Energy/force finiteness is only PARTIALLY VERIFIED. Across 96 JSON/ZIP matches, maximum energy difference was 0.00638782 and maximum force-component difference was 0.01714744; complete raw unit and calculator provenance remains UNKNOWN. See `LABEL_PROVENANCE_VALIDATION.md`.

## Final conclusion

The discovered records contain multiple source configurations, but the available evidence does not establish a candidate slab group independent of historical train, validation, and test data. Historical validation remains bulk/near-zero-force and historical test `mp-1014111` remains comparison-only. The project remains **NOT READY** for retraining or a defensible new group-aware validation design.
