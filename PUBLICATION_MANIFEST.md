# Publication Manifest

Generated for publication of the complete local project to `https://github.com/MuhammadRafiAA/Ni-MACE`, branch `main`. Inventory excludes only the paths explicitly listed below. Sizes are local byte sizes at manifest generation time.

## Publication policy

- Include all project source, data, audit evidence, logs, checkpoints, models, evaluation outputs, demonstrators, and documentation.
- Store `*.pt` and `*.model` through Git LFS using `.gitattributes`. Their real contents must be verified after upload.
- Exclude only virtual environments, interpreter/test caches, temporary/editor/OS metadata, credentials/secrets, and Git metadata.

## Directory inventory

| Directory | Files | Bytes | Publication decision |
|---|---:|---:|---|
| `artifacts` | 14 | 144540114 | Include |
| `artifacts/checkpoints` | 4 | 75665290 | Include |
| `artifacts/logs` | 4 | 75036 | Include |
| `artifacts/results` | 4 | 1324151 | Include |
| `audit` | 49 | 1227695 | Include |
| `audit/final_ni_training_gate` | 8 | 150957 | Include |
| `audit/phase2b_structure_provenance` | 10 | 371478 | Include |
| `audit/phase4` | 5 | 21970 | Include |
| `audit/plots` | 10 | 550458 | Include |
| `audit/plots/test_error` | 7 | 310723 | Include |
| `data` | 9 | 290995 | Include |
| `data/training_v2` | 3 | 56923 | Include |
| `final_work` | 127 | 1959080833 | Include |
| `final_work/data` | 5 | 22000 | Include |
| `final_work/data_discovery` | 17 | 224882 | Include |
| `final_work/data_discovery/parallel_zip_shards` | 6 | 21293 | Include |
| `final_work/demonstrator` | 16 | 33884265 | Include |
| `final_work/demonstrator/rendered` | 8 | 19355531 | Include |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T` | 7 | 14524818 | Include |
| `final_work/documentation` | 5 | 14924 | Include |
| `final_work/evaluation` | 4 | 21606 | Include |
| `final_work/history` | 7 | 707197 | Include |
| `final_work/inventory` | 3 | 81995 | Include |
| `final_work/training` | 66 | 1924105132 | Include |
| `final_work/training/LOCAL_AUTO_20261207T` | 64 | 1924104227 | Include |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints` | 51 | 1855804353 | Include |
| `final_work/training/LOCAL_AUTO_20261207T/logs` | 2 | 71881 | Include |
| `final_work/training/LOCAL_AUTO_20261207T/results` | 2 | 607887 | Include |
| `final_work/training/NEW-GATE-20261207` | 1 | 246 | Include |
| `lfs` | 0 |  | Include |
| `lfs/objects` | 0 |  | Exclude: local Git LFS cache |
| `lfs/tmp` | 0 |  | Exclude: local Git LFS temporary storage |
| `outputs` | 11 | 14529871 | Include |
| `outputs/acceptance_test` | 4 | 4846213 | Include |
| `outputs/final_verification` | 4 | 4842651 | Include |
| `src` | 4 | 8445 | Include |
| `workflow` | 4 | 7143 | Include |
| **Project files (excluding approved exclusions)** | **234** | **2119773721** | **Include** |

## File inventory

