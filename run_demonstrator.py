"""Run reproducible CPU evaluation and create a Plotly force visualization."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from src.data_loader import load_final_splits
from src.force_metrics import evaluate_structures
from src.mace_inference import load_calculator, predict_structure
from src.visualization import make_force_figure


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data")
    parser.add_argument("--model", default="artifacts/Ni_bulk_slab_group_v2.model")
    parser.add_argument("--output-dir", default="outputs")
    parser.add_argument("--config-id", default=None)
    parser.add_argument("--vector-scale", type=float, default=0.18)
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    splits = load_final_splits(args.data_dir)
    calculator = load_calculator(args.model)

    predictions = [
        predict_structure(atoms, calculator)
        for atoms in splits["test"]
    ]
    rows = evaluate_structures(predictions)
    metrics_path = output_dir / "test_metrics.csv"
    pd.DataFrame(rows).to_csv(metrics_path, index=False)

    selected = None
    for result in predictions:
        if args.config_id is None or result["atoms"].info.get("config_id") == args.config_id:
            selected = result
            break
    if selected is None:
        raise ValueError(f"Configuration not found in test split: {args.config_id}")

    selected_id = selected["atoms"].info.get("config_id", "unknown")
    figure_path = output_dir / f"force_comparison_{selected_id}.html"
    make_force_figure(selected, args.vector_scale).write_html(figure_path, include_plotlyjs=True)

    summary = {
        "model": str(Path(args.model).resolve()),
        "test_configurations": len(predictions),
        "metrics_csv": str(metrics_path.resolve()),
        "visualization_html": str(figure_path.resolve()),
        "selected_config_id": selected_id,
        "vector_scale_A_per_eV_A": args.vector_scale,
    }
    (output_dir / "run_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(pd.DataFrame(rows)[[
        "force_component_rmse_eV_A", "force_component_mae_eV_A",
        "energy_error_meV_atom"
    ]].describe().to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
