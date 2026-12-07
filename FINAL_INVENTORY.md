# Final Project Inventory

**Inventory status:** PASS — read-only inventory completed.

## Core project files

| Item | Path | Size (bytes) | Modified | Exists |
|---|---|---:|---|---|
| Original notebook | `C:\Users\Asus\Downloads\Project_akhir_Komp_Mat.ipynb` | 1,471,271 | 2026-12-07 04:32:49 | PASS |
| Main dataset | `data/Ni_bulk_slab.extxyz` | 56,155 | 2026-12-07 08:10:34 | PASS |
| Training split | `data/training_v2/Ni_train.extxyz` | 30,799 | 2026-12-07 08:10:34 | PASS |
| Validation split | `data/training_v2/Ni_valid.extxyz` | 2,257 | 2026-12-07 08:10:34 | PASS |
| Test split | `data/training_v2/Ni_test.extxyz` | 23,867 | 2026-12-07 08:10:34 | PASS |
| Baseline model | `artifacts/Ni_bulk_slab_group_v2.model` | 33,687,859 | 2026-12-07 08:09:41 | PASS |
| Compiled model | `artifacts/Ni_bulk_slab_group_v2_compiled.model` | 33,787,778 | 2026-12-07 08:09:42 | PASS |
| Epoch-1 checkpoint | `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123_epoch-1.pt` | 36,441,615 | 2026-12-07 08:09:41 | PASS |
| Log-path exported model | `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123.model` | 33,689,571 | 2026-12-07 08:09:41 | PASS |
| Requirements | `requirements.txt` | 2,445 | 2026-12-07 05:19:17 | PASS |
| Demonstrator | `run_demonstrator.py` | 2,491 | 2026-12-07 08:13:07 | PASS |
| Existing metrics | `outputs/test_metrics.csv` | 9,116 | 2026-12-07 08:13:35 | PASS |
| Existing run summary | `outputs/run_summary.json` | 424 | 2026-12-07 08:13:38 | PASS |
| Existing visualization | `outputs/force_comparison_mp-1014111-0-13.html` | 4,831,467 | 2026-12-07 08:13:38 | PASS |

## Environment and audits

- **PASS:** `.venv` exists at `C:\Users\Asus\Documents\Default Project\.venv`.
- **PASS:** `audit/` exists with Phases 1–3 reports and plots.
- **PASS:** `audit/phase4/` exists with data strategy documents.
- **PASS:** Artifact logs, checkpoints, and model exports are present.
- **VERIFIED:** The original notebook and source data were not modified by finalization.

Modification dates were inspected during inventory; this report records sizes and existence as the stable protection check. No large source file was copied.
