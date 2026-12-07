# Combined Audit Summary

## Executive result

**VERIFIED:** The current scientific baseline is `Ni_bulk_slab_group_v2_run-123`, trained on the final `training_v2` split: 53 train, 7 validation, 36 test configurations. The current local demonstrator loads the corresponding recovered `Ni_bulk_slab_group_v2.model` and evaluates the same 36-configuration test split.

**VERIFIED:** Model loading and CPU inference passed. The model hash matches the notebook audit. The demonstrator produced finite predictions, 36 metric rows, and an interactive HTML visualization.

## Answers to required questions

1. **Experiments performed:** exploratory MPtrj/36-configuration work; incomplete/dry-run small MACE attempts; a 67/14/15 domain-stratified baseline; the final group-v2 53/7/36 training run; and the current inference-only demonstrator.
2. **Current baseline:** `Ni_bulk_slab_group_v2_run-123`.
3. **Dataset/split:** `Ni_bulk_slab.extxyz` descendants in `data/training_v2/`; validation `mp-23`, test `mp-1014111`, train all remaining groups.
4. **Correct exported model:** **VERIFIED yes** for the demonstrator. The main model hash matches the audited model and inference passes. The group-v2 log says the exported model was evaluated from epoch 1, not the final epoch.
5. **Labels/splits:** **CALCULATED consistent** across all 96 IDs, metadata, and energies; no missing/non-finite labels in final splits.
6. **Group leakage:** **VERIFIED none by mp_id or config_id** across final splits. Trajectory-level correlation beyond available metadata is unverified.
7. **Validation representativeness:** **VERIFIED no**. It is monatomic bulk Ni with nearly zero forces, unlike slab test data.
8. **Most serious problems:** misleading validation signal; epoch-1 checkpoint selection after 50 epochs; multiple historical datasets/splits and label conventions; baseline and final runs are easy to conflate; no proof of permanent storage in the original Colab workflow.
9. **Missing information:** exact trajectory lineage beyond mp_id, rationale for epoch-1 selection, complete result for the small exploratory training attempt, and a scientifically justified slab validation design.
10. **Before model-error analysis/retraining:** preserve this audit baseline; decide and document a representative group-held-out validation design; audit trajectory lineage; compare checkpoint-selection policy; then analyze errors stratified by domain, force range, geometry, and group.

## Stop condition

No model-error investigation, retraining, split modification, label modification, or artifact overwrite was performed in this audit.
