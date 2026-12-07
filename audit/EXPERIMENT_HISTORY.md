# Experiment History

**Status:** chronology reconstructed from notebook source/output and archived logs; no notebook execution

## Notebook

**VERIFIED:** Notebook `C:\Users\Asus\Downloads\Project_akhir_Komp_Mat.ipynb` exists: 187 cells, 186 code cells, 185 executed code cells; Cell 163 is unexecuted in the audited copy.
**VERIFIED:** Execution counts are not a reliable chronological ordering; source groups and log timestamps were used.

## Chronology

### 1. Dataset exploration
**VERIFIED:** Cells 1–62, executions 1–71
**VERIFIED:** EXPLORATORY
MPtrj metadata, 1 MB/20 MB samples, Ni filtering and geometry exploration; not a training run. Cell 105 was interrupted. Dataset version: samples/partial JSON; exact full input for each exploration is not always recorded.

### 2. Small Ni MACE experiment
**VERIFIED:** Cells 63–99, executions 71–100
**VERIFIED:** EXPLORATORY / INCOMPLETE
36-configuration subset, random split 28/4/4, then label/key corrections. Cells 79 and 88 are dry runs; Cell 89 is a training attempt whose complete final result is not present in the archived artifact set.

### 3. Baseline training
**VERIFIED:** Cell 140, execution 155; log timestamp 19:11
**VERIFIED:** BASELINE
Input root splits: 67 train, 14 validation, 15 test. Domain-stratified configuration split from Cell 138; mp_id grouping was not specified. Architecture 32x0e, r_max=5, 2 interactions, correlation=3, batch 2, lr .01, float64, CPU, E0s average, weighted loss 1:100. 50 epochs; epoch-44 checkpoint selected.

### 4. Final group-v2 training
**VERIFIED:** Cell 151, execution 169; log timestamp 20:14
**VERIFIED:** FINAL TRAINING RUN
Explicit split from Cell 150: validation mp-23 (7), test mp-1014111 (36), train remaining groups (53). Architecture and optimizer are verified by debug log. 50 epochs completed, but epoch-1 checkpoint selected for export/evaluation.

### 5. Current local demonstrator
**VERIFIED:** run_demonstrator.py; outputs/run_summary.json
**VERIFIED:** CURRENT DEMONSTRATOR
No training. Loads artifacts/Ni_bulk_slab_group_v2.model, evaluates the final training_v2 test split (36), writes test_metrics.csv and Plotly HTML.

## Final group-v2 configuration

| Parameter | Verified value | Source |
|---|---|---|
| MACE/device/dtype | MACE / CPU / float64 | group-v2 debug log line 5 |
| r_max/radial basis | 5.0 / bessel | debug log line 5; main log 33–38 |
| radial/cutoff basis | 8 / 5 | main log 35 |
| max_L/correlation/interactions | 3 / 3 / 2 | main log 33–35 |
| hidden irreps | 32x0e+32x1o+32x2e+32x3o | main log 33, 38 |
| batch/lr/weights | 2 / 0.01 / energy 1, forces 100 | main log 42–45 |
| seed | 123 | debug log line 5 |
| checkpoint selected | epoch-1.pt | main log 111–112 |
| exported models | group_v2.model and compiled.model | main log 113–115 |

## Metrics

**VERIFIED:** Final group-v2 log reports train 525.3 meV/atom and 296.3 meV/Å; validation 190.3 meV/atom and approximately 0 force RMSE; test 354.1 meV/atom and 572.6 meV/Å; relative test force RMSE 170.10%.
**VERIFIED:** Local demonstrator independently evaluates 36 test structures and reproduces mean component force RMSE 0.540802 eV/Å and mean energy error -337.158889 meV/atom.
