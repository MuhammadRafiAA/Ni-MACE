"""Quantitative DFT-versus-MACE force and energy metrics."""

from __future__ import annotations

import numpy as np


def compare_prediction(result: dict) -> dict:
    ref = np.asarray(result["reference_forces"], dtype=float)
    pred = np.asarray(result["predicted_forces"], dtype=float)
    delta = pred - ref
    ref_mag = np.linalg.norm(ref, axis=1)
    pred_mag = np.linalg.norm(pred, axis=1)
    error_mag = np.linalg.norm(delta, axis=1)

    ref_norm = np.linalg.norm(ref, axis=1)
    pred_norm = np.linalg.norm(pred, axis=1)
    valid = (ref_norm > 1e-12) & (pred_norm > 1e-12)
    cosine = np.full(len(ref), np.nan)
    cosine[valid] = np.sum(ref[valid] * pred[valid], axis=1) / (
        ref_norm[valid] * pred_norm[valid]
    )
    angles = np.degrees(np.arccos(np.clip(cosine[valid], -1.0, 1.0)))

    return {
        "energy_error_eV": result["predicted_energy"] - result["reference_energy"],
        "energy_error_meV_atom": (
            (result["predicted_energy"] - result["reference_energy"]) / len(ref) * 1000
        ),
        "force_component_rmse_eV_A": float(np.sqrt(np.mean(delta**2))),
        "force_component_mae_eV_A": float(np.mean(np.abs(delta))),
        "force_vector_error_rmse_eV_A": float(np.sqrt(np.mean(error_mag**2))),
        "force_vector_error_mae_eV_A": float(np.mean(error_mag)),
        "force_magnitude_rmse_eV_A": float(np.sqrt(np.mean((pred_mag - ref_mag) ** 2))),
        "force_magnitude_mae_eV_A": float(np.mean(np.abs(pred_mag - ref_mag))),
        "mean_direction_angle_deg": float(np.mean(angles)) if len(angles) else float("nan"),
        "reference_fmax_eV_A": float(ref_mag.max()),
        "predicted_fmax_eV_A": float(pred_mag.max()),
        "n_atoms": len(ref),
    }


def evaluate_structures(predictions: list[dict]) -> list[dict]:
    rows = []
    for result in predictions:
        row = {
            "config_id": result["atoms"].info.get("config_id", "unknown"),
            "mp_id": result["atoms"].info.get("mp_id", "unknown"),
            "domain": result["atoms"].info.get("domain", "unknown"),
        }
        row.update(compare_prediction(result))
        rows.append(row)
    return rows
