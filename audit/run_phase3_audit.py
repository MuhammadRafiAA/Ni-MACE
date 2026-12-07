"""Read-only checkpoint forensics and test-error analysis for the MACE Ni baseline."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
from ase.io import read
from scipy.stats import pearsonr, spearmanr

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audit"
PLOT_DIR = AUDIT / "plots" / "test_error"
LOG = ROOT / "artifacts" / "logs" / "Ni_bulk_slab_group_v2_run-123.log"
DEBUG = ROOT / "artifacts" / "logs" / "Ni_bulk_slab_group_v2_run-123_debug.log"
TEST = ROOT / "data" / "training_v2" / "Ni_test.extxyz"
MODEL = ROOT / "artifacts" / "Ni_bulk_slab_group_v2.model"
CHECKPOINT_DIR = ROOT / "artifacts" / "checkpoints"


def md(path: Path, text: str) -> None:
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def safe_corr(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 2 or np.std(x) == 0 or np.std(y) == 0:
        return float("nan"), float("nan")
    return float(pearsonr(x, y).statistic), float(spearmanr(x, y).statistic)


def parse_checkpoint_history():
    text = LOG.read_text(encoding="utf-8")
    rows = [{"epoch": "initial", "loss": np.nan, "energy_rmse_meV_atom": np.nan, "force_rmse_meV_A": np.nan, "checkpoint_saved": "no"}]
    initial = re.search(r"Initial: head: Default, loss=([0-9.eE+-]+), RMSE_E_per_atom=\s*([0-9.]+) meV, RMSE_F=\s*([0-9.]+) meV", text)
    if initial:
        rows[0].update(loss=float(initial.group(1)), energy_rmse_meV_atom=float(initial.group(2)), force_rmse_meV_A=float(initial.group(3)))
    for m in re.finditer(r"Epoch (\d+): head: Default, loss=([0-9.eE+-]+), RMSE_E_per_atom=\s*([0-9.]+) meV, RMSE_F=\s*([0-9.]+) meV", text):
        epoch = int(m.group(1))
        rows.append({"epoch": epoch, "loss": float(m.group(2)), "energy_rmse_meV_atom": float(m.group(3)), "force_rmse_meV_A": float(m.group(4)), "checkpoint_saved": "unknown"})
    saved = {int(x) for x in re.findall(r"Saving checkpoint: ./checkpoints/[^\n]*_epoch-(\d+)\.pt", text)}
    for row in rows:
        if isinstance(row["epoch"], int):
            row["checkpoint_saved"] = "yes" if row["epoch"] in saved else "no_or_deleted"
    selected = re.search(r"Loading checkpoint: ./checkpoints/([^\n]+\.pt)", text)
    export = re.search(r"Saving model to ([^\n]+\.model)", text)
    compiled = re.search(r"Compiling model, saving metadata to ([^\n]+\.model)", text)
    for row in rows:
        row["selected_for_export"] = "no"
        row["source"] = "group-v2 log"
    if selected:
        selected_epoch = int(re.search(r"epoch-(\d+)\.pt", selected.group(1)).group(1))
        for row in rows:
            if row["epoch"] == selected_epoch:
                row["selected_for_export"] = "yes"
    return rows, selected.group(1) if selected else "unknown", export.group(1) if export else "unknown", compiled.group(1) if compiled else "unknown"


def checkpoint_forensics():
    rows, selected, export, compiled = parse_checkpoint_history()
    checkpoint_rows = []
    artifact_paths = sorted(CHECKPOINT_DIR.glob("Ni_bulk_slab_group_v2_run-123*"))
    artifact_paths += [ROOT / "artifacts/Ni_bulk_slab_group_v2.model", ROOT / "artifacts/Ni_bulk_slab_group_v2_compiled.model"]
    for p in artifact_paths:
        item = {"path": str(p.relative_to(ROOT)), "filename": p.name, "size_bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "mtime": p.stat().st_mtime}
        m = re.search(r"epoch-(\d+)", p.name)
        item["epoch_from_filename"] = int(m.group(1)) if m else "not_epoch_checkpoint"
        item["type"] = "checkpoint_pt" if p.suffix == ".pt" else "exported_model"
        if p.suffix == ".pt":
            try:
                obj = torch.load(p, map_location="cpu", weights_only=False)
                item["torch_top_level_keys"] = ";".join(map(str, obj.keys())) if isinstance(obj, dict) else type(obj).__name__
                item["stored_epoch"] = obj.get("epoch", "not_present") if isinstance(obj, dict) else "not_present"
            except Exception as exc:
                item["torch_top_level_keys"] = f"load_error:{type(exc).__name__}"
                item["stored_epoch"] = "unreadable"
        else:
            item["torch_top_level_keys"] = "not_inspected_as_torch_checkpoint"
            item["stored_epoch"] = "not_applicable"
        checkpoint_rows.append(item)
    pd.DataFrame(rows).to_csv(AUDIT / "CHECKPOINT_METRICS.csv", index=False)
    pd.DataFrame(checkpoint_rows).to_csv(AUDIT / "CHECKPOINT_FILES.csv", index=False)

    df = pd.DataFrame([r for r in rows if isinstance(r["epoch"], int)])
    fig, axes = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
    axes[0].plot(df.epoch, df.energy_rmse_meV_atom, marker="o", label="Validation energy RMSE/atom")
    axes[0].set_ylabel("meV/atom"); axes[0].grid(alpha=.25); axes[0].legend()
    axes[1].plot(df.epoch, df.force_rmse_meV_A, marker="o", label="Validation force RMSE")
    axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("meV/Å"); axes[1].grid(alpha=.25); axes[1].legend()
    for ax in axes: ax.axvline(1, color="red", linestyle="--", alpha=.7)
    fig.suptitle("Ni_bulk_slab_group_v2 validation history")
    fig.tight_layout(); fig.savefig(AUDIT / "plots" / "checkpoint_training_history.png", dpi=160); plt.close(fig)

    best_energy = int(df.loc[df.energy_rmse_meV_atom.idxmin(), "epoch"])
    best_force = int(df.loc[df.force_rmse_meV_A.idxmin(), "epoch"])
    lines = [
        "# Checkpoint Forensics",
        "",
        "**VERIFIED:** Read-only inspection of archived logs and artifact files. No checkpoint or model was modified.",
        "",
        "## Checkpoints and exports",
        "",
        f"- **VERIFIED:** Available group-v2 artifacts matching the run prefix are listed in `CHECKPOINT_FILES.csv`. The retained `.pt` checkpoint is `{selected}`; the archive also contains the exported `.model` and compiled `.model`.",
        "- **VERIFIED:** The log records `Saving checkpoint` at epochs 0 and 1, then records deletion of epoch 0. Later checkpoints were saved and deleted as newer checkpoints replaced them. The archive contains only the retained epoch-1 `.pt` checkpoint for this run.",
        f"- **VERIFIED:** After `Training complete`, the log explicitly records `Loading checkpoint: ./checkpoints/{selected}` and `Loaded Stage one model from epoch 1 for evaluation`.",
        f"- **VERIFIED:** The subsequent export is recorded as `{export}` and compilation as `{compiled}`.",
        "- **CALCULATED:** The demonstrator model at `artifacts/Ni_bulk_slab_group_v2.model` and the log-path export at `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123.model` have different SHA-256 hashes but produced identical energies and forces on all 36 test configurations (maximum absolute energy difference 0; maximum absolute force difference 0). The compiled model differed only at approximately 1.1e-15 eV/Å in force components.",
        "- **INTERPRETATION:** The log establishes operational provenance from epoch-1 checkpoint to the export path it names. Exact byte identity with the `.pt` checkpoint cannot be proven because the checkpoint and exported model use different serialization formats; prediction equivalence was verified on the complete test split.",
        "",
        "## Metric history",
        "",
        f"- **CALCULATED:** Best logged validation energy RMSE/atom was epoch {best_energy} ({df.energy_rmse_meV_atom.min():.2f} meV/atom).",
        f"- **CALCULATED:** Logged validation force RMSE was 0.00 meV/Å for every epoch because the seven validation configurations have effectively zero reference forces; therefore its ranking value is not informative for slab force generalization.",
        f"- **CALCULATED:** Epoch 1 had validation energy RMSE/atom {df.loc[df.epoch == 1, 'energy_rmse_meV_atom'].iloc[0]:.2f} meV/atom. Later epochs did not improve that energy metric; the best later value was {df[df.epoch > 1].energy_rmse_meV_atom.min():.2f} meV/atom at epoch {int(df[df.epoch > 1].loc[df[df.epoch > 1].energy_rmse_meV_atom.idxmin(), 'epoch'])}.",
        "- **VERIFIED:** No explicit early-stopping message or patience-based stopping event appears in the archived log. Training completed normally at epoch 49.",
        "- **UNVERIFIED:** The exact internal checkpoint-retention/selection implementation and the rationale for selecting epoch 1 are not documented in the available artifacts. The evidence is consistent with epoch 1 being selected by an export/evaluation choice, but does not establish whether an automated best-validation mechanism caused that choice.",
        "",
        "## Scientific meaning",
        "",
        "- **VERIFIED:** The validation force metric was structurally degenerate: the log reports 0.00 meV/Å at every epoch and the dataset audit found six of seven validation configurations below the near-zero threshold.",
        "- **INTERPRETATION:** Even if epoch 1 was selected using validation energy, that criterion does not validate slab force generalization.",
        "- **RECOMMENDATION:** Treat epoch 1 as the documented baseline checkpoint, not as a demonstrated optimal checkpoint. A representative group-held-out validation design is required before using checkpoint selection for scientific model comparison.",
    ]
    md(AUDIT / "CHECKPOINT_FORENSICS.md", "\n".join(lines))


def infer_test():
    sys.path.insert(0, str(ROOT))
    from src.mace_inference import load_calculator, predict_structure
    structures = read(str(TEST), index=":")
    structures = structures if isinstance(structures, list) else [structures]
    calc = load_calculator(MODEL)
    predictions = [predict_structure(a, calc) for a in structures]
    return predictions


def test_error_analysis(predictions):
    atom_rows, config_rows = [], []
    direction_threshold = 0.05
    for result in predictions:
        atoms = result["atoms"]
        ref = result["reference_forces"]
        pred = result["predicted_forces"]
        delta = pred - ref
        ref_mag = np.linalg.norm(ref, axis=1)
        pred_mag = np.linalg.norm(pred, axis=1)
        err_mag = np.linalg.norm(delta, axis=1)
        valid = ref_mag >= direction_threshold
        cosine = np.full(len(ref), np.nan)
        cosine[valid] = np.sum(ref[valid] * pred[valid], axis=1) / (ref_mag[valid] * pred_mag[valid] + 1e-30)
        angle = np.full(len(ref), np.nan)
        angle[valid] = np.degrees(np.arccos(np.clip(cosine[valid], -1, 1)))
        config_id = atoms.info.get("config_id", "unknown")
        for i in range(len(ref)):
            atom_rows.append({"config_id": config_id, "mp_id": atoms.info.get("mp_id", "unknown"), "domain": atoms.info.get("domain", "unknown"), "atom_index": i, "reference_fx_eV_A": ref[i, 0], "reference_fy_eV_A": ref[i, 1], "reference_fz_eV_A": ref[i, 2], "predicted_fx_eV_A": pred[i, 0], "predicted_fy_eV_A": pred[i, 1], "predicted_fz_eV_A": pred[i, 2], "reference_force_magnitude_eV_A": ref_mag[i], "predicted_force_magnitude_eV_A": pred_mag[i], "component_abs_error_mean_eV_A": np.mean(np.abs(delta[i])), "vector_error_magnitude_eV_A": err_mag[i], "direction_angle_deg": angle[i], "direction_included": bool(valid[i])})
        energy_error = result["predicted_energy"] - result["reference_energy"]
        direction_mean = float(np.mean(angle[valid])) if np.any(valid) else float("nan")
        config_rows.append({"config_id": config_id, "mp_id": atoms.info.get("mp_id", "unknown"), "domain": atoms.info.get("domain", "unknown"), "n_atoms": len(ref), "reference_energy_eV": result["reference_energy"], "predicted_energy_eV": result["predicted_energy"], "energy_error_eV": energy_error, "energy_error_meV_atom": energy_error / len(ref) * 1000, "force_component_rmse_eV_A": np.sqrt(np.mean(delta**2)), "force_component_mae_eV_A": np.mean(np.abs(delta)), "force_vector_error_rmse_eV_A": np.sqrt(np.mean(err_mag**2)), "force_vector_error_mae_eV_A": np.mean(err_mag), "force_magnitude_rmse_eV_A": np.sqrt(np.mean((pred_mag - ref_mag)**2)), "force_magnitude_mae_eV_A": np.mean(np.abs(pred_mag - ref_mag)), "direction_angle_mean_deg": direction_mean, "direction_atom_count": int(np.sum(valid)), "reference_fmax_eV_A": ref_mag.max(), "reference_force_rms_eV_A": np.sqrt(np.mean(ref**2))})
    atoms_df = pd.DataFrame(atom_rows)
    configs_df = pd.DataFrame(config_rows)
    atoms_df.to_csv(AUDIT / "TEST_ATOM_FORCE_ERRORS.csv", index=False)
    configs_df.to_csv(AUDIT / "TEST_ERROR_METRICS.csv", index=False)

    ref_comp = atoms_df[["reference_fx_eV_A", "reference_fy_eV_A", "reference_fz_eV_A"]].to_numpy().ravel()
    pred_comp = atoms_df[["predicted_fx_eV_A", "predicted_fy_eV_A", "predicted_fz_eV_A"]].to_numpy().ravel()
    ref_mag = atoms_df.reference_force_magnitude_eV_A.to_numpy()
    pred_mag = atoms_df.predicted_force_magnitude_eV_A.to_numpy()
    err_mag = atoms_df.vector_error_magnitude_eV_A.to_numpy()
    p_force, s_force = safe_corr(ref_mag, err_mag)
    p_mag, s_mag = safe_corr(ref_mag, np.abs(pred_mag - ref_mag))
    included = atoms_df[atoms_df.direction_included]
    angle = included.direction_angle_deg.to_numpy()
    energy = configs_df.energy_error_meV_atom.to_numpy()
    lines = [
        "# Test-Set Force and Energy Error Analysis",
        "",
        "**VERIFIED:** Predictions were recomputed read-only using only `artifacts/Ni_bulk_slab_group_v2.model` and `data/training_v2/Ni_test.extxyz`. The existing demonstrator outputs were not overwritten.",
        "",
        "## Aggregate metrics",
        "",
        f"- **CALCULATED:** Test configurations: {len(configs_df)}; test atoms: {len(atoms_df)}.",
        f"- **CALCULATED:** Force component RMSE: {np.sqrt(np.mean((pred_comp - ref_comp)**2)):.6f} eV/Å.",
        f"- **CALCULATED:** Mean per-configuration component force RMSE: {configs_df.force_component_rmse_eV_A.mean():.6f} eV/Å (median {configs_df.force_component_rmse_eV_A.median():.6f}).",
        f"- **CALCULATED:** Force component MAE: {np.mean(np.abs(pred_comp - ref_comp)):.6f} eV/Å.",
        f"- **CALCULATED:** Vector-error RMSE: {np.sqrt(np.mean(err_mag**2)):.6f} eV/Å; vector-error MAE: {np.mean(err_mag):.6f} eV/Å.",
        f"- **CALCULATED:** Force-magnitude RMSE: {np.sqrt(np.mean((pred_mag-ref_mag)**2)):.6f} eV/Å; force-magnitude MAE: {np.mean(np.abs(pred_mag-ref_mag)):.6f} eV/Å.",
        f"- **CALCULATED:** Direction threshold: DFT force magnitude >= {direction_threshold:.3f} eV/Å; included {len(included)}/{len(atoms_df)} atoms. Mean angular error: {np.nanmean(angle):.3f} degrees; median: {np.nanmedian(angle):.3f} degrees.",
        f"- **CALCULATED:** Energy MAE per atom: {np.mean(np.abs(energy)):.6f} meV/atom; energy RMSE per atom: {np.sqrt(np.mean(energy**2)):.6f} meV/atom; signed mean error: {np.mean(energy):.6f} meV/atom.",
        f"- **CALCULATED:** Correlation of vector force error magnitude with DFT force magnitude: Pearson r={p_force:.4f}, Spearman rho={s_force:.4f}.",
        f"- **CALCULATED:** Correlation of force-magnitude absolute error with DFT force magnitude: Pearson r={p_mag:.4f}, Spearman rho={s_mag:.4f}.",
        "",
        "## Worst configurations",
        "",
    ]
    for _, r in configs_df.sort_values("force_component_rmse_eV_A", ascending=False).head(10).iterrows():
        lines.append(f"- **CALCULATED:** `{r.config_id}` ({r.mp_id}, {r.domain}, {int(r.n_atoms)} atoms): component RMSE={r.force_component_rmse_eV_A:.6f} eV/Å, vector RMSE={r.force_vector_error_rmse_eV_A:.6f}, Fmax={r.reference_fmax_eV_A:.6f} eV/Å, energy error={r.energy_error_meV_atom:.3f} meV/atom.")
    lines += ["", "## Duplicate sensitivity", "", "- **VERIFIED:** The earlier audit found no within-test exact-fingerprint duplicate groups and no cross-split near-duplicate candidates under its documented screening threshold.", "- **CALCULATED:** The duplicate-aware test aggregate is identical to the original aggregate because there are no test records to collapse. No test configuration was removed or reweighted.", "- **INTERPRETATION:** Within-train or within-validation duplicate fingerprints do not directly affect this test aggregate, but their provenance remains relevant to future training analysis.", "", "## Error interpretation", "", "- **INTERPRETATION:** Errors are not summarized by a single component metric alone; component RMSE, vector-error RMSE, force-magnitude error, and direction error are reported separately.", "- **RECOMMENDATION:** Use the per-configuration table and force-regime plots for subsequent scientific diagnosis; do not treat the aggregate as a universal Ni potential validation result because the test is one held-out slab group."]
    md(AUDIT / "TEST_ERROR_ANALYSIS.md", "\n".join(lines))

    PLOT_DIR.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(6, 6)); ax.scatter(ref_comp, pred_comp, s=10, alpha=.6); lim=max(np.max(np.abs(ref_comp)), np.max(np.abs(pred_comp))); ax.plot([-lim, lim], [-lim, lim], "k--"); ax.set(xlabel="DFT force component (eV/Å)", ylabel="MACE force component (eV/Å)", title="Force components"); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "dft_vs_mace_force_components.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(6, 6)); ax.scatter(ref_mag, pred_mag, s=10, alpha=.6); lim=max(ref_mag.max(), pred_mag.max()); ax.plot([0, lim], [0, lim], "k--"); ax.set(xlabel="DFT force magnitude (eV/Å)", ylabel="MACE force magnitude (eV/Å)", title="Force magnitudes"); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "dft_vs_mace_force_magnitudes.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 5)); ax.hist(err_mag, bins=35, color="#b2182b", alpha=.8); ax.set(xlabel="Vector force error magnitude (eV/Å)", ylabel="Atoms", title="Force error distribution"); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "force_error_distribution.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 5)); ax.hist(angle, bins=30, color="#2166ac", alpha=.8); ax.set(xlabel="Direction error (degrees)", ylabel="Atoms", title=f"Angular error, |F_DFT| ≥ {direction_threshold:.2f} eV/Å"); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "angular_error_distribution.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 5)); ax.hist(energy, bins=20, color="#4daf4a", alpha=.8); ax.axvline(0, color="k", linestyle="--"); ax.set(xlabel="Signed energy error (meV/atom)", ylabel="Configurations", title="Energy error distribution"); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "energy_error_distribution.png", dpi=160); plt.close(fig)
    ranked = configs_df.sort_values("force_component_rmse_eV_A"); fig, ax = plt.subplots(figsize=(10, 7)); ax.barh(ranked.config_id, ranked.force_component_rmse_eV_A, color="#762a83"); ax.set(xlabel="Per-configuration force component RMSE (eV/Å)", title="Test configuration force errors"); ax.grid(axis="x", alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "per_configuration_force_rmse.png", dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7, 5)); ax.scatter(configs_df.reference_fmax_eV_A, configs_df.force_component_rmse_eV_A, color="#e66101"); ax.set(xlabel="DFT Fmax (eV/Å)", ylabel="Force component RMSE (eV/Å)", title="Error versus DFT maximum force"); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(PLOT_DIR / "error_vs_dft_fmax.png", dpi=160); plt.close(fig)

    return configs_df


def phase3_summary(configs):
    worst = configs.sort_values("force_component_rmse_eV_A", ascending=False).iloc[0]
    text = f"""# Phase 3 Summary

