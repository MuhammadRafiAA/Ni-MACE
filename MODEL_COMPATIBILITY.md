# MACE Model Compatibility

## Status

**PASS** — the recovered main and compiled models were loaded and tested on CPU.

The repeatable smoke test remains available:

```powershell
.\.venv\Scripts\Activate.ps1
python .\environment_smoke_test.py --model "C:\path\to\Ni_bulk_slab_group_v2.model"
```

The test will load the model on CPU, evaluate a small two-atom Ni structure,
and verify finite energy and `(n_atoms, 3)` finite force output. It will not
retrain, modify, or overwrite the model.

## Prepared local stack

- Python 3.12.10
- PyTorch 2.14.1+cpu
- MACE-Torch 0.3.17
- ASE 3.30.0

## Results

Both models passed the following checks:

- Load with `MACECalculator` on CPU.
- Synthetic `Ni2` inference.
- Real configuration `mp-1014111-0-13` inference.
- Finite predicted energy.
- Finite force array with shape `(n_atoms, 3)`.

Observed non-fatal warnings include TorchScript deprecation warnings,
`TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD`, automatic float64 selection, and unavailable
cuequivariance acceleration. No model-loading or inference error occurred.

The three recovered model hashes match the hashes recorded during the notebook
audit, including `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123.model`.
