# Ni MACE Project Final Report

## Executive summary

Run `LOCAL_AUTO_20261207T` completed successfully on local CPU hardware using MACE 0.3.17. The run used 53 historical Ni training configurations and 7 historical bulk validation configurations. The 36-configuration historical slab test was excluded from training and checkpoint selection, then evaluated once after the final epoch as comparison-only.

The new model improved test energy RMSE from **354.1** to **159.76 meV/atom**, while force RMSE was essentially unchanged/slightly worse: **572.6** to **573.37 meV/A**. These results do not establish independent slab generalization because validation is bulk and nearly force-free and the historical test is one previously evaluated slab group.

## Objective and method

The project trains an elemental-Ni MACE interatomic model on reference energies and forces. The final limited experiment used the existing group-aware historical split, baseline architecture, CPU float64 execution, and a final-epoch checkpoint policy. No new split was created and historical artifacts were preserved.

## Dataset and filtering

- Train: `data/training_v2/Ni_train.extxyz`, 53 configurations.
- Diagnostic validation: `data/training_v2/Ni_valid.extxyz`, 7 configurations.
- Comparison-only test: `data/training_v2/Ni_test.extxyz`, 36 configurations.
- All 96 historical configurations are elemental Ni (atomic number 28).
- Labels: `REF_energy` and `REF_forces`; historical labels were finite with force shape `(n_atoms, 3)`.
- Historical composition: train 39 slab/14 bulk; validation 0 slab/7 bulk; test 36 slab/0 bulk.
- Discovery candidates were not added because provenance did not establish an independent group.

## Model architecture and configuration

- MACE 0.3.17, model `MACE`.
- `r_max=5.0 A`.
- 8 radial basis functions; 5 cutoff basis functions.
- `max_ell=3`, `max_L=3`, correlation 3, two interaction layers.
- Hidden irreps: `32x0e+32x1o+32x2e+32x3o`.
- Batch size 2; Adam; learning rate 0.01; weight decay `5e-7`.
- Weighted energy/forces loss; weights 1/100; gradient clipping 10.
- E0s: `average`, calculated from training data.
- `avg_num_neighbors=2.2264150943`, derived from the training geometry audit.
- Exponential learning-rate scheduler with gamma `0.9993` was used so the diagnostic validation set was not used for plateau-based checkpoint selection.
- 50 epochs, seed 123, float64.
- Final checkpoint policy: epoch 49; historical test was not used for selection.

## Hardware and execution

- CPU selected automatically because local PyTorch was `2.14.1+cpu` and CUDA was unavailable.
- Python 3.12.10, Windows 11, 4 logical CPUs, approximately 8 GB physical RAM.
- GPU/VRAM was not available and no Colab run was performed.
- Smoke test succeeded after supplying `--E0s average`.
- Full training exit code: 0.

## Results

| Dataset | Energy RMSE | Force RMSE | Interpretation |
|---|---:|---:|---|
| Train | 280.4 meV/atom | 68.2 meV/A | Fit diagnostic |
| Validation | 518.1 meV/atom | approximately 0 | Bulk, near-zero-force diagnostic; not representative for slab forces |
| Historical test | 159.76 meV/atom | 573.37 meV/A | One-time comparison-only evaluation |
| Historical baseline test | 354.1 meV/atom | 572.6 meV/A | Prior group-v2 result |

Relative to baseline, test energy RMSE improved by 54.88%; force RMSE changed by +0.13% (slightly worse). The energy improvement should not be interpreted as broad surface transferability.

## Interpretation and limitations

The run is technically complete and reproducible. The test energy result is better than the archived baseline, but the force result is not improved. The validation force metric is degenerate because the seven validation structures are monatomic bulk Ni with nearly zero forces. The historical test is a single previously evaluated slab group and cannot support an untouched generalization claim.

Discovery and provenance audits found no slab group demonstrably independent of all historical material groups. Therefore this model is suitable for controlled experimentation and comparison with the archived baseline, not for claiming independently validated general Ni slab accuracy.

## Conclusion

`LOCAL_AUTO_20261207T` is a completed limited MACE experiment. The final model and checkpoint are preserved in a new run directory. Scientific claims must remain limited to the stated split and comparison-only test evaluation.
