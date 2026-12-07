# Final Demonstrator Verification

## Status

**PASS:** The existing demonstrator completed CPU inference using the existing model and `data/training_v2/Ni_test.extxyz`. No training, fine-tuning, optimization, dataset modification, or model modification was triggered.

## Verified checks

- Model loaded: `artifacts/Ni_bulk_slab_group_v2.model`.
- Test configurations processed: 36.
- Predicted energies: finite.
- Predicted force arrays: finite and shape-compatible with reference forces.
- Metrics CSV: `test_metrics.csv`, 36 rows.
- Plotly visualization: `force_comparison_mp-1014111-0-13.html` generated successfully.
- DFT/MACE vector distinction: red DFT vectors and blue MACE vectors, as implemented in `src/visualization.py`.
- Display scaling: `0.18`, recorded in `run_summary.json`; scaling is visualization-only.
- Reproducibility: final-verification metrics match the historical `outputs/test_metrics.csv` exactly for all numeric values and configuration IDs.

## Verification metrics

- Mean per-configuration force component RMSE: `0.540802 eV/Å`.
- Mean energy error: `-337.158889 meV/atom`.
- Worst per-configuration force RMSE: `1.483478 eV/Å`.

## Non-fatal runtime warnings

The run emitted existing dependency/runtime warnings concerning TorchScript deprecation, float64 auto-selection, weights-only loading, and unavailable cuequivariance acceleration. None caused a load, inference, finiteness, shape, or output-generation failure.

## Output preservation

Verification outputs were written to `outputs/final_verification/`. Existing files under `outputs/` were not overwritten.
