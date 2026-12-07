# Existing Baseline Workflow Reconstruction

## Scope

This document reconstructs the historical `Ni_bulk_slab_group_v2_run-123` workflow. It is not an idealized replacement and does not execute the original notebook.

## Confirmed workflow

1. **Data source:** The notebook loaded `/content/MPtrj_dataset/Ni_bulk_slab.extxyz`, a 96-configuration Ni dataset derived during earlier MPtrj exploration.
2. **Exploration/filtering:** Earlier cells sampled MPtrj data, inspected structures, selected Ni, and classified configurations as bulk/slab. These cells include exploratory and interrupted work and are not the final training workflow.
3. **Reference labels:** The final split-generation cell copied calculator results into `REF_energy` and `REF_forces`, removed the old calculator, and wrote the `training_v2` EXTXYZ files.
4. **Group split:** `VALID_IDS = {"mp-23"}` and `TEST_IDS = {"mp-1014111"}`. All other groups went to training. The resulting counts were 53 train, 7 validation, and 36 test.
5. **Training:** The notebook invoked `mace_run_train` with `REF_energy` and `REF_forces`, CPU, float64, 50 epochs, and the group-v2 architecture/configuration documented in `TRAINING_CONFIGURATION.md`.
6. **Checkpoint behavior:** The log shows checkpoints being saved during training, older files being deleted, and training completing at epoch 49.
7. **Epoch-1 export:** After completion, the log explicitly loaded `Ni_bulk_slab_group_v2_run-123_epoch-1.pt`, evaluated that stage-one model, exported `Ni_bulk_slab_group_v2_run-123.model`, and compiled `Ni_bulk_slab_group_v2_compiled.model`.
8. **Evaluation:** MACE evaluated train, validation, and test sets. The final log reported test energy RMSE 354.1 meV/atom and force RMSE 572.6 meV/Å.
9. **Local demonstrator:** The separate local pipeline loads `artifacts/Ni_bulk_slab_group_v2.model` on CPU, evaluates the 36 test structures, writes metrics, and creates Plotly force-vector HTML.

## Exploratory versus baseline work

**VERIFIED:** The notebook contains earlier MPtrj exploration, a 36-configuration small experiment/dry-run sequence, and a baseline run using a different 67/14/15 split. These are not the current baseline.

**VERIFIED:** The current baseline is the group-v2 run using the explicit `mp_id` split above.

## Unresolved details

**UNVERIFIED:** The exact reason for selecting epoch 1 is not documented. No early-stopping event appears in the archived log. The validation force metric was zero at every epoch because validation was nearly force-free bulk Ni.

**UNVERIFIED:** The original Colab workflow does not establish permanent storage beyond the recovered artifact archive.
