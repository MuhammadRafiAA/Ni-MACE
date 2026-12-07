# Notebook experiment ledger (read-only audit)

Notebook: `C:\Users\Asus\Downloads\Project_akhir_Komp_Mat.ipynb`  
SHA-256: `5583dee21dbb4142db2c8cf8ce8f38302f5fbe855cf556f4323861d1a34a0180`  
Notebook structure: **187 cells** = 186 code + 1 markdown; **185 executed code cells**; unexecuted code cell: **164**. Every cell has one row in `NOTEBOOK_CELL_AUDIT.csv`, including source, execution count, output types/count, captured output text, and captured traceback/error text.

## Unique experiment/workflow units

| ID | Cells | Purpose | Parameters/input | Result/status | Artifact traceability |
|---|---|---|---|---|---|
| NB-EXP-01 | 1â€“4, 53â€“55, 76â€“78 | environment/setup | %pip install mace-torch ase; force reinstall requests and pymatgen-core; version/GPU/tool checks | successful setup, with reinstall side effects recorded | not a model artifact |
| NB-EXP-02 | 5â€“52, 56â€“65, 101â€“138 | MPtrj exploration and Ni filtering/audit | Figshare metadata; 1 MB/20 MB samples; selected mp frames; full download; Ni_5000.jsonl; geometry/force/duplicate/domain analyses | partial: several exploratory errors; cell 105 interrupted; later full-data pipeline continued | `data/Ni_5000.jsonl`, external full JSON, and audit descendants are present; exact Colab intermediate state not fully preserved |
| NB-EXP-03 | 66â€“80 | small 36-config raw-label dry-run | random seed 42; 28/4/4; MACE 16 channels, r_max 4.5, 2 interactions, max_ell 2, batch 4, 5 epochs; energy/forces keys | failed at E0 assertion: Atomic energies must be provided; no training/model | train.extxyz/valid.extxyz/test.extxyz are not in current project inventory; no verified model |
| NB-EXP-04 | 81â€“89 | small 36-config REF-label dry-run | converted to REF_energy/REF_forces; same 28/4/4 and architecture; --E0s=average; dry_run | successful dry-run only; explicitly stopped before training | no local model/checkpoint located |
| NB-EXP-05 | 90â€“99 | small 36-config actual training | REF labels; CPU float32; r_max 4.5; 2 interactions; 16 channels; batch 4; lr .01; weight decay 5e-7; energy:force 1:100; max 5 epochs | successful 5 epochs (0â€“4); epoch 3 loaded/exported; test log metrics 579.1 meV/atom and 19.6 meV/A; notebook cell 92 reports per-config values | Colab paths `ni_mace_experiment_ref/*` appear in notebook; no matching local artifacts found |
| NB-EXP-06 | 103â€“107 | full MPtrj acquisition/conversion | download full MPtrj_2022.9_full.json; MD5 check; Decimal conversion; Ni_5000 extraction target 5000 | partial then continued: cell 106 KeyboardInterrupt; cell 107 completed alternate JSONL extraction; downstream cells use Ni_5000.jsonl | `data/Ni_5000.jsonl` and external full JSON present |
| NB-EXP-07 | 108â€“138 | Ni_5000 structural/label/domain audit | group by mp_id; force/energy/geometry statistics; duplicate and StructureMatcher checks; coarse bulk/slab classification | successful audit pipeline, but classification is heuristic in notebook and metadata limitations remain | `data/Ni_96_*`, `data/Ni_bulk_audit.csv` and related audit artifacts present |
| NB-EXP-08 | 139â€“147 | first full 96-config baseline split/training | write Ni_bulk_slab.extxyz; sklearn split source cell 139; cell 141 train 67/14/15, CPU float64, 32x0e, r_max 5, 2 interactions, batch 2, 50 epochs, E0 average | successful training; completed epochs 0â€“49; epoch-44 selected/exported; test 276.7 meV/atom, 80.1 meV/A | local `artifacts/checkpoints/Ni_bulk_slab_baseline_run-123_epoch-44.pt`, `.model`, log/results present |
| NB-EXP-09 | 149â€“150 | intermediate group split proposal | GroupShuffleSplit random_state 42 then 43; group mp_id; label rename; output 51/1/44 with train mp-23 included | successful split generation but not trained; superseded by explicit split | no separate intermediate split files retained; source/output is notebook evidence |
| NB-EXP-10 | 151â€“152 | final group-v2 split and training | explicit valid mp-23, test mp-1014111, remaining train; 53/7/36; MACE hidden 32x0e+32x1o+32x2e+32x3o, max_L 3, correlation 3, r_max 5, batch 2, 50 epochs, force weight 100, CPU float64 | successful training through epoch 49; epoch-1 loaded/exported/compiled; validation force metric degenerate; test 354.1 meV/atom and 572.6 meV/A | local group-v2 checkpoints/models/logs/results and training_v2 splits present |
| NB-EXP-11 | 156â€“174 | post-training audit/inference/visualization | dataset integrity/force distributions/geometry plots; baseline/group-v2 model loads; selected structures; Plotly force figures | successful post-training analysis and inference; cell 164 unexecuted; no new training | local audit artifacts and existing models/outputs; notebook-colab visualization files not fully mapped |

## Training-attempt inventory

| Training attempt | Cell | Status | Evidence |
|---|---:|---|---|
| Small raw-label run | 80 | **failed** | MACE reached data/settings validation then raised `AssertionError: Atomic energies must be provided`; no model result. |
| Small REF-label dry-run | 89 | **successful dry-run, not training** | Output explicitly says `DRY RUN mode enabled. Stopping now.` |
| Small REF-label 5-epoch run | 90 | **successful** | Epochs 0â€“4; selected epoch 3; exported `ni_mace_test_run-123.model` and compiled model according to captured output; test table 579.1 meV/atom, 19.6 meV/A. |
| 67/14/15 baseline | 141 | **successful** | Epochs 0â€“49; epoch-44 loaded/exported; test 276.7 meV/atom, 80.1 meV/A. |
| Final 53/7/36 group-v2 | 152 | **successful** | Epochs 0â€“49; epoch-1 loaded/exported/compiled; test 354.1 meV/atom, 572.6 meV/A. |

## Checkpoint-selection evidence

- Small REF run: captured cell-90 output says `Loading checkpoint ... epoch-3.pt`, then saves model and compiled model. The reason for epoch 3 is **not stated** in the notebook cell source/output beyond the training tool behavior.
- 67/14/15 baseline: cell-141 captured output says training completed at epoch 49, then `Loading checkpoint ... epoch-44.pt`; no explicit rationale is stated in the notebook source.
- Final group-v2: cell-154 output/log review and local log show training completed at epoch 49, then `Loading checkpoint ... epoch-1.pt`; no explicit rationale or early-stopping event is documented.


## Status counts

Using the 11 units above: **successful 7**, **failed 1**, **partial 2**, **not independently verified 1**. â€œSuccessfulâ€ includes successful setup, audit, split, training, or post-training workflows; it does not imply scientific validity. The small REF dry-run is successful as a dry-run, not as training. The counts are mutually assigned at workflow-unit level and are not counts of notebook cells.

