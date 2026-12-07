# Data and Model Provenance

## Dataset

**VERIFIED:** The working dataset is `data/Ni_bulk_slab.extxyz` with 96 configurations. The large original MPtrj JSON remains outside the project and was not unnecessarily copied.

**VERIFIED:** Final split files are under `data/training_v2/`:

- Train: 53 configurations, 171 atoms.
- Validation: 7 configurations, 7 atoms.
- Previously evaluated test: 36 configurations, 142 atoms.

## Group identities

- Training: `mp-1008728`, `mp-10257`, `mp-1094136`, `mp-1246134`.
- Validation: `mp-23`.
- Previously evaluated test: `mp-1014111`.

No cross-split `mp_id` or `config_id` overlap was found. Main-dataset and split labels matched exactly, with maximum force difference `0.000e+00 eV/Å`.

## Labels

- Energy: `atoms.info["REF_energy"]`, eV total energy.
- Forces: `atoms.arrays["REF_forces"]`, eV/Å, shape `(n_atoms, 3)`.
- All final labels were finite and present.

## Model

The documented model is `artifacts/Ni_bulk_slab_group_v2.model`, loaded on CPU with MACE-Torch 0.3.17. The architecture and hyperparameters are in `workflow/TRAINING_CONFIGURATION.md`.

## Scientific status

The test group is a held-out slab group for the historical baseline result, but it is now **previously evaluated** for future development. The validation group is not representative of slab force prediction. The model must not be described as broadly transferable or accurate for general Ni surfaces.
