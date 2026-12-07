# Artifact Index

## Final documentation

- `final_work/documentation/PROJECT_FINAL_REPORT.md` — project scope, methods, results, interpretation, limitations.
- `final_work/documentation/TRAINING_AND_REPRODUCIBILITY.md` — environment, actual commands, parameters, and rerun instructions.
- `final_work/documentation/DEMONSTRATOR_USER_GUIDE.md` — demonstrator access and usage.
- `final_work/documentation/MODEL_CARD.md` — model identity, intended use, metrics, and caveats.
- `final_work/documentation/ARTIFACT_INDEX.md` — this index.

## New training run

- `final_work/training/LOCAL_AUTO_20261207T/FINAL_RESULTS.txt`
- `final_work/training/LOCAL_AUTO_20261207T/RUN_MANIFEST.txt`
- `final_work/training/LOCAL_AUTO_20261207T/training.log`
- `final_work/training/LOCAL_AUTO_20261207T/logs/Ni_local_auto_20261207T_run-123.log`
- `final_work/training/LOCAL_AUTO_20261207T/logs/Ni_local_auto_20261207T_run-123_debug.log`
- `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-49.pt` — final checkpoint.
- `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123.model` — exported final model.
- `final_work/training/LOCAL_AUTO_20261207T/Ni_local_auto_20261207T_compiled.model` — compiled artifact.
- `final_work/training/LOCAL_AUTO_20261207T/Ni_local_auto_20261207T.model` — run-root exported model.
- `final_work/training/LOCAL_AUTO_20261207T/historical_test_evaluation.extxyz` — one-time comparison output.
- `final_work/training/LOCAL_AUTO_20261207T/FINAL_RESULTS.txt` — final metrics and selection policy.

All epoch checkpoints 0–49 were retained in the run checkpoint directory.

## Data

- `data/Ni_bulk_slab.extxyz` — combined historical Ni dataset.
- `data/training_v2/Ni_train.extxyz` — 53 train configurations.
- `data/training_v2/Ni_valid.extxyz` — 7 diagnostic validation configurations.
- `data/training_v2/Ni_test.extxyz` — 36 historical comparison-only test configurations.
- `audit/final_ni_training_gate/` — final filtering and gate outputs.
- `audit/phase2b_structure_provenance/` — identity, duplicate, and provenance outputs.
- `final_work/data_discovery/` — archive inventory and discovery catalogs.

## Demonstrator

- `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/index.html`
- `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/all_evaluated_metrics.csv`
- `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/run_summary.json`
- `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/force_comparison_*.html`
- `final_work/demonstrator/generate_demonstrator.py`

## Historical and provenance documentation

- `workflow/WORKFLOW_RECONSTRUCTION.md`
- `workflow/TRAINING_CONFIGURATION.md`
- `workflow/DATA_AND_MODEL_PROVENANCE.md`
- `audit/NI_TRAINING_READINESS_REVIEW_FOR_CHATGPT.md`
- `audit/final_ni_training_gate/FINAL_NI_AUDIT_REPORT.md`
- `audit/final_ni_training_gate/TRAINING_GATE_DECISION.md`
- `final_work/history/NOTEBOOK_EXPERIMENT_LEDGER.md`
- `final_work/history/NOTEBOOK_AUDIT_SUMMARY.md`
- `final_work/history/MISSING_EXPERIMENTS_AND_EVIDENCE.md`
- `final_work/history/COMPLETE_EXPERIMENT_CHRONOLOGY.md`
- `audit/EXPERIMENT_HISTORY.md`
- `audit/phase4/PHASE4_SUMMARY.md`
- `audit/phase4/DATA_COVERAGE_ASSESSMENT.md`

Historical manual, pre-OpenCode, and OpenCode experiments remain preserved and are referenced rather than replaced.

## Known incomplete information

- GPU/VRAM compatibility and performance: UNKNOWN; no local CUDA GPU was available.
- Complete raw calculator/unit certificate: UNKNOWN/PARTIAL.
- Independent slab validation/generalization: NOT ESTABLISHED.
- Scheduler/patience of the archived historical baseline: not fully documented; this run records its own scheduler in the reproducibility document.
