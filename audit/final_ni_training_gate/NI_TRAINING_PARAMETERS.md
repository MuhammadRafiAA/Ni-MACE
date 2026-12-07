# Ni MACE training parameters

## Gate status

Training is **BLOCKED** because no independent slab validation group is established. These parameters are an audit-derived experimental specification only; no training was launched.

## Data-derived values

- Species: Ni only, atomic number 28.
- Energy key: `REF_energy`; force key: `REF_forces` in historical EXTXYZ.
- Historical training configurations: 53; validation: 7; comparison-only test: 36.
- Mean training neighbor count at 5.0 A: **2.2264**; suggested `avg_num_neighbors` for a future run: **2.226**, subject to MACE convention validation. Training neighbor-count distribution is in `NI_STRUCTURE_METRICS.csv`.
- Training atom-count distribution: `{4: 37, 2: 7, 1: 9}`.
- E0s: `average`/calculated from training data, as in historical configuration; numerical E0s are not hard-coded here.

## Baseline-preserving specification

MACE 0.3.17, CPU/GPU-compatible architecture: `r_max=5.0 A`, 8 radial basis functions, 5 cutoff basis functions, `max_L=3`, correlation 3, two interaction layers, hidden irreps `32x0e+32x1o+32x2e+32x3o`, batch size 2, Adam, learning rate 0.01, weight decay 5e-7, WeightedEnergyForcesLoss, energy/force weights 1/100, gradient clipping tolerance 10, 50 epoch maximum, float64, seed 123. Scheduler and patience are not verified in the historical configuration and remain UNKNOWN.

GPU/VRAM requirements were not tested because the gate is blocked; no Colab run was started.
