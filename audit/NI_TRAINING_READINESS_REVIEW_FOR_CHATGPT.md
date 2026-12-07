# Ni MACE Training Readiness Review for ChatGPT

**Audit mode:** read-only review. No training, notebook execution, or modification of source datasets, splits, checkpoints, models, or historical reports was performed. This new report is the only output created by this task.
**Project root:** `C:\Users\Asus\Documents\Default Project`

## 1. Executive summary

**Decision: NOT READY for MACE retraining now.** All four requested files were found and read completely. One version of each requested name exists in the project tree, under `final_work/data_discovery/`. The inventory contains five available dataset ZIP records, an explicitly missing expected `...-001.zip`, the MACE artifact archive, and the full JSON source. The candidate catalog contains **192 rows**: 96 full-JSON rows plus 96 ZIP-view rows. Because both views are retained, catalog counts are `Slab candidate=150, Bulk=42`; the unique full-JSON scan counts are **75 slabs and 21 bulk**. All catalog slab-screened rows have finite energy/force flags and nonzero force atoms, but these are only screening results. All candidates use the six historical material IDs; provenance yields **0 approved independent groups**.

The gate document is **BLOCKED**, and cross-checking supports it. The 96 JSON rows have empty `config_id`; the 96 ZIP rows have populated configuration IDs that overlap the historical set. No new validation group is certified.

## 2. Files found and read status

| File | Full path | Bytes | Lines | SHA-256 | Status |
|---|---|---:|---:|---|---|
| `ARCHIVE_INVENTORY.csv` | `C:\Users\Asus\Documents\Default Project\final_work\data_discovery\ARCHIVE_INVENTORY.csv` | 2528 | 9 | `39a047805bdbd8efb2501ad02dbe7e4ba021bfb8104e9a273eaf6e3413cb63eb` | **READ COMPLETELY** |
| `NI_CANDIDATE_CATALOG.csv` | `C:\Users\Asus\Documents\Default Project\final_work\data_discovery\NI_CANDIDATE_CATALOG.csv` | 136275 | 193 | `5b05ee0aeb604505624d02f53749028a0ee1516143c305e479edbbecbf90c3ad` | **READ COMPLETELY** |
| `PROVENANCE_AND_GROUP_INDEPENDENCE.csv` | `C:\Users\Asus\Documents\Default Project\final_work\data_discovery\PROVENANCE_AND_GROUP_INDEPENDENCE.csv` | 49361 | 193 | `aa715848135aa681cae27f2931d4daf87b2bbe99d326b4a98c03fe02bc209f4e` | **READ COMPLETELY** |
| `TRAINING_READINESS_GATE.md` | `C:\Users\Asus\Documents\Default Project\final_work\data_discovery\TRAINING_READINESS_GATE.md` | 1326 | 14 | `1f0333fa992cf2d3d8f80363efd7244b22c46d58cd36097c0772bc1bb9e7bb6e` | **READ COMPLETELY** |

