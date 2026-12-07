# Model Card: Ni Local Auto MACE

## Model identity

- Run: `LOCAL_AUTO_20261207T`
- MACE version: 0.3.17
- Architecture: MACE
- Dtype: float64
- Device used for training: CPU
- Final epoch: 49 of 50 epochs

## Architecture

`r_max=5.0 A`; 8 radial basis functions; 5 cutoff basis functions; `max_ell=3`; `max_L=3`; correlation 3; two interaction layers; hidden irreps `32x0e+32x1o+32x2e+32x3o`; average neighbor parameter 2.2264150943; E0s average from training data.

## Intended use

Controlled experiments and inference on elemental Ni structures similar to the historical training distribution. It may be used for baseline comparison, software demonstration, and force/energy inference with appropriate scientific caution.

## Training data

53 train configurations from `data/training_v2/Ni_train.extxyz`, with `REF_energy` and `REF_forces`. The diagnostic validation set has 7 bulk configurations. The 36 historical test configurations were not supplied during training and were evaluated once after finalization.

## Metrics

- Train: 280.4 meV/atom energy RMSE; 68.2 meV/A force RMSE.
- Diagnostic validation: 518.1 meV/atom energy RMSE; force metric approximately zero and degenerate.
- Historical test comparison: 159.76 meV/atom energy RMSE; 573.37 meV/A force RMSE.
- Archived baseline test: 354.1 meV/atom energy RMSE; 572.6 meV/A force RMSE.

The new model improves test energy RMSE but does not improve force RMSE.

## Limitations and caveats

The validation set is monatomic bulk Ni with nearly zero forces and is not representative of slab-force prediction. The historical test is a previously evaluated slab group, not an untouched test for model development. Provenance audits did not establish an independent slab validation group. Broad transferability, independent slab generalization, and production accuracy are **not established**.

Units follow the project MPtrj/ASE convention; raw calculator provenance is not fully self-describing. GPU performance was not tested. This model card does not authorize use outside the documented domain.
