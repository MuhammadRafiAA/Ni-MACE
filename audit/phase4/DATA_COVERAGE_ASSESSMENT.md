# Phase 4 — Data Coverage Assessment

## Scope and evidence

**VERIFIED:** This assessment uses the existing read-only audits and the final EXTXYZ split statistics. No records, labels, models, or splits were modified. The 12 GB JSON source was not loaded.

Sources:

- `audit/DATASET_INTEGRITY.md`
- `audit/DATASET_STATISTICS.md`
- `audit/SPLIT_LEAKAGE_ANALYSIS.md`
- `data/Ni_bulk_slab.extxyz`
- `data/training_v2/Ni_train.extxyz`
- `data/training_v2/Ni_valid.extxyz`
- `data/training_v2/Ni_test.extxyz`

## Verified composition and group structure

**VERIFIED:** All 96 configurations contain Ni only. No composition diversity beyond elemental Ni is represented in the working dataset.

**VERIFIED:** The final split contains six observed `mp_id` groups:

| Split | Groups | Configurations | Domain composition | Atom count |
|---|---|---:|---|---:|
| Train | `mp-1008728`, `mp-10257`, `mp-1094136`, `mp-1246134` | 53 | 39 slab, 14 bulk | 171 |
| Validation | `mp-23` | 7 | 7 bulk | 7 |
| Previously evaluated test | `mp-1014111` | 36 | 36 slab | 142 |

**VERIFIED:** The training set is strongly concentrated in the slab group `mp-1094136` with 39 of 53 configurations. The validation set is one monatomic bulk group. The previous test set is one independent slab group.

## Atom-count and structural-size coverage

**CALCULATED:** The complete dataset contains 320 atoms across 96 configurations.

**VERIFIED from the prior audit:**

- Training includes one-atom and two-atom bulk configurations plus two- and four-atom slab configurations.
- Validation contains only one-atom configurations.
- The previous test contains one two-atom configuration and 35 four-atom configurations.

**INTERPRETATION:** The training set contains the same broad atom-count categories as the previous test, but atom count alone does not establish coverage of surface geometry, separation, orientation, termination, or deformation state. The group separation means the test group remains a genuine group extrapolation relative to training, subject to the limitation that it is only one group.

## Force coverage

| Split | Force-component RMS (eV/Å) | Mean atomic force magnitude (eV/Å) | Maximum configuration Fmax (eV/Å) | Near-zero-force configurations |
|---|---:|---:|---:|---:|
| Train | 0.552295 | 0.450865 | 4.918299 | 14/53 |
| Validation | 0.000000 | 0.000000 | approximately 0.000001 | 6/7 |
| Previous test | 0.336635 | 0.241345 | 3.030190 | 0/36 |

**CALCULATED:** The validation force distribution is degenerate and does not cover the nonzero-force slab regime.

**VERIFIED:** The training set includes nonzero-force slab configurations and reaches a higher Fmax than the previous test. However, force-range overlap is not equivalent to structural coverage.

**DATA GAP:** The current validation design lacks low-, medium-, and high-force slab representatives. This prevents meaningful force-based checkpoint selection and model comparison.

## Energy coverage

| Split | Energy/atom mean (eV) | Energy/atom standard deviation (eV) |
|---|---:|---:|
| Train | -5.002121 | 0.414825 |
| Validation | -5.713974 | 0.105959 |
| Previous test | -5.118910 | 0.162261 |

**INTERPRETATION:** The validation energy distribution is separated from the training and previous-test means, but this does not compensate for its lack of slab force coverage. Energy-only validation could favor a model that is unsuitable for slab forces.

## Geometry and metadata diversity

**VERIFIED:** The available working metadata includes `config_id`, `mp_id`, `domain`, positions, cell information, energy, and forces.

**VERIFIED:** `config_type` is absent from the final split metadata. The audits do not establish surface orientation, Miller index, termination, number of layers, vacuum thickness, adsorbate identity, or trajectory lineage.

**UNRESOLVED:** Whether configurations within a group are trajectory frames, independently generated structures, relaxed structures, perturbations, or mixtures cannot be determined completely from the available metadata.

**DATA GAP:** Geometry diversity cannot be audited at the required scientific level until provenance and structural descriptors are available.

## Coverage of the previous test group

**VERIFIED:** The previous test group has no `mp_id` or `config_id` overlap with training or validation, and no cross-split near-duplicate candidates were found by the documented screening method.

**CALCULATED:** Training has 39 slab configurations while the previous test has 36 slab configurations. Both contain two- and four-atom structures.

**INTERPRETATION:** The training data cover the slab domain and some matching atom-count categories, but the poor held-out results demonstrate that this coverage is insufficient for reliable group generalization. The previous test group should now be treated as **previously evaluated**, not as an untouched test set for future design decisions.

## Most important gaps

1. **VERIFIED:** No representative slab validation group exists.
2. **VERIFIED:** Slab training data are concentrated in one dominant group.
3. **VERIFIED:** The validation force distribution is nearly all zero.
4. **UNRESOLVED:** Surface orientation, termination, layer count, and trajectory lineage are not available in the working metadata.
5. **RECOMMENDATION:** Add independent slab groups and metadata sufficient to stratify geometry and force regimes before a new training study.