- `ARCHIVE_INVENTORY.csv`: 8 records; columns: `artifact, kind, exists, size_bytes, sha256, checked_utc, member_count, members_or_status`; empty fields: none; duplicate complete rows: 0.
- `NI_CANDIDATE_CATALOG.csv`: 192 records; columns: `source, member, config_id, mp_id, formula, n_atoms, cell_a_A, cell_b_A, cell_c_A, pbc, energy_raw, force_key, force_finite, energy_finite, force_nonzero_atoms, force_rms_eV_A, force_fmax_eV_A, classification, classification_reason, confidence, vacuum_gap_A, vacuum_axis, cell_lengths_json, geometry_evidence, payload_sha256`; empty fields: `{'source': 0, 'member': 0, 'config_id': 96, 'mp_id': 0, 'formula': 0, 'n_atoms': 0, 'cell_a_A': 0, 'cell_b_A': 0, 'cell_c_A': 0, 'pbc': 0, 'energy_raw': 0, 'force_key': 0, 'force_finite': 0, 'energy_finite': 0, 'force_nonzero_atoms': 0, 'force_rms_eV_A': 0, 'force_fmax_eV_A': 0, 'classification': 0, 'classification_reason': 0, 'confidence': 0, 'vacuum_gap_A': 0, 'vacuum_axis': 0, 'cell_lengths_json': 0, 'geometry_evidence': 0, 'payload_sha256': 0}`; duplicate complete rows: 0.
- `PROVENANCE_AND_GROUP_INDEPENDENCE.csv`: 192 records; columns: `source, config_id, mp_id, classification, confidence, payload_sha256, exact_id_overlap_historical, shared_mp_id_historical, source_group, geometry_group, independence_status, evidence`; empty fields: `{'source': 0, 'config_id': 96, 'mp_id': 0, 'classification': 0, 'confidence': 0, 'payload_sha256': 0, 'exact_id_overlap_historical': 0, 'shared_mp_id_historical': 192, 'source_group': 0, 'geometry_group': 0, 'independence_status': 0, 'evidence': 0}`; duplicate complete rows: 0.
- `TRAINING_READINESS_GATE.md`: 14 lines; read in full.

## 3. ARCHIVE_INVENTORY findings

| Artifact | Kind | Exists | Size bytes | Members | Status/details |
|---|---|---:|---:|---:|---|
| `MPtrj_dataset-20261206T215404Z-1-002.zip` | MPtrj zip | True | 17472 | 3 | MPtrj_dataset/training_v2/Ni_valid.extxyz | MPtrj_dataset/Ni_96_classified.csv | MPtrj_dataset/training_v2/Ni_test.extxyz |
| `MPtrj_dataset-20261206T215404Z-1-003.zip` | MPtrj zip | True | 12489 | 3 | MPtrj_dataset/Ni_audit.csv | MPtrj_dataset/Ni_bulk_audit.csv | MPtrj_dataset/Ni_96_audit.csv |
| `MPtrj_dataset-20261206T215404Z-1-004.zip` | MPtrj zip | True | 14860 | 2 | MPtrj_dataset/Ni_test.extxyz | MPtrj_dataset/Ni_train.extxyz |
| `MPtrj_dataset-20261206T215404Z-1-005.zip` | MPtrj zip | True | 18963 | 2 | MPtrj_dataset/Ni_valid.extxyz | MPtrj_dataset/Ni_bulk_slab.extxyz |
| `MPtrj_dataset-20261206T215404Z-1-006.zip` | MPtrj zip | True | 39897 | 2 | MPtrj_dataset/training_v2/Ni_train.extxyz | MPtrj_dataset/Ni_5000.jsonl |
| `MPtrj_dataset-20261206T215404Z-1-001.zip` | expected MPtrj zip missing | False |  |  |  |
| `MACE_Ni_Training_Artifacts.zip` | MACE artifact zip | True | 11298060 | 14 | logs/Ni_bulk_slab_baseline_run-123.log | logs/Ni_bulk_slab_baseline_run-123_debug.log | logs/Ni_bulk_slab_group_v2_run-123.log | logs/Ni_bulk_slab_group_v2_run-123_debug.log | results/Ni_bulk_slab_baseline_run-123_train.txt | results/Ni_bulk_slab_baseline_run-123_train_Default_stage_one.png | results/Ni_bulk_slab_group_v2_run-123_train.txt | results/Ni_bulk_slab_group_v2_run-123_train_Default_stage_one.png | checkpoints/Ni_bulk_slab_baseline_run-123.model | checkpoints/Ni_bulk_slab_baseline_run-123_epoch-44.pt | checkpoints/Ni_bulk_slab_group_v2_run-123.model | checkpoints/Ni_bulk_slab_group_v2_run-123_epoch-1.pt | Ni_bulk_slab_group_v2.model | Ni_bulk_slab_group_v2_compiled.model |
| `MPtrj_2022.9_full-001.json` | full JSON streaming source | True | 12188168685 |  |  |

