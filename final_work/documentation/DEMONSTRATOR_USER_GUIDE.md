# Demonstrator User Guide

## Location

The new demonstrator is in:

`final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/`

Open `index.html` in a browser. The generated output includes a metrics table for 43 configurations: 36 historical test configurations and 7 validation configurations, plus fixed representative force-comparison HTML files.

## Model

The demonstrator loads:

`final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123.model`

## Outputs

- `index.html`: overview and metrics table.
- `all_evaluated_metrics.csv`: per-configuration metrics.
- `force_comparison_*.html`: fixed first/middle slab and first validation representatives.
- `run_summary.json`: model path, counts, vector scale, and selection policy.
- `RUN_GUIDE.md`: generated usage note.

DFT/reference forces are shown in red and MACE forces in blue. The vector scale is 0.18 A per (eV/A), recorded in `run_summary.json`.

## Re-running inference

From the project root:

```powershell
.\.venv\Scripts\python.exe final_work\demonstrator\generate_demonstrator.py `
  --model final_work\training\LOCAL_AUTO_20261207T\checkpoints\Ni_local_auto_20261207T_run-123.model `
  --output-dir final_work\demonstrator\rendered_LOCAL_AUTO_20261207T
```

The demonstrator uses fixed representatives and does not select examples by test performance. Historical test remains comparison-only.

## Limitations

The demonstrator is a visualization and inference aid, not an independent validation. Its validation examples are bulk near-zero-force structures, and its slab examples come from the previously evaluated historical test group. It must not be used to claim independently validated surface generalization.
