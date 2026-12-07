# Local Environment Report — MACE Ni Project

## Environment decision

- Selected Python: **3.12.10**
- Reason: Python 3.15 is too new for reliable PyTorch/MACE wheel compatibility; Python 3.12 has compatible Windows wheels.
- Virtual environment: `C:\Users\Asus\Documents\Default Project\.venv`
- Installation scope: isolated virtual environment only; global Python installations were not modified.
- Compute target: CPU-only. No NVIDIA GPU or `nvidia-smi` was detected.

## Machine

- OS: Windows 11 Home Single Language, build 26300, 64-bit
- CPU: Intel(R) Core(TM) i3-1005G1 CPU @ 1.20GHz
- CPU: 2 physical cores, 4 logical processors
- Free disk: C: approximately 85.72 GB; D: approximately 706.27 GB
- Git: 2.56.0.windows.4
- `cl`, `nmake`, and `cmake` were not available on PATH. The Visual Studio directory exists, but compiler availability was not confirmed.

## Python and packages

| Package | Version |
|---|---:|
| Python | 3.12.10 |
| PyTorch | 2.14.1+cpu |
| MACE-Torch | 0.3.17 |
| ASE | 3.30.0 |
| NumPy | 2.5.5 |
| SciPy | 1.18.1 |
| pandas | 3.1.2 |
| matplotlib | 3.11.2 |
| Plotly | 7.2.0 |
| JupyterLab | 4.6.7 |
| IPykernel | 7.4.0 |
| tqdm | 4.70.1 |
| PyYAML | 6.0.4 |
| packaging | 26.4 |

The complete pinned environment is in `requirements.txt`.

## Verification

- Required imports: **PASS**
- `torch.cuda.is_available()`: **False**
- ASE Ni2 construction/manipulation: **PASS**
- `pip check`: **PASS — No broken requirements found**
- Jupyter kernel: **installed** as `Python (MACE Ni Local)` with kernel name `mace-ni-local`
- MACE model inference: **PENDING**; no trained model artifact was found in the local project, Downloads, or Documents search locations.

## Dataset handling

The approximately 11 GB dataset was not downloaded, moved, deleted, or read. No dataset files were modified.

## Activation

```powershell
Set-Location "C:\Users\Asus\Documents\Default Project"
.\.venv\Scripts\Activate.ps1
```

To run the repeatable smoke test:

```powershell
python .\environment_smoke_test.py
```

To test a model once its local path is available:

```powershell
python .\environment_smoke_test.py --model "C:\path\to\Ni_bulk_slab_group_v2.model"
```
