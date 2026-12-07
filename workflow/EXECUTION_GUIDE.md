# Execution Guide

## Environment

```powershell
Set-Location "C:\Users\Asus\Documents\Default Project"
.\.venv\Scripts\Activate.ps1
python --version
pip check
```

The project uses the existing isolated `.venv`; global Python is not required.

## Run the demonstrator without overwriting historical outputs

```powershell
python .\run_demonstrator.py `
  --data-dir data `
  --model artifacts/Ni_bulk_slab_group_v2.model `
  --output-dir outputs/final_verification
```

This performs CPU inference only. It does not train, fine-tune, or modify the model. It evaluates the 36 structures in `data/training_v2/Ni_test.extxyz`, writes a CSV and JSON summary, and creates an interactive Plotly HTML visualization.

## Existing default command

```powershell
python .\run_demonstrator.py
```

The default command writes to `outputs/`; use `outputs/final_verification` to preserve historical outputs.

## Expected verification outputs

- `test_metrics.csv`
- `run_summary.json`
- `force_comparison_<config_id>.html`

The HTML visualization distinguishes DFT vectors in red and MACE vectors in blue. Vector scaling affects display only and does not alter reported metrics.

## Scientific caution

The validation set is bulk-only and nearly force-free. The historical test is one slab group and has already been evaluated. Results are a bounded baseline demonstration, not evidence of broad Ni potential transferability.