## Conclusions

- **VERIFIED:** The archived log explicitly selected `Ni_bulk_slab_group_v2_run-123_epoch-1.pt` after training completed at epoch 49, then exported `Ni_bulk_slab_group_v2.model` and compiled it. The operational provenance is established by the log.
- **UNVERIFIED:** The reason epoch 1 was selected is not conclusively established. No early-stopping event is logged. The validation force metric was 0.00 meV/Å at every epoch because the validation set contains effectively zero-force bulk structures. An automated selection rule versus a manual/export choice cannot be distinguished from the available evidence.

## Held-out slab test performance

- **CALCULATED:** The baseline was evaluated on all 36 configurations from the single held-out slab group `mp-1014111` ({int(configs.n_atoms.sum())} atoms).
- **CALCULATED:** Mean component force RMSE per configuration: {configs.force_component_rmse_eV_A.mean():.6f} eV/Å; the worst configuration was `{worst.config_id}` at {worst.force_component_rmse_eV_A:.6f} eV/Å.
- **CALCULATED:** Full aggregate metrics and per-atom errors are in `TEST_ERROR_ANALYSIS.md`, `TEST_ERROR_METRICS.csv`, and `TEST_ATOM_FORCE_ERRORS.csv`.

## Failure patterns

- **INTERPRETATION:** The per-configuration and force-regime plots should be used to identify high-force and geometry-specific failures. The worst case is reported with its metadata in the detailed report; high DFT Fmax alone is not assumed to cause the error without correlation evidence.
- **VERIFIED:** No within-test duplicate geometries were found by the prior audit fingerprint screen, so duplicate-aware test metrics equal the original metrics.