**Found:** dataset ZIPs `...-002` through `...-006`, `MACE_Ni_Training_Artifacts.zip`, and `MPtrj_2022.9_full-001.json`. **Missing:** expected `MPtrj_dataset-20261206T215404Z-1-001.zip`. The full JSON is recorded as `NOT_HASHED_12GB_LIMIT`; this is not a complete integrity hash.

`...-006.zip` contains `MPtrj_dataset/Ni_5000.jsonl` and produced 96 Ni catalog rows. Other dataset ZIPs are split/audit views (EXTXYZ/CSV), not evidence of additional independent structures. Archive member extraction/read success is not scientific verification: no archive row proves independent lineage, surface orientation, termination, or training suitability.

Historical artifacts associated with the experiment are `data/Ni_bulk_slab.extxyz`, `data/training_v2/Ni_train.extxyz`, `Ni_valid.extxyz`, `Ni_test.extxyz`, MACE logs/models/checkpoints, and prior audit reports. They were read as context only.

## 4. NI_CANDIDATE_CATALOG findings

- Total: **192**. By source basename: `{'MPtrj_2022.9_full-001.json': 96, 'MPtrj_dataset-20261206T215404Z-1-006.zip': 96}`.
- By classification: `Slab candidate=150, Bulk=42`. By `mp_id`: `mp-1014111=72, mp-1094136=78, mp-23=14, mp-1008728=16, mp-10257=10, mp-1246134=2`.
- Slab candidate rows with finite energy and forces: **150**; with at least one force component >1e-8: **150**. These are duplicate-view row counts; the unique full-JSON counts are 75 and 75.
- Distinct payload hashes: **192/192**. The two source views must not be counted as 192 independent structures.

### Metadata and validity

- JSON rows have populated `mp_id` but empty `config_id` (96/96). ZIP rows have populated IDs, and those IDs overlap the historical configuration set.
- Available fields include formula, atom count, cell lengths, raw energy, force key/finite flags, force RMS/Fmax, classification, vacuum-gap evidence, source/member, and payload hash.
- No explicit Miller orientation, termination, layer count, vacancy/defect, adsorbate, trajectory parent, relaxation lineage, or independent-generation field exists. These are **UNKNOWN**, not inferred. `pbc` is recorded as `unknown_json_structure_periodic`, not direct proof.

| Category | Catalog evidence | Status |
|---|---|---|
| Bulk Ni | 21 `Bulk` rows | Screened only |
| Ni slab/surface | 75 `Slab candidate` rows | Vacuum-gap screen only |
| Orientation/termination/layers | No fields | UNKNOWN |
| Vacancy/defect/adsorbate | No fields; all selected rows pure Ni | UNKNOWN / no multielement candidate |
| Distortion/trajectory state | No lineage fields | UNKNOWN |
| Vacuum thickness | `vacuum_gap_A` heuristic | Screening evidence only |

The 96 JSON rows and 96 ZIP rows share the same six IDs and are duplicate source views. No row is cleared for new train/validation/test use. Historical `mp-1014111` remains comparison-only.

## 5. PROVENANCE_AND_GROUP_INDEPENDENCE findings

- Records: 192; source groups: 6; statuses: `same_source_group=96, historical_overlap=96`.
- Group counts:
| Source group | Rows |
|---|---:|
| `mp-1008728` | 16 |
| `mp-1014111` | 72 |
| `mp-10257` | 10 |
| `mp-1094136` | 78 |
| `mp-1246134` | 2 |
| `mp-23` | 14 |

