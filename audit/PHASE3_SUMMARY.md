# Phase 3 Summary

## Conclusions

- **VERIFIED:** The archived log explicitly selected `Ni_bulk_slab_group_v2_run-123_epoch-1.pt` after training completed at epoch 49, then exported `Ni_bulk_slab_group_v2.model` and compiled it. The operational provenance is established by the log.
- **UNVERIFIED:** The reason epoch 1 was selected is not conclusively established. No early-stopping event is logged. The validation force metric was 0.00 meV/Å at every epoch because the validation set contains effectively zero-force bulk structures. An automated selection rule versus a manual/export choice cannot be distinguished from the available evidence.

## Held-out slab test performance

- **CALCULATED:** The baseline was evaluated on all 36 configurations from the single held-out slab group `mp-1014111` (142 atoms).
- **CALCULATED:** Mean component force RMSE per configuration: 0.540802 eV/Å; the worst configuration was `mp-1097879-1-0` at 1.483478 eV/Å.
- **CALCULATED:** Full aggregate metrics and per-atom errors are in `TEST_ERROR_ANALYSIS.md`, `TEST_ERROR_METRICS.csv`, and `TEST_ATOM_FORCE_ERRORS.csv`.

## Failure patterns

- **INTERPRETATION:** The per-configuration and force-regime plots should be used to identify high-force and geometry-specific failures. The worst case is reported with its metadata in the detailed report; high DFT Fmax alone is not assumed to cause the error without correlation evidence.
- **VERIFIED:** No within-test duplicate geometries were found by the prior audit fingerprint screen, so duplicate-aware test metrics equal the original metrics.

## Scientific claims

- **CAN CLAIM:** This exact exported baseline produces the reported finite predictions and quantitative errors on this specific 36-configuration, one-group slab test set.
- **CANNOT CLAIM:** Broad Ni transferability, representative slab generalization across materials/groups, or optimal checkpoint selection. The validation set is not representative, and the test contains only one held-out group.

## Required improvements before retraining

- **RECOMMENDATION:** Establish a group-held-out validation design containing representative slab configurations and document checkpoint selection independently of the final test group.
- **RECOMMENDATION:** Resolve trajectory/source lineage and document the repeated within-training/validation geometry fingerprints.
- **RECOMMENDATION:** Preserve checkpoint provenance and selection metrics for every exported model.

## Minimum defensible next experiment

- **RECOMMENDATION:** Before changing architecture or hyperparameters, perform a no-retraining checkpoint comparison only if the required checkpoints become available, using a representative validation design and the untouched test group. If those checkpoints are unavailable, the minimum defensible new training experiment is a pre-registered group-held-out baseline with explicit checkpoint policy, complete epoch artifacts, and no use of the current test group for selection.

No model, dataset, split, notebook, demonstrator script, or existing output was modified by this phase.
