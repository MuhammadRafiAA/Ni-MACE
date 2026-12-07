# Phase 4 — Staged Experimental Plan

This is a design plan only. No training, inference, split modification, or model optimization was performed.

## Stage 1 — Data acquisition and screening

1. Locate additional existing Ni slab data before commissioning new calculations.
2. Verify source/group/trajectory lineage and DFT label provenance.
3. Record composition, atom count, cell, periodicity, domain, relaxation status, and units.
4. Screen missing/non-finite labels, duplicate identifiers, duplicate geometries, and near-duplicate geometries.
5. Quantify energy, force, and geometry distributions before assigning splits.

**GO:** Every candidate record has traceable provenance, consistent labels, and verified units.

**NO-GO:** Any candidate group has ambiguous lineage or labels that cannot be reconciled without altering the source data.

## Stage 2 — Dataset curation and provenance

1. Preserve source files read-only.
2. Create manifests containing file checksums, configuration IDs, group IDs, and label-key mappings.
3. Document whether each configuration is relaxed, perturbed, or a trajectory frame.
4. Keep the previously evaluated `mp-1014111` group flagged as historical evaluation data.

**GO:** The manifest can reproduce the exact candidate set and explain every exclusion.

## Stage 3 — Group-aware split construction

1. Assign complete groups or correlated trajectories to train, validation, or final test.
2. Ensure slab configurations with nonzero forces occur in validation and final test.
3. Check group overlap, configuration overlap, geometry near-duplicates, force bins, and atom-count balance.
4. Freeze the final test manifest before any model-selection work.

**GO:** At least one independent slab group is available for validation and at least two for final testing, subject to data availability.

**NO-GO:** Validation remains bulk-only or near-zero-force dominated, or test groups are used during selection.

## Stage 4 — Baseline reproduction

1. Reproduce the existing baseline only as a documented reference, without overwriting its artifacts.
2. Record exact model path, checkpoint path, package versions, seed, split manifest, and command.
3. Preserve every exported model and retained checkpoint under unique names.

This stage is a reproducibility check, not permission to retrain during Phase 4.

## Stage 5 — Model-selection criteria

Predeclare:

- component force RMSE and MAE;
- per-configuration force RMSE;
- vector-error RMSE and MAE;
- force-magnitude RMSE and MAE;
- direction error above a declared DFT-force threshold;
- energy MAE/RMSE per atom and signed bias;
- group-wise, not only pooled, results.

**RECOMMENDATION:** Select checkpoints using representative slab validation metrics, with bulk metrics as a secondary preservation check. Do not use the current zero-force validation result as the primary criterion.

**GO/NO-GO principle:** A model is not promoted merely because one pooled metric improves. Promotion requires no unacceptable degradation in the predeclared slab groups and no unexplained systematic energy bias.

No arbitrary numerical performance threshold is proposed here because the current dataset is too small and heterogeneous to justify one scientifically.

## Stage 6 — Evaluation and error analysis

1. Evaluate the frozen final test groups exactly once for formal reporting.
2. Report pooled and group-wise metrics with configuration counts and atom counts.
3. Analyze errors by force regime, atom count, geometry family, relaxation status, and group.
4. Identify worst configurations and inspect provenance before interpreting them as model failures.

The previous `mp-1014111` analysis remains a historical benchmark, not a future untouched-test claim.

## Stage 7 — Reproducibility and artifact preservation

Preserve:

- source and curated-data checksums;
- split manifests;
- environment report;
- exact commands and seeds;
- complete training logs;
- all retained checkpoints and exported models;
- checkpoint-selection metrics;
- evaluation tables and plots;
- a machine-readable traceability matrix.

**GO:** A second operator can identify the exact data, code, model, checkpoint, and metric definitions used for every result.

## Approval gates

User approval is required before:

1. acquiring or calculating additional DFT data;
2. designating any new groups as validation or final test;
3. treating the previous test group as development data;
4. starting a new training run;
5. changing label conventions or split manifests.
