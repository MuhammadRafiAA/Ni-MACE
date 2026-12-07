# MACE Ni Project Handover

## Recovered baseline

- Original notebook: `C:\Users\Asus\Downloads\Project_akhir_Komp_Mat.ipynb`
- Notebook preserved unchanged; it has 187 cells, including 186 code cells.
- Artifact archive preserved at `C:\Users\Asus\Downloads\MACE_Ni_Training_Artifacts.zip`.
- Archive extracted to `artifacts/` after integrity and size verification.
- Main dataset JSON is preserved in Downloads and is not copied into this project.
- Final working EXTXYZ splits are in `data/training_v2/`.
- Combined 96-configuration EXTXYZ is `data/Ni_bulk_slab.extxyz`.

## Model

The recovered main model and compiled model both load successfully in the local
CPU environment (`Python 3.12.10`, `torch 2.14.1+cpu`, `mace-torch 0.3.17`).
They produced finite energy and `(n_atoms, 3)` force arrays on a synthetic Ni2
structure and an actual Ni configuration. The model was not retrained.

## Final workflow

The reproducible local workflow is implemented in `src/` and `run_demonstrator.py`:

```powershell
.\.venv\Scripts\Activate.ps1
python .\run_demonstrator.py
```

Outputs include per-configuration metrics in `outputs/test_metrics.csv` and an
interactive Plotly HTML force comparison in `outputs/`.

## Scientific limitation

The final validation split is all monatomic bulk Ni with nearly zero forces,
while the test split is slab Ni2/Ni4 from another material group. Validation
metrics therefore do not establish slab force generalization. The original split
has been preserved and no retraining or silent split change has been performed.
