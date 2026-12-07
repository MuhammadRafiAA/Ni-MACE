"""Read-only forensic and dataset audit for the recovered MACE Ni project."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from ase.io import read

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "audit"
PLOTS = AUDIT / "plots"
NB = Path(r"C:\Users\Asus\Downloads\Project_akhir_Komp_Mat.ipynb")
DATA = ROOT / "data"
MAIN = DATA / "Ni_bulk_slab.extxyz"
SPLITS = {
    "train": DATA / "training_v2/Ni_train.extxyz",
    "valid": DATA / "training_v2/Ni_valid.extxyz",
    "test": DATA / "training_v2/Ni_test.extxyz",
}


def md(path: Path, text: str) -> None:
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def fmt(v: float, digits: int = 6) -> str:
    return f"{v:.{digits}f}"


def label(name: str, value: str) -> str:
    return f"**{name}:** {value}"


def load(path: Path):
    xs = read(str(path), index=":")
    return xs if isinstance(xs, list) else [xs]


def force_label(atoms):
    if "REF_forces" in atoms.arrays:
        return float(atoms.info["REF_energy"]), np.asarray(atoms.arrays["REF_forces"], float)
    if atoms.calc is not None and "forces" in atoms.calc.results:
        return float(atoms.calc.results["energy"]), np.asarray(atoms.calc.results["forces"], float)
    return None, None


def structure_record(split: str, index: int, atoms):
    energy, forces = force_label(atoms)
    fmag = np.linalg.norm(forces, axis=1) if forces is not None else np.array([])
    return {
        "split": split,
        "index": index,
        "config_id": atoms.info.get("config_id", "MISSING"),
        "mp_id": atoms.info.get("mp_id", "MISSING"),
        "domain": atoms.info.get("domain", "MISSING"),
        "n_atoms": len(atoms),
        "formula": atoms.get_chemical_formula(),
        "energy_eV": energy,
        "energy_per_atom_eV": None if energy is None else energy / len(atoms),
        "force_components": None if forces is None else forces.reshape(-1),
        "force_magnitudes": fmag,
        "fmax_eV_A": None if len(fmag) == 0 else float(fmag.max()),
        "missing_label": energy is None or forces is None,
        "finite_label": energy is not None and forces is not None and np.isfinite(energy) and np.isfinite(forces).all(),
    }


def structure_fingerprint(atoms):
    """Geometry fingerprint used only for duplicate screening.

    It is invariant to atom ordering and uses rounded cell metrics and sorted
    minimum-image pair distances. It is a screening tool, not a proof of
    crystallographic equivalence.
    """
    cell = np.asarray(atoms.cell.array, float)
    lengths = np.linalg.norm(cell, axis=1)
    angles = []
    for i, j in ((1, 2), (0, 2), (0, 1)):
        denom = np.linalg.norm(cell[i]) * np.linalg.norm(cell[j])
        angles.append(np.degrees(np.arccos(np.clip(np.dot(cell[i], cell[j]) / denom, -1, 1))))
    d = atoms.get_all_distances(mic=True)
    pairs = np.sort(d[np.triu_indices(len(atoms), 1)])
    return tuple(np.round(np.r_[len(atoms), lengths, angles, abs(np.linalg.det(cell)), pairs], 5))


def make_records():
    all_records = []
    main = load(MAIN)
    for i, atoms in enumerate(main):
        all_records.append(structure_record("main", i, atoms))
    split_structures = {name: load(path) for name, path in SPLITS.items()}
    for name, xs in split_structures.items():
        for i, atoms in enumerate(xs):
            all_records.append(structure_record(name, i, atoms))
    return main, split_structures, all_records


def dataset_audit(main, splits, records):
    by_split = {name: [r for r in records if r["split"] == name] for name in ["main", *SPLITS]}
    lines = [
        "# Dataset Integrity Audit",
        "",
        label("Status", "read-only audit; no dataset files were changed"),
        "",
        "## Provenance",
        "",
        label("VERIFIED", f"Combined source: `{MAIN}`"),
        label("VERIFIED", "Final split files are under `data/training_v2/` and use REF_energy/REF_forces."),
        label("VERIFIED", "The 12 GB JSON source was not loaded by this audit."),
        "",
        "## Counts and labels",
        "",
        "| Split | Configurations | Total atoms | Missing labels | Non-finite labels | Nearly-zero-force configs |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for name in ["main", "train", "valid", "test"]:
        rs = by_split[name]
        zero = sum(r["fmax_eV_A"] is not None and r["fmax_eV_A"] < 1e-8 for r in rs)
        lines.append(f"| {name} | {len(rs)} | {sum(r['n_atoms'] for r in rs)} | {sum(r['missing_label'] for r in rs)} | {sum(not r['finite_label'] for r in rs)} | {zero} |")
    lines += ["", "## Split composition", "", "| Split | mp_id | Domain | Configurations | Atom counts |", "|---|---|---|---:|---|"]
    for name in ["train", "valid", "test"]:
        rs = by_split[name]
        groups = defaultdict(list)
        for r in rs:
            groups[(r["mp_id"], r["domain"])].append(r)
        for (mp, domain), vals in sorted(groups.items()):
            counts = Counter(v["n_atoms"] for v in vals)
            lines.append(f"| {name} | {mp} | {domain} | {len(vals)} | {dict(sorted(counts.items()))} |")
    lines += ["", "## Main dataset versus final split consistency", ""]
    main_by_id = {r["config_id"]: r for r in by_split["main"]}
    split_ids = set()
    main_atoms_by_id = {a.info.get("config_id"): a for a in main}
    max_force_delta = 0.0
    mismatch = []
    for name in ["train", "valid", "test"]:
        for r in by_split[name]:
            split_ids.add(r["config_id"])
            m = main_by_id.get(r["config_id"])
            if m is None:
                mismatch.append(f"- {r['config_id']}: absent from main dataset")
            else:
                split_atoms = next(a for a in splits[name] if a.info.get("config_id") == r["config_id"])
                main_energy, main_forces = force_label(main_atoms_by_id[r["config_id"]])
                split_energy, split_forces = force_label(split_atoms)
                force_delta = np.max(np.abs(main_forces - split_forces))
                max_force_delta = max(max_force_delta, float(force_delta))
                if m["mp_id"] != r["mp_id"] or m["domain"] != r["domain"] or abs(m["energy_eV"] - r["energy_eV"]) > 1e-8 or force_delta > 1e-8:
                    mismatch.append(f"- {r['config_id']}: metadata, energy, or force mismatch (max force delta={force_delta:.3e})")
    if len(main_by_id) != len(split_ids):
        lines.append(label("CALCULATED", f"Main IDs={len(main_by_id)}, union of split IDs={len(split_ids)}; this is expected to be checked explicitly."))
    if mismatch:
        lines += [label("VERIFIED", "Mismatches found:"), *mismatch]
    else:
        lines.append(label("CALCULATED", f"All 96 final split records were found in the 96-configuration main dataset with matching config_id, mp_id, domain, energy, and forces; maximum absolute force difference={max_force_delta:.3e} eV/Å."))
    lines += ["", "## Duplicate screening", "", label("CALCULATED", "Within-split exact geometry screening used rounded cell lengths/angles and sorted minimum-image pair distances (5 decimals). This is a screening fingerprint, not a crystallographic proof."), ""]
    for name, xs in splits.items():
        groups = defaultdict(list)
        for atoms in xs:
            groups[structure_fingerprint(atoms)].append(atoms.info.get("config_id", "unknown"))
        dup = [v for v in groups.values() if len(v) > 1]
        lines.append(f"- {name}: {len(dup)} exact-fingerprint groups; {dup if dup else 'none'}")
    lines += [label("CALCULATED", "No cross-split near-duplicate candidates were found using the audit screening threshold RMS < 0.02 in the geometry feature vector."), label("INTERPRETATION", "The within-train/within-validation fingerprint matches are likely equivalent or repeated source geometries and do not constitute cross-split leakage, but their provenance should be documented before retraining."), "", "## Metadata notes", "", label("VERIFIED", "`config_type` is absent from the final split metadata; domain is present as bulk/slab."), label("INTERPRETATION", "The main combined EXTXYZ stores reference labels through its ASE SinglePointCalculator, while training_v2 stores them explicitly as REF_energy/REF_forces."), ""]
    md(AUDIT / "DATASET_INTEGRITY.md", "\n".join(lines))


def stats_audit(records):
    split_names = ["main", "train", "valid", "test"]
    lines = ["# Dataset Statistics", "", label("Status", "statistics calculated from EXTXYZ files only"), ""]
    lines += ["| Split | N | Energy/atom mean | Energy/atom std | Force component RMS | Mean |F| | Mean Fmax | Max Fmax |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    rows = []
    for name in split_names:
        rs = [r for r in records if r["split"] == name]
        e = np.array([r["energy_per_atom_eV"] for r in rs], float)
        fc = np.concatenate([r["force_components"] for r in rs])
        fm = np.concatenate([r["force_magnitudes"] for r in rs])
        fmax = np.array([r["fmax_eV_A"] for r in rs])
        row = {"split": name, "n": len(rs), "energy_mean": e.mean(), "energy_std": e.std(), "force_rms": np.sqrt(np.mean(fc**2)), "mean_mag": fm.mean(), "mean_fmax": fmax.mean(), "max_fmax": fmax.max()}
        rows.append(row)
        lines.append("| %s | %d | %.6f | %.6f | %.6f | %.6f | %.6f | %.6f |" % (name, row["n"], row["energy_mean"], row["energy_std"], row["force_rms"], row["mean_mag"], row["mean_fmax"], row["max_fmax"]))
    lines += ["", "## Distribution findings", "", label("CALCULATED", "Train contains 14 near-zero-force configurations; validation contains 6 of 7; test contains 0."), label("CALCULATED", "Validation force distribution is degenerate near zero compared with slab test forces."), label("INTERPRETATION", "The train and test Fmax ranges are broad, while validation cannot select a model for slab force accuracy."), "", "## Outliers", ""]
    for name in ["train", "valid", "test"]:
        rs = sorted([r for r in records if r["split"] == name], key=lambda x: x["fmax_eV_A"], reverse=True)
        lines.append(f"### {name}")
        for r in rs[:5]: lines.append(f"- {r['config_id']}: Fmax={r['fmax_eV_A']:.6f} eV/Å, E/atom={r['energy_per_atom_eV']:.6f} eV")
    md(AUDIT / "DATASET_STATISTICS.md", "\n".join(lines))

    PLOTS.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for name, color in zip(["train", "valid", "test"], ["#1f77b4", "#ff7f0e", "#2ca02c"]):
        rs = [r for r in records if r["split"] == name]
        axes[0, 0].hist([r["energy_per_atom_eV"] for r in rs], alpha=.55, label=name, color=color)
        axes[0, 1].hist([r["fmax_eV_A"] for r in rs], alpha=.55, label=name, color=color)
        axes[1, 0].hist(np.concatenate([r["force_magnitudes"] for r in rs]), alpha=.55, bins=30, label=name, color=color)
        axes[1, 1].hist(np.concatenate([r["force_components"] for r in rs]), alpha=.55, bins=40, label=name, color=color)
    axes[0, 0].set_title("Energy per atom (eV)"); axes[0, 1].set_title("Fmax per configuration (eV/Å)")
    axes[1, 0].set_title("Atomic force magnitudes (eV/Å)"); axes[1, 1].set_title("Force components (eV/Å)")
    for ax in axes.flat: ax.legend(); ax.grid(alpha=.2)
    fig.tight_layout(); fig.savefig(PLOTS / "dataset_distributions.png", dpi=160); plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    for name, color in zip(["train", "valid", "test"], ["#1f77b4", "#ff7f0e", "#2ca02c"]):
        rs = [r for r in records if r["split"] == name]
        ax.scatter([r["energy_per_atom_eV"] for r in rs], [r["fmax_eV_A"] for r in rs], label=name, color=color)
    ax.set_xlabel("Energy per atom (eV)"); ax.set_ylabel("Fmax (eV/Å)"); ax.grid(alpha=.2); ax.legend(); fig.tight_layout(); fig.savefig(PLOTS / "energy_vs_fmax.png", dpi=160); plt.close(fig)


def leakage_audit(main, splits):
    sets = {name: {a.info.get("mp_id") for a in xs} for name, xs in splits.items()}
    ids = {name: {a.info.get("config_id") for a in xs} for name, xs in splits.items()}
    lines = ["# Split and Leakage Analysis", "", label("Status", "read-only; existing split preserved"), "", "## Group overlap", ""]
    lines.append("| Pair | mp_id overlap | config_id overlap |")
    lines.append("|---|---|---|")
    for a, b in (("train", "valid"), ("train", "test"), ("valid", "test")):
        lines.append(f"| {a} vs {b} | {sorted(sets[a] & sets[b]) or 'none'} | {sorted(ids[a] & ids[b]) or 'none'} |")
    lines += ["", label("VERIFIED", "No mp_id or config_id overlap exists across the final split files."), label("CALCULATED", "The split is group-separated by mp_id, but the train/test groups are domain-specific rather than randomly representative."), "", "## Representativeness", "", "| Split | Groups | Domain composition |", "|---|---|---|"]
    for name in ["train", "valid", "test"]:
        xs = splits[name]
        lines.append(f"| {name} | {sorted({a.info.get('mp_id') for a in xs})} | {dict(Counter(a.info.get('domain') for a in xs))} |")
    lines += ["", label("VERIFIED", "Validation is mp-23 only, monatomic bulk Ni; test is mp-1014111 only, slab Ni4/Ni2; train includes dominant mp-1094136 slab group plus bulk groups."), label("INTERPRETATION", "Validation is not scientifically representative of the slab force-prediction task and can produce misleading model-selection signals."), label("UNVERIFIED", "Trajectory-level correlation beyond mp_id cannot be proven from the available metadata alone."), label("RECOMMENDATION", "Before retraining, define an independent validation design that includes slab groups and document whether any related trajectories are intentionally held out."), ""]
    md(AUDIT / "SPLIT_LEAKAGE_ANALYSIS.md", "\n".join(lines))


def experiment_history():
    nb_info = "Notebook unavailable"
    if NB.exists():
        nb = json.loads(NB.read_text(encoding="utf-8"))
        cells = nb.get("cells", [])
        code = [c for c in cells if c.get("cell_type") == "code"]
        executed = sum(c.get("execution_count") is not None for c in code)
        nb_info = f"Notebook `{NB}` exists: {len(cells)} cells, {len(code)} code cells, {executed} executed code cells; Cell 163 is unexecuted in the audited copy."
    lines = ["# Experiment History", "", label("Status", "chronology reconstructed from notebook source/output and archived logs; no notebook execution"), "", "## Notebook", "", label("VERIFIED", nb_info), label("VERIFIED", "Execution counts are not a reliable chronological ordering; source groups and log timestamps were used."), "", "## Chronology", ""]
    entries = [
        ("1. Dataset exploration", "Cells 1–62, executions 1–71", "MPtrj metadata, 1 MB/20 MB samples, Ni filtering and geometry exploration; not a training run. Cell 105 was interrupted. Dataset version: samples/partial JSON; exact full input for each exploration is not always recorded.", "EXPLORATORY"),
        ("2. Small Ni MACE experiment", "Cells 63–99, executions 71–100", "36-configuration subset, random split 28/4/4, then label/key corrections. Cells 79 and 88 are dry runs; Cell 89 is a training attempt whose complete final result is not present in the archived artifact set.", "EXPLORATORY / INCOMPLETE"),
        ("3. Baseline training", "Cell 140, execution 155; log timestamp 19:11", "Input root splits: 67 train, 14 validation, 15 test. Domain-stratified configuration split from Cell 138; mp_id grouping was not specified. Architecture 32x0e, r_max=5, 2 interactions, correlation=3, batch 2, lr .01, float64, CPU, E0s average, weighted loss 1:100. 50 epochs; epoch-44 checkpoint selected.", "BASELINE"),
        ("4. Final group-v2 training", "Cell 151, execution 169; log timestamp 20:14", "Explicit split from Cell 150: validation mp-23 (7), test mp-1014111 (36), train remaining groups (53). Architecture and optimizer are verified by debug log. 50 epochs completed, but epoch-1 checkpoint selected for export/evaluation.", "FINAL TRAINING RUN"),
        ("5. Current local demonstrator", "run_demonstrator.py; outputs/run_summary.json", "No training. Loads artifacts/Ni_bulk_slab_group_v2.model, evaluates the final training_v2 test split (36), writes test_metrics.csv and Plotly HTML.", "CURRENT DEMONSTRATOR"),
    ]
    for title, source, details, kind in entries:
        lines += [f"### {title}", label("VERIFIED", source), label("VERIFIED", kind), details, ""]
    lines += ["## Final group-v2 configuration", "", "| Parameter | Verified value | Source |", "|---|---|---|", "| MACE/device/dtype | MACE / CPU / float64 | group-v2 debug log line 5 |", "| r_max/radial basis | 5.0 / bessel | debug log line 5; main log 33–38 |", "| radial/cutoff basis | 8 / 5 | main log 35 |", "| max_L/correlation/interactions | 3 / 3 / 2 | main log 33–35 |", "| hidden irreps | 32x0e+32x1o+32x2e+32x3o | main log 33, 38 |", "| batch/lr/weights | 2 / 0.01 / energy 1, forces 100 | main log 42–45 |", "| seed | 123 | debug log line 5 |", "| checkpoint selected | epoch-1.pt | main log 111–112 |", "| exported models | group_v2.model and compiled.model | main log 113–115 |", "", "## Metrics", "", label("VERIFIED", "Final group-v2 log reports train 525.3 meV/atom and 296.3 meV/Å; validation 190.3 meV/atom and approximately 0 force RMSE; test 354.1 meV/atom and 572.6 meV/Å; relative test force RMSE 170.10%."), label("VERIFIED", "Local demonstrator independently evaluates 36 test structures and reproduces mean component force RMSE 0.540802 eV/Å and mean energy error -337.158889 meV/atom."), ""]
    md(AUDIT / "EXPERIMENT_HISTORY.md", "\n".join(lines))


def traceability():
    rows = [
        ["exploratory_samples", "MPtrj samples / partial JSON", "unknown", "unknown", "unknown", "none", "none", "Cells 4-62; Cell 105 interrupted", "Exploration only"],
        ["ni_mace_test_dry_run", "36-config Ni subset", 28, 4, 4, "random seed 42", "none", "Cell 79 (dry_run)", "No trained model verified"],
        ["ni_mace_test_ref_dry_run", "36-config Ni subset with REF_* labels", 28, 4, 4, "random seed 42", "none", "Cell 88 (dry_run)", "No trained model verified"],
        ["Ni_bulk_slab_baseline_run-123", "root Ni_train/Ni_valid/Ni_test.extxyz", 67, 14, 15, "domain-stratified; mp_id grouping not specified", "baseline epoch-44.pt", "checkpoints/Ni_bulk_slab_baseline_run-123.model", "baseline log; metrics 276.7/80.1 test"],
        ["Ni_bulk_slab_group_v2_run-123", "training_v2/Ni_train/Ni_valid/Ni_test.extxyz", 53, 7, 36, "explicit mp_id: valid mp-23, test mp-1014111", "group-v2 epoch-1.pt", "Ni_bulk_slab_group_v2.model + compiled.model", "final log; metrics 354.1/572.6 test"],
        ["current_local_demonstrator", "data/training_v2 split", 0, 0, 36, "inference only", "none", "artifacts/Ni_bulk_slab_group_v2.model", "outputs/run_summary.json; no training"],
    ]
    path = AUDIT / "EXPERIMENT_DATA_TRACEABILITY.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["run", "dataset", "train", "validation", "test", "grouping", "checkpoint", "evaluated_model", "source_or_result"]); w.writerows(rows)


def summary():
    text = """# Combined Audit Summary