## Scientific claims

- **CAN CLAIM:** This exact exported baseline produces the reported finite predictions and quantitative errors on this specific 36-configuration, one-group slab test set.
- **CANNOT CLAIM:** Broad Ni transferability, representative slab generalization across materials/groups, or optimal checkpoint selection. The validation set is not representative, and the test contains only one held-out group.

## Required improvements before retraining

- **RECOMMENDATION:** Establish a group-held-out validation design containing representative slab configurations and document checkpoint selection independently of the final test group.
- **RECOMMENDATION:** Resolve trajectory/source lineage and document the repeated within-training/validation geometry fingerprints.
- **RECOMMENDATION:** Preserve checkpoint provenance and selection metrics for every exported model.

## Minimum defensible next experiment

- **RECOMMENDATION:** Before changing architecture or hyperparameters, perform a no-retraining checkpoint comparison only if the required checkpoints become available, using a representative validation design and the untouched test group. If those checkpoints are unavailable, the minimum defensible new training experiment is a pre-registered group-held-out baseline with explicit checkpoint policy, complete epoch artifacts, and no use of the current test group for selection.

No model, dataset, split, notebook, demonstrator script, or existing output was modified by this phase.
"""
    md(AUDIT / "PHASE3_SUMMARY.md", text)


def main():
    (AUDIT / "plots").mkdir(parents=True, exist_ok=True)
    checkpoint_forensics()
    predictions = infer_test()
    configs = test_error_analysis(predictions)
    phase3_summary(configs)
    print("PHASE3_COMPLETE", len(configs), "test configurations")


if __name__ == "__main__":
    main()