- The six groups are `mp-1008728, mp-1014111, mp-10257, mp-1094136, mp-1246134, mp-23` and exactly match historical IDs: `mp-1008728, mp-10257, mp-1094136, mp-1246134, mp-23, mp-1014111`.
- `source_group` is effectively `mp_id`; no separate parent/trajectory lineage is present. `geometry_group` is hash-like, but this CSV does not document its descriptor, tolerance, atom mapping, or periodic-cell method.
- Different geometry-group values do not prove scientific independence; absence of a duplicate label does not prove no near-duplicate. Trajectory correlation is **NOT VERIFIED**.
- All statuses are `same_source_group`, so this file supports exclusion, not PASS.

## 6. TRAINING_READINESS_GATE.md

### Full text read from source

```markdown
# Training readiness gate

## Decision: **BLOCKED**

The full JSON scan discovered Ni records and geometrically screened slab candidates, but the gate is not PASS yet. The scan alone does not establish that the apparent nonhistorical slab source IDs are independent geometry groups: trajectory correlation, duplicated source records across archives, and near-duplicate relationships require explicit candidate-level review. The five available dataset ZIPs are mostly split/audit views and are not proof of new data.

Evidence supporting the block:
- Historical test `mp-1014111` remains used and isolated.
- Historical training already contains slab group `mp-1094136`; shared source IDs cannot be treated as new validation.
- The raw JSON label-unit schema is not fully self-describing; compatibility relies on the documented MPtrj/ASE convention.
- Current classifier is a screening method, not sufficient alone to certify surface geometry.
- The external inventory contains only five `MPtrj_dataset*.zip` files; the expected sixth `...-001.zip` was not found.

No training was run. To move to PASS, review the finite nonzero-force slab rows, confirm at least one complete source group is not historical, resolve geometry near-duplicates, confirm units/labels, and freeze a group-aware validation/test design.
```

### Criterion cross-check

| Criterion | Document status | Actual evidence | Verification | Notes |
|---|---|---|---|---|
| Data availability | BLOCKED | 96 candidates plus duplicate view; expected ZIP missing | PARTIAL | No new independent group |
| Label completeness | Blocked caveat | Finite flags present for screened rows; unit schema incomplete | PARTIAL | Raw unit provenance not self-describing |
| Label validity | Blocked caveat | Finite energy/force flags and force counts | PARTIAL | Physical units/outliers not independently certified |
| Duplicate handling | BLOCKED | Two source views; historical ID overlap | PARTIAL | No candidate cleared as new |
| Provenance | BLOCKED | All six IDs historical; JSON IDs absent | FAIL for new data | No new provenance group |
| Group independence | BLOCKED | 0 approved; no lineage | NOT VERIFIED | mp_id is insufficient |
| Split separation | BLOCKED for new design | Historical split no cross-split overlap | PARTIAL | New catalog maps to historical groups |
| Validation representativeness | BLOCKED | Old validation bulk/near-zero; no new slab group | FAIL | No representative slab validation |
| Slab/bulk coverage | Screening only | 75 slab, 21 bulk; geometry metadata absent | PARTIAL | Counts are not scientific coverage proof |
| Historical test preservation | PASS in context | mp-1014111 comparison-only | PASS | Must not tune on it |
| Reproducibility | PARTIAL | Reports/hashes/source paths exist | PARTIAL | Missing archive and IDs/lineage |
| CPU MACE retraining | BLOCKED | Gate says no training | FAIL | Do not retrain now |

## 7. Historical context and pre-OpenCode experiments

- Historical reconstruction: working dataset 96 configurations; split **53 train / 7 validation / 36 test**. Groups: train `mp-1008728`, `mp-10257`, `mp-1094136`, `mp-1246134`; validation `mp-23`; previously evaluated test `mp-1014111`.
- Historical validation is seven monatomic bulk structures with nearly zero forces; historical test is one slab group and must remain comparison-only.
- Baseline group-v2 documented metrics: test energy RMSE **354.1 meV/atom**, force RMSE **572.6 meV/A**. Prior documents also record earlier exploratory/interrupted work and a different 67/14/15 split; these are not erased or replaced.
- Existing phase-4 audits verify no cross-split mp/config overlap, but leave trajectory correlation, orientation, termination, layer count, vacuum, adsorbate, and lineage unresolved.
- Discovery improved inventory breadth and screening (1,580,395 configurations scanned; 96 pure-Ni; 75 slab-screened), but did not improve certified independent validation coverage: all groups are historical IDs.