| File | Bytes | Publication decision | Storage |
|---|---:|---|---|
| `PUBLICATION_MANIFEST.md` | 25449 | Include | Git |
| `.gitattributes` | 159 | Include | Git |
| `.gitignore` | 365 | Include | Git |
| `artifacts/checkpoints/Ni_bulk_slab_baseline_run-123.model` | 2207966 | Include | Git LFS |
| `artifacts/checkpoints/Ni_bulk_slab_baseline_run-123_epoch-44.pt` | 3326138 | Include | Git LFS |
| `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123.model` | 33689571 | Include | Git LFS |
| `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123_epoch-1.pt` | 36441615 | Include | Git LFS |
| `artifacts/logs/Ni_bulk_slab_baseline_run-123.log` | 15911 | Include | Git |
| `artifacts/logs/Ni_bulk_slab_baseline_run-123_debug.log` | 23735 | Include | Git |
| `artifacts/logs/Ni_bulk_slab_group_v2_run-123.log` | 14508 | Include | Git |
| `artifacts/logs/Ni_bulk_slab_group_v2_run-123_debug.log` | 20882 | Include | Git |
| `artifacts/Ni_bulk_slab_group_v2.model` | 33687859 | Include | Git LFS |
| `artifacts/Ni_bulk_slab_group_v2_compiled.model` | 33787778 | Include | Git LFS |
| `artifacts/results/Ni_bulk_slab_baseline_run-123_train.txt` | 163180 | Include | Git |
| `artifacts/results/Ni_bulk_slab_baseline_run-123_train_Default_stage_one.png` | 537817 | Include | Git |
| `artifacts/results/Ni_bulk_slab_group_v2_run-123_train.txt` | 131856 | Include | Git |
| `artifacts/results/Ni_bulk_slab_group_v2_run-123_train_Default_stage_one.png` | 491298 | Include | Git |
| `audit/CHECKPOINT_FILES.csv` | 1132 | Include | Git |
| `audit/CHECKPOINT_FORENSICS.md` | 3479 | Include | Git |
| `audit/CHECKPOINT_METRICS.csv` | 2923 | Include | Git |
| `audit/COMBINED_AUDIT_SUMMARY.md` | 2639 | Include | Git |
| `audit/DATASET_INTEGRITY.md` | 2452 | Include | Git |
| `audit/DATASET_STATISTICS.md` | 1888 | Include | Git |
| `audit/EXPERIMENT_DATA_TRACEABILITY.csv` | 1089 | Include | Git |
| `audit/EXPERIMENT_HISTORY.md` | 3262 | Include | Git |
| `audit/final_ni_training_gate/FINAL_NI_AUDIT_REPORT.md` | 2125 | Include | Git |
| `audit/final_ni_training_gate/NI_DUPLICATE_AND_LEAKAGE.csv` | 655 | Include | Git |
| `audit/final_ni_training_gate/NI_FILTERED_CATALOG.csv` | 94684 | Include | Git |
| `audit/final_ni_training_gate/NI_FINAL_SPLIT_SUMMARY.md` | 667 | Include | Git |
| `audit/final_ni_training_gate/NI_LABEL_METRICS.csv` | 18020 | Include | Git |
| `audit/final_ni_training_gate/NI_STRUCTURE_METRICS.csv` | 32300 | Include | Git |
| `audit/final_ni_training_gate/NI_TRAINING_PARAMETERS.md` | 1480 | Include | Git |
| `audit/final_ni_training_gate/TRAINING_GATE_DECISION.md` | 1026 | Include | Git |
| `audit/NI_TRAINING_READINESS_REVIEW_FOR_CHATGPT.md` | 17527 | Include | Git |
| `audit/phase2b_structure_provenance/CHATGPT_REVIEW_REPORT.md` | 3262 | Include | Git |
| `audit/phase2b_structure_provenance/CONFIGURATION_LINEAGE.csv` | 51351 | Include | Git |
| `audit/phase2b_structure_provenance/GROUP_INDEPENDENCE_RESULTS.csv` | 961 | Include | Git |
| `audit/phase2b_structure_provenance/HISTORICAL_LEAKAGE_CHECK.csv` | 63477 | Include | Git |
| `audit/phase2b_structure_provenance/JSON_ZIP_STRUCTURE_MATCHES.csv` | 33277 | Include | Git |
| `audit/phase2b_structure_provenance/LABEL_PROVENANCE_VALIDATION.md` | 2036 | Include | Git |
| `audit/phase2b_structure_provenance/PHASE2B_SUMMARY.md` | 645 | Include | Git |
| `audit/phase2b_structure_provenance/run_phase2b_audit.py` | 12822 | Include | Git |
| `audit/phase2b_structure_provenance/STRUCTURE_DUPLICATE_PAIRS.csv` | 202732 | Include | Git |
| `audit/phase2b_structure_provenance/STRUCTURE_IDENTITY_METHOD.md` | 915 | Include | Git |
| `audit/PHASE3_SUMMARY.md` | 3131 | Include | Git |
| `audit/phase4/ADDITIONAL_DATA_REQUIREMENTS.md` | 4818 | Include | Git |
| `audit/phase4/DATA_COVERAGE_ASSESSMENT.md` | 5431 | Include | Git |
| `audit/phase4/EXPERIMENTAL_PLAN.md` | 4543 | Include | Git |
| `audit/phase4/FUTURE_SPLIT_DESIGN.md` | 3873 | Include | Git |
| `audit/phase4/PHASE4_SUMMARY.md` | 3305 | Include | Git |
| `audit/plots/checkpoint_training_history.png` | 116318 | Include | Git |
| `audit/plots/dataset_distributions.png` | 84960 | Include | Git |
| `audit/plots/energy_vs_fmax.png` | 38457 | Include | Git |
| `audit/plots/test_error/angular_error_distribution.png` | 24582 | Include | Git |
| `audit/plots/test_error/dft_vs_mace_force_components.png` | 56432 | Include | Git |
| `audit/plots/test_error/dft_vs_mace_force_magnitudes.png` | 52022 | Include | Git |
| `audit/plots/test_error/energy_error_distribution.png` | 26349 | Include | Git |
| `audit/plots/test_error/error_vs_dft_fmax.png` | 32874 | Include | Git |
| `audit/plots/test_error/force_error_distribution.png` | 25788 | Include | Git |
| `audit/plots/test_error/per_configuration_force_rmse.png` | 92676 | Include | Git |
| `audit/run_combined_audit.py` | 22429 | Include | Git |
| `audit/run_phase3_audit.py` | 23199 | Include | Git |
| `audit/SPLIT_LEAKAGE_ANALYSIS.md` | 1355 | Include | Git |
| `audit/TEST_ATOM_FORCE_ERRORS.csv` | 31995 | Include | Git |
| `audit/TEST_ERROR_ANALYSIS.md` | 4068 | Include | Git |
| `audit/TEST_ERROR_METRICS.csv` | 10264 | Include | Git |
| `CHECKPOINT-SETUP-PAPERCLIP-LOKAL.md` | 4890 | Include | Git |
| `data/Ni_5000.jsonl` | 123100 | Include | Git |
| `data/Ni_96_audit.csv` | 21933 | Include | Git |
| `data/Ni_96_classified.csv` | 23547 | Include | Git |
| `data/Ni_audit.csv` | 7240 | Include | Git |
| `data/Ni_bulk_audit.csv` | 2097 | Include | Git |
| `data/Ni_bulk_slab.extxyz` | 56155 | Include | Git |
| `data/training_v2/Ni_test.extxyz` | 23867 | Include | Git |
| `data/training_v2/Ni_train.extxyz` | 30799 | Include | Git |
| `data/training_v2/Ni_valid.extxyz` | 2257 | Include | Git |
| `environment_audit_report.md` | 15451 | Include | Git |
| `environment_report.md` | 2193 | Include | Git |
| `environment_smoke_test.py` | 2510 | Include | Git |
| `FINAL_COMPLETION_CHECKLIST.md` | 2513 | Include | Git |
| `FINAL_INVENTORY.md` | 2150 | Include | Git |
| `FINAL_REPORT.md` | 3025 | Include | Git |
| `final_work/build_final_work.py` | 16392 | Include | Git |
| `final_work/data/DATASET_COMPLETE_AUDIT.md` | 851 | Include | Git |
| `final_work/data/GEOMETRY_SIMILARITY_REPORT.md` | 529 | Include | Git |
| `final_work/data/MP_GROUP_COVERAGE.csv` | 288 | Include | Git |
| `final_work/data/SPLIT_DESIGN.md` | 759 | Include | Git |
| `final_work/data/STRUCTURE_CATALOG.csv` | 19573 | Include | Git |
| `final_work/data_discovery/ARCHIVE_INVENTORY.csv` | 2528 | Include | Git |
| `final_work/data_discovery/DATA_DISCOVERY_FINAL_REPORT.md` | 2606 | Include | Git |
| `final_work/data_discovery/HISTORICAL_OVERLAP_REPORT.md` | 1506 | Include | Git |
| `final_work/data_discovery/LABEL_QUALITY_REPORT.md` | 948 | Include | Git |
| `final_work/data_discovery/NI_CANDIDATE_CATALOG.csv` | 136275 | Include | Git |
| `final_work/data_discovery/parallel_zip_progress.csv` | 1269 | Include | Git |
| `final_work/data_discovery/parallel_zip_shards/MACE_Ni_Training_Artifacts.json` | 1796 | Include | Git |
| `final_work/data_discovery/parallel_zip_shards/MPtrj_dataset-20261206T215404Z-1-002.json` | 770 | Include | Git |
| `final_work/data_discovery/parallel_zip_shards/MPtrj_dataset-20261206T215404Z-1-003.json` | 546 | Include | Git |
| `final_work/data_discovery/parallel_zip_shards/MPtrj_dataset-20261206T215404Z-1-004.json` | 651 | Include | Git |
| `final_work/data_discovery/parallel_zip_shards/MPtrj_dataset-20261206T215404Z-1-005.json` | 656 | Include | Git |
| `final_work/data_discovery/parallel_zip_shards/MPtrj_dataset-20261206T215404Z-1-006.json` | 16874 | Include | Git |
| `final_work/data_discovery/PROVENANCE_AND_GROUP_INDEPENDENCE.csv` | 49361 | Include | Git |
| `final_work/data_discovery/run_parallel_discovery.py` | 5485 | Include | Git |
| `final_work/data_discovery/SLAB_CLASSIFICATION_REPORT.md` | 1179 | Include | Git |
| `final_work/data_discovery/TRAINING_READINESS_GATE.md` | 1326 | Include | Git |
| `final_work/data_discovery/VALIDATION_DESIGN_OPTIONS.md` | 1106 | Include | Git |
| `final_work/demonstrator/generate_demonstrator.py` | 3916 | Include | Git |
| `final_work/demonstrator/rendered/all_evaluated_metrics.csv` | 10176 | Include | Git |
| `final_work/demonstrator/rendered/force_comparison_mp-1014111-0-13.html` | 4831512 | Include | Git |
| `final_work/demonstrator/rendered/force_comparison_mp-1014111-1-16.html` | 4831633 | Include | Git |
| `final_work/demonstrator/rendered/force_comparison_mp-1801178-0-0.html` | 4830705 | Include | Git |
| `final_work/demonstrator/rendered/force_comparison_mp-906274-0-0.html` | 4830458 | Include | Git |
| `final_work/demonstrator/rendered/index.html` | 19845 | Include | Git |
| `final_work/demonstrator/rendered/RUN_GUIDE.md` | 425 | Include | Git |
| `final_work/demonstrator/rendered/run_summary.json` | 777 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/all_evaluated_metrics.csv` | 10120 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/force_comparison_mp-1014111-0-13.html` | 4831515 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/force_comparison_mp-1014111-1-16.html` | 4831633 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/force_comparison_mp-906274-0-0.html` | 4830458 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/index.html` | 19771 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/RUN_GUIDE.md` | 425 | Include | Git |
| `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/run_summary.json` | 896 | Include | Git |
| `final_work/documentation/ARTIFACT_INDEX.md` | 3784 | Include | Git |
| `final_work/documentation/DEMONSTRATOR_USER_GUIDE.md` | 1717 | Include | Git |
| `final_work/documentation/MODEL_CARD.md` | 2068 | Include | Git |
| `final_work/documentation/PROJECT_FINAL_REPORT.md` | 4433 | Include | Git |
| `final_work/documentation/TRAINING_AND_REPRODUCIBILITY.md` | 2922 | Include | Git |
| `final_work/evaluation/BASELINE_VS_NEW_MODEL.md` | 718 | Include | Git |
| `final_work/evaluation/MODEL_METRICS.csv` | 10264 | Include | Git |
| `final_work/evaluation/PER_GROUP_METRICS.csv` | 360 | Include | Git |
| `final_work/evaluation/PER_STRUCTURE_METRICS.csv` | 10264 | Include | Git |
| `final_work/FINAL_COMPLETION_CHECKLIST.md` | 602 | Include | Git |
| `final_work/FINAL_REPORT.md` | 1268 | Include | Git |
| `final_work/history/COMPLETE_EXPERIMENT_CHRONOLOGY.md` | 1499 | Include | Git |
| `final_work/history/EXPERIMENT_LEDGER.csv` | 1014 | Include | Git |
| `final_work/history/MISSING_EXPERIMENTS_AND_EVIDENCE.md` | 2919 | Include | Git |
| `final_work/history/NOTEBOOK_AUDIT_SUMMARY.md` | 3574 | Include | Git |
| `final_work/history/NOTEBOOK_CELL_AUDIT.csv` | 690894 | Include | Git |
| `final_work/history/NOTEBOOK_EXPERIMENT_LEDGER.md` | 6817 | Include | Git |
| `final_work/history/UNRESOLVED_PROVENANCE.md` | 480 | Include | Git |
| `final_work/inventory/BASELINE_HASHES.csv` | 1925 | Include | Git |
| `final_work/inventory/COMPLETE_ARTIFACT_INVENTORY.csv` | 78995 | Include | Git |
| `final_work/inventory/EXPERIMENT_SOURCE_MAP.md` | 1075 | Include | Git |
| `final_work/REPRODUCIBILITY_GUIDE.md` | 570 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123.model` | 33689983 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-0.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-1.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-10.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-11.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-12.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-13.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-14.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-15.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-16.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-17.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-18.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-19.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-2.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-20.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-21.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-22.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-23.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-24.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-25.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-26.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-27.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-28.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-29.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-3.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-30.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-31.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-32.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-33.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-34.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-35.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-36.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-37.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-38.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-39.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-4.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-40.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-41.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-42.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-43.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-44.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-45.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-46.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-47.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-48.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-49.pt` | 36442340 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-5.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-6.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-7.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-8.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-9.pt` | 36442077 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/demonstrator.log` | 6308 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/FINAL_RESULTS.txt` | 862 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/historical_test_evaluation.extxyz` | 33042 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/historical_test_evaluation.log` | 5078 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/logs/Ni_local_auto_20261207T_run-123.log` | 20334 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/logs/Ni_local_auto_20261207T_run-123_debug.log` | 51547 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/Ni_local_auto_20261207T.model` | 33689039 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/Ni_local_auto_20261207T_compiled.model` | 33791700 | Include | Git LFS |
| `final_work/training/LOCAL_AUTO_20261207T/results/Ni_local_auto_20261207T_run-123_train.txt` | 133939 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/results/Ni_local_auto_20261207T_run-123_train_Default_stage_one.png` | 473948 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/RUN_MANIFEST.txt` | 491 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/smoke_test.log` | 36568 | Include | Git |
| `final_work/training/LOCAL_AUTO_20261207T/training.log` | 57018 | Include | Git |
| `final_work/training/NEW-GATE-20261207/README.md` | 246 | Include | Git |
| `final_work/training/TRAINING_DESIGN.md` | 659 | Include | Git |
| `MODEL_COMPATIBILITY.md` | 1224 | Include | Git |
| `outputs/acceptance_test/FINAL_ACCEPTANCE_REPORT.md` | 5172 | Include | Git |
| `outputs/acceptance_test/force_comparison_mp-1014111-0-13.html` | 4831467 | Include | Git |
| `outputs/acceptance_test/run_summary.json` | 458 | Include | Git |
| `outputs/acceptance_test/test_metrics.csv` | 9116 | Include | Git |
| `outputs/final_verification/force_comparison_mp-1014111-0-13.html` | 4831467 | Include | Git |
| `outputs/final_verification/run_summary.json` | 464 | Include | Git |
| `outputs/final_verification/test_metrics.csv` | 9116 | Include | Git |
| `outputs/final_verification/VERIFICATION_REPORT.md` | 1604 | Include | Git |
| `outputs/force_comparison_mp-1014111-0-13.html` | 4831467 | Include | Git |
| `outputs/run_summary.json` | 424 | Include | Git |
| `outputs/test_metrics.csv` | 9116 | Include | Git |
| `PROJECT_HANDOVER.md` | 1552 | Include | Git |
| `project1_technical_specification_and_implementation_plan.md` | 16352 | Include | Git |
| `README.md` | 5856 | Include | Git |
| `requirements.txt` | 2445 | Include | Git |
| `run_demonstrator.py` | 2491 | Include | Git |
| `src/data_loader.py` | 2318 | Include | Git |
| `src/force_metrics.py` | 2166 | Include | Git |
| `src/mace_inference.py` | 1482 | Include | Git |
| `src/visualization.py` | 2479 | Include | Git |
| `workflow/DATA_AND_MODEL_PROVENANCE.md` | 1433 | Include | Git |
| `workflow/EXECUTION_GUIDE.md` | 1413 | Include | Git |
| `workflow/TRAINING_CONFIGURATION.md` | 1639 | Include | Git |
| `workflow/WORKFLOW_RECONSTRUCTION.md` | 2658 | Include | Git |

