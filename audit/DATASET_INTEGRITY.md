# Dataset Integrity Audit

**Status:** read-only audit; no dataset files were changed

## Provenance

**VERIFIED:** Combined source: `C:\Users\Asus\Documents\Default Project\data\Ni_bulk_slab.extxyz`
**VERIFIED:** Final split files are under `data/training_v2/` and use REF_energy/REF_forces.
**VERIFIED:** The 12 GB JSON source was not loaded by this audit.

## Counts and labels

| Split | Configurations | Total atoms | Missing labels | Non-finite labels | Nearly-zero-force configs |
|---|---:|---:|---:|---:|---:|
| main | 96 | 320 | 0 | 0 | 20 |
| train | 53 | 171 | 0 | 0 | 14 |
| valid | 7 | 7 | 0 | 0 | 6 |
| test | 36 | 142 | 0 | 0 | 0 |

## Split composition

| Split | mp_id | Domain | Configurations | Atom counts |
|---|---|---|---:|---|
| train | mp-1008728 | bulk | 8 | {1: 8} |
| train | mp-10257 | bulk | 5 | {2: 5} |
| train | mp-1094136 | slab | 39 | {2: 2, 4: 37} |
| train | mp-1246134 | bulk | 1 | {1: 1} |
| valid | mp-23 | bulk | 7 | {1: 7} |
| test | mp-1014111 | slab | 36 | {2: 1, 4: 35} |

## Main dataset versus final split consistency

**CALCULATED:** All 96 final split records were found in the 96-configuration main dataset with matching config_id, mp_id, domain, energy, and forces; maximum absolute force difference=0.000e+00 eV/Å.

## Duplicate screening

**CALCULATED:** Within-split exact geometry screening used rounded cell lengths/angles and sorted minimum-image pair distances (5 decimals). This is a screening fingerprint, not a crystallographic proof.

- train: 2 exact-fingerprint groups; [['mp-1430054-0-0', 'mp-1802081-0-0'], ['mp-1008728-0-0', 'mp-1008728-1-2']]
- valid: 1 exact-fingerprint groups; [['mp-1056594-0-0', 'mp-1793018-0-0']]
- test: 0 exact-fingerprint groups; none
**CALCULATED:** No cross-split near-duplicate candidates were found using the audit screening threshold RMS < 0.02 in the geometry feature vector.
**INTERPRETATION:** The within-train/within-validation fingerprint matches are likely equivalent or repeated source geometries and do not constitute cross-split leakage, but their provenance should be documented before retraining.

## Metadata notes

**VERIFIED:** `config_type` is absent from the final split metadata; domain is present as bulk/slab.
**INTERPRETATION:** The main combined EXTXYZ stores reference labels through its ASE SinglePointCalculator, while training_v2 stores them explicitly as REF_energy/REF_forces.