## 8. Retraining decision

### NOT READY

Reasons: (1) no independent slab validation group; (2) all six IDs historical; (3) 96 JSON rows lack config IDs; (4) ZIP rows overlap historical IDs and JSON/ZIP are duplicate views; (5) required surface/lineage metadata absent; (6) raw JSON units require convention-based confirmation; (7) old validation is bulk/near-zero-force and old slab test cannot be reused.

## 9. Minimum next actions

1. Obtain a complete slab source group outside all historical splits, with immutable source and trajectory lineage.
2. Preserve configuration and parent/trajectory IDs; never use mp_id alone as independence evidence.
3. Perform documented structure-level near-duplicate screening with tolerances, atom mapping, and periodic-cell handling.
4. Confirm energy/force units and calculator provenance; inspect finite labels and outliers.
5. Freeze group-aware slab validation and separate new test manifests; keep `mp-1014111` comparison-only.
6. Add orientation, termination, layer, vacuum, defect, and trajectory metadata where applicable.
7. Only then create a new training plan/output location; do not overwrite historical artifacts.

## 10. Uncertainties and missing evidence

- Exact lineage of JSON configurations is unavailable; geometry hash method/tolerance is undocumented.
- No direct evidence for orientation, termination, layers, defects, adsorbates, or trajectory correlation.
- Full JSON lacks the inventory hash due to the 12-GB limit.
- Expected `...-001.zip` was not found.
- Finite labels do not prove correct units, calculator consistency, or absence of outliers.

## 11. Appendix

- Columns archive: `artifact, kind, exists, size_bytes, sha256, checked_utc, member_count, members_or_status`
- Columns candidate: `source, member, config_id, mp_id, formula, n_atoms, cell_a_A, cell_b_A, cell_c_A, pbc, energy_raw, force_key, force_finite, energy_finite, force_nonzero_atoms, force_rms_eV_A, force_fmax_eV_A, classification, classification_reason, confidence, vacuum_gap_A, vacuum_axis, cell_lengths_json, geometry_evidence, payload_sha256`
- Columns provenance: `source, config_id, mp_id, classification, confidence, payload_sha256, exact_id_overlap_historical, shared_mp_id_historical, source_group, geometry_group, independence_status, evidence`

| Example source | mp_id | config_id | Class | Energy finite | Force finite | Nonzero force atoms | Vacuum gap A |
|---|---|---|---|---|---|---:|---:|
| `MPtrj_2022.9_full-001.json` | `mp-1014111` | `(empty)` | Slab candidate | True | True | 4 | 14.530068088398542 |
| `MPtrj_2022.9_full-001.json` | `mp-1014111` | `(empty)` | Slab candidate | True | True | 4 | 14.36134210280332 |
| `MPtrj_dataset-20261206T215404Z-1-006.zip` | `mp-1014111` | `mp-1014111-0-13` | Slab candidate | True | True | 4 | 14.530068088398542 |
| `MPtrj_dataset-20261206T215404Z-1-006.zip` | `mp-1014111` | `mp-1014111-0-12` | Slab candidate | True | True | 4 | 14.36134210280332 |

### Five most important findings

1. Four requested files are complete/readable, but the gate is blocked.
2. There are 75 slab-screened finite/nonzero-force rows, but zero certified independent groups.
3. JSON candidates lack configuration IDs; ZIP candidates overlap historical IDs.
4. Historical validation is bulk/near-zero-force and historical test is comparison-only.
5. Provenance, geometry diversity, lineage, and raw label-unit evidence are insufficient for defensible retraining.
