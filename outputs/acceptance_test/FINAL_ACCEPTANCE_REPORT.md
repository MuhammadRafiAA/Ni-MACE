# Final Acceptance Report

## Overall verdict

**ACCEPTED WITH LIMITATIONS — demonstrator works, but noncritical verification gaps remain.**

The project passes the critical acceptance requirements for documentation, CPU inference, 36-configuration processing, finite predictions, reproducible metrics, visualization generation, and artifact preservation checks. Browser-level interaction was not tested because no browser was opened. Historical output byte identity was not independently verifiable because earlier hashes for those outputs were not recorded.

## TEST 1 — File and documentation existence

**Status: PASS**

All required files existed and were readable using PowerShell `Get-Item` and `[IO.File]::ReadAllText`.

| File | Size (bytes) | Result |
|---|---:|---|
| `README.md` | 2,345 | PASS |
| `FINAL_REPORT.md` | 3,025 | PASS |
| `FINAL_COMPLETION_CHECKLIST.md` | 2,513 | PASS |
| `FINAL_INVENTORY.md` | 2,150 | PASS |
| `workflow/WORKFLOW_RECONSTRUCTION.md` | 2,658 | PASS |
| `workflow/TRAINING_CONFIGURATION.md` | 1,639 | PASS |
| `workflow/DATA_AND_MODEL_PROVENANCE.md` | 1,433 | PASS |
| `workflow/EXECUTION_GUIDE.md` | 1,413 | PASS |
| `outputs/final_verification/VERIFICATION_REPORT.md` | 1,604 | PASS |

## TEST 2 — Scientific consistency

**Status: PASS**

Direct documentation comparison and comparison with the existing forensic audit found consistent statements for:

- 96 total configurations;
- 53/7/36 train/validation/test split;
- `REF_energy` and `REF_forces` labels;
- CPU, float64, MACE-Torch 0.3.17 baseline;
- `r_max=5.0`, Bessel basis, 8/5 basis counts, two interactions, correlation 3, `max_L=3`, and hidden irreps `32x0e+32x1o+32x2e+32x3o`;
- batch size 2, Adam, learning rate 0.01, and energy/force weights 1/100;
- model path `artifacts/Ni_bulk_slab_group_v2.model`;
- epoch-1 checkpoint selection and its unresolved rationale;
- nonrepresentative near-zero-force validation set;
- single previously evaluated slab test group;
- reported test metrics.

The original notebook was read without execution. Notebook cells corresponding to the final split and training command were compared with `workflow/WORKFLOW_RECONSTRUCTION.md` and `audit/EXPERIMENT_HISTORY.md`. No contradiction was found.

The documentation explicitly states that broad Ni transferability and validated general slab accuracy cannot be claimed.

## TEST 3 — Execution independence and demonstrator

**Status: PASS**, with browser interactivity **NOT VERIFIED**.

### Method

The documented CPU demonstrator was run with the output directory redirected to the permitted temporary acceptance location:

```powershell
.\.venv\Scripts\python.exe .\run_demonstrator.py `
  --data-dir data `
  --model artifacts/Ni_bulk_slab_group_v2.model `
  --output-dir outputs/acceptance_test
```

The command used the existing model and data only. Inspection of `run_demonstrator.py` found no `mace_run_train` or training call.

### Results

- CPU model loading: **PASS**
- Processed configurations: **36/36**
- Finite numeric metrics: **PASS**
- `outputs/acceptance_test/test_metrics.csv`: **PASS**, 36 rows
- `outputs/acceptance_test/run_summary.json`: **PASS**
- Plotly HTML: **PASS**, nonempty, 4,827,838 bytes
- HTML parsing: **PASS**; contains Plotly content, `DFT force`, `MACE force`, and `Ni atoms`
- Browser opening/interactivity: **NOT VERIFIED**; no browser was opened

### Metric comparison

Acceptance metrics matched both `outputs/final_verification/test_metrics.csv` and the historical `outputs/test_metrics.csv` exactly for all numeric values and configuration IDs. Maximum numeric difference was `0.0`.

Observed values included:

- Mean per-configuration force RMSE: `0.540802 eV/Å`
- Mean energy error: `-337.158889 meV/atom`
- Worst configuration force RMSE: `1.483478 eV/Å`

## TEST 4 — Artifact preservation

**Status: PASS** for artifacts with earlier recorded hashes; **NOT VERIFIED** for historical output byte identity.

The following current SHA-256 hashes matched earlier recorded values from the completed project audits:

| Artifact | SHA-256 comparison |
|---|---|
| Original notebook | PASS |
| `data/Ni_bulk_slab.extxyz` | PASS |
| `data/training_v2/Ni_train.extxyz` | PASS |
| `data/training_v2/Ni_valid.extxyz` | PASS |
| `data/training_v2/Ni_test.extxyz` | PASS |
| `artifacts/Ni_bulk_slab_group_v2.model` | PASS |
| `artifacts/Ni_bulk_slab_group_v2_compiled.model` | PASS |
| `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123_epoch-1.pt` | PASS |
| `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123.model` | PASS |

Historical outputs under `outputs/` remained present. Their unchanged byte identity is **NOT VERIFIED** because no earlier output hashes were available. New acceptance outputs were written only under `outputs/acceptance_test/`.

## Limitations

- Browser-level Plotly interactivity was not tested.
- Historical output hashes were unavailable, so byte-level preservation of those outputs is not independently verifiable.
- The validation-set limitation and single-group test-set limitation remain scientifically important.
- The acceptance test does not establish model accuracy or broad transferability.