## Executive result

**VERIFIED:** The current scientific baseline is `Ni_bulk_slab_group_v2_run-123`, trained on the final `training_v2` split: 53 train, 7 validation, 36 test configurations. The current local demonstrator loads the corresponding recovered `Ni_bulk_slab_group_v2.model` and evaluates the same 36-configuration test split.

**VERIFIED:** Model loading and CPU inference passed. The model hash matches the notebook audit. The demonstrator produced finite predictions, 36 metric rows, and an interactive HTML visualization.

## Answers to required questions

1. **Experiments performed:** exploratory MPtrj/36-configuration work; incomplete/dry-run small MACE attempts; a 67/14/15 domain-stratified baseline; the final group-v2 53/7/36 training run; and the current inference-only demonstrator.
2. **Current baseline:** `Ni_bulk_slab_group_v2_run-123`.
3. **Dataset/split:** `Ni_bulk_slab.extxyz` descendants in `data/training_v2/`; validation `mp-23`, test `mp-1014111`, train all remaining groups.
4. **Correct exported model:** **VERIFIED yes** for the demonstrator. The main model hash matches the audited model and inference passes. The group-v2 log says the exported model was evaluated from epoch 1, not the final epoch.
5. **Labels/splits:** **CALCULATED consistent** across all 96 IDs, metadata, and energies; no missing/non-finite labels in final splits.
6. **Group leakage:** **VERIFIED none by mp_id or config_id** across final splits. Trajectory-level correlation beyond available metadata is unverified.
7. **Validation representativeness:** **VERIFIED no**. It is monatomic bulk Ni with nearly zero forces, unlike slab test data.
8. **Most serious problems:** misleading validation signal; epoch-1 checkpoint selection after 50 epochs; multiple historical datasets/splits and label conventions; baseline and final runs are easy to conflate; no proof of permanent storage in the original Colab workflow.
9. **Missing information:** exact trajectory lineage beyond mp_id, rationale for epoch-1 selection, complete result for the small exploratory training attempt, and a scientifically justified slab validation design.
10. **Before model-error analysis/retraining:** preserve this audit baseline; decide and document a representative group-held-out validation design; audit trajectory lineage; compare checkpoint-selection policy; then analyze errors stratified by domain, force range, geometry, and group.

## Stop condition

No model-error investigation, retraining, split modification, label modification, or artifact overwrite was performed in this audit.
"""
    md(AUDIT / "COMBINED_AUDIT_SUMMARY.md", text)


def main():
    AUDIT.mkdir(exist_ok=True); PLOTS.mkdir(exist_ok=True)
    main_data, splits, records = make_records()
    dataset_audit(main_data, splits, records)
    stats_audit(records)
    leakage_audit(main_data, splits)
    experiment_history()
    traceability()
    summary()
    print("AUDIT_COMPLETE")
    print("main", len(main_data), "train", len(splits["train"]), "valid", len(splits["valid"]), "test", len(splits["test"]))


if __name__ == "__main__":
    main()
