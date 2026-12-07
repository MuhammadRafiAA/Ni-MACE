# Ni-MACE

Complete project archive for an experimental MACE interatomic model for elemental nickel (Ni, atomic number 28).

## Overview

This repository preserves the source code, historical data, filtering and provenance audits, training artifacts, evaluation outputs, demonstrators, and reproducibility documentation for the Ni-MACE project. The final local experiment is `LOCAL_AUTO_20261207T`, trained with MACE 0.3.17 for 50 epochs on CPU.

This is an experimental research artifact. It is **not** a universally accurate Ni potential and independent slab generalization has not been established.

## Scientific objective

The project investigates whether a MACE model can reproduce reference energies and forces for the available historical Ni structures, including bulk and slab configurations. It also preserves the evidence needed to distinguish technical trainability from scientifically defensible validation.

## Dataset and provenance

The historical dataset contains 96 configurations:

| Split | Configurations | Role |
|---|---:|---|
| Training | 53 | Model fitting |
| Validation | 7 | Diagnostic bulk validation only |
| Historical comparison test | 36 | Evaluated once after training; never used for training, tuning, or checkpoint selection |

The validation split contains only bulk configurations with near-zero forces. The historical test consists of one historical slab group and is comparison-only, not an untouched independent slab validation set. Calculator and unit provenance remains partially unresolved. Provenance audits did not establish an independent slab group.

## Final Ni MACE model

The model uses MACE 0.3.17 with `r_max=5.0 Å`, Bessel radial basis (8 radial and 5 cutoff basis functions), `max_ell=3`, `max_L=3`, correlation 3, two interaction layers, and hidden irreps `32x0e+32x1o+32x2e+32x3o`. Training used float64 CPU execution, batch size 2, Adam, learning rate 0.01, weighted energy/force loss weights 1/100, and 50 epochs.

Primary artifacts:

- Final checkpoint: `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123_epoch-49.pt`
- Exported model: `final_work/training/LOCAL_AUTO_20261207T/checkpoints/Ni_local_auto_20261207T_run-123.model`
- Compiled model: `final_work/training/LOCAL_AUTO_20261207T/Ni_local_auto_20261207T_compiled.model`
- Metrics and manifest: `final_work/training/LOCAL_AUTO_20261207T/FINAL_RESULTS.txt` and `RUN_MANIFEST.txt`

## Final results

The run completed successfully with exit code 0 after 50 epochs.

| Evaluation | Energy RMSE (meV/atom) | Force RMSE (meV/Å) |
|---|---:|---:|
| Training | 280.4 | 68.2 |
| Bulk validation diagnostic | 518.1 | approximately 0; degenerate |
| Historical comparison test | **159.76** | **573.37** |
| Archived baseline comparison test | 354.1 | 572.6 |

Energy RMSE improved by approximately 54.88% relative to the archived baseline. Force RMSE did not meaningfully improve and changed slightly from 572.6 to 573.37 meV/Å. These numbers do not demonstrate independent slab generalization.

## Repository structure

- `data/` — original and processed data files and training splits.
- `src/` — data loading, inference, metrics, and visualization code.
- `workflow/` — reconstructed workflow and verified training configuration.
- `audit/` — filtering, leakage, provenance, and training-gate evidence.
- `final_work/training/` — complete training runs, checkpoints, logs, and evaluations.
- `final_work/demonstrator/` — demonstrator source and rendered outputs.
- `final_work/documentation/` — final report, model card, reproducibility guide, and artifact index.
- `outputs/` and `artifacts/` — preserved historical outputs and baseline artifacts.

See `PUBLICATION_MANIFEST.md` for the complete inventory and publication decisions.

## Environment and reproducibility

Verified final-run environment: Python 3.12.10, PyTorch 2.14.1+cpu, MACE 0.3.17, ASE 3.30.0, NumPy 2.5.5, Windows CPU execution. The pinned environment listing is in `requirements.txt`.

The exact executed training command and parameters are documented in `final_work/documentation/TRAINING_AND_REPRODUCIBILITY.md`. No retraining is required to inspect or use the published artifacts. Large checkpoints and models are configured for Git LFS.

## Evaluation and demonstrator

The historical test was evaluated only after the final epoch was fixed. The rendered demonstrator is at `final_work/demonstrator/rendered_LOCAL_AUTO_20261207T/index.html`. Open that file in a browser, or consult `final_work/documentation/DEMONSTRATOR_USER_GUIDE.md` for the verified inference command and output description.

## Limitations and unresolved issues

- Bulk near-zero-force validation cannot assess slab-force generalization.
- The historical test is comparison-only and represents one historical slab group.
- Independent slab generalization has not been established.
- Calculator and unit provenance is only partially resolved in the available records.
- GPU/VRAM compatibility and performance were not tested; the final run used CPU.
- The model should not be used as a universally accurate or independently validated production potential.

## Citation and acknowledgment

No project citation or external reference has been selected in the available project records; none is invented here. Please cite this repository by its GitHub URL and preserve the documented run identifier when referring to the results. The project uses the MACE software package and ASE; users should consult and cite the corresponding upstream software publications according to their official guidance.

## License

No license has been selected for this repository. All rights are reserved unless and until a license is added by the repository owner. Check provenance and redistribution permissions for all included datasets and artifacts before reuse.
