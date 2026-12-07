# Reproducibility guide

Environment: `.venv`, Python 3.12, PyTorch CPU, MACE 0.3.17, ASE 3.30.0. No CUDA is used.

Regenerate the final audit records:
```powershell
.\.venv\Scripts\python.exe final_work\build_final_work.py
```
Generate the demonstrator:
```powershell
.\.venv\Scripts\python.exe final_work\demonstrator\generate_demonstrator.py --data-dir data --model artifacts\Ni_bulk_slab_group_v2.model --output-dir final_work\demonstrator\rendered
```

The historical test is comparison-only. Do not use it for checkpoint or hyperparameter selection.