## Explicit exclusions

| Path pattern | Reason |
|---|---|
| `.venv/` | Local Python environment; re-creatable and contains third-party packages. |
| `**/__pycache__/` | Python bytecode cache. |
| `.pytest_cache/` | Test cache. |
| `.ipynb_checkpoints/` | Re-creatable notebook cache. |
| `.DS_Store`, `Thumbs.db`, `*.tmp`, `*.temp` | OS/editor/temporary metadata. |
| `.env`, `.env.*`, `*.pem`, `*.key`, `*credentials*`, `*secret*` | Credentials or private secrets; never publish. |
| `.git/` | Git internal metadata, not project content. |
| `lfs/` | Local Git LFS object cache, not project content; real LFS objects are uploaded by Git LFS. |

## Large artifact summary

- LFS files: **59**; total local size: **2066426019 bytes**.
- Included checkpoint set: all epoch checkpoints retained by `LOCAL_AUTO_20261207T`, including epoch 49, plus exported and compiled model artifacts.
- GitHub/Git LFS quota and upload acceptance are not guaranteed by local configuration; post-push verification is required.

## Publication limitations

- The repository is public and currently has no selected license.
- Scientific limitations are documented in `README.md` and `final_work/documentation/`.
- If GitHub rejects any LFS object or quota is insufficient, the publication is incomplete and the exact files must be reported rather than represented as available.
