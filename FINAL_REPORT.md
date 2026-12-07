# Final MACE Ni Project Report

## Objective

The project objective was to recover the existing MACE Ni experiment, preserve its artifacts, and provide a reproducible CPU demonstrator comparing DFT reference energies/forces with MACE predictions.

## Dataset and split

The working dataset contains 96 Ni configurations. The final group-aware split is 53 training, 7 validation, and 36 previously evaluated test configurations. Validation is `mp-23`; the historical test is `mp-1014111`; training contains the remaining groups including dominant slab group `mp-1094136`.

Reference labels are `REF_energy` in eV and `REF_forces` in eV/Å. The final split files are complete, finite, and consistent with the combined dataset.

## MACE method

The baseline uses MACE-Torch 0.3.17 on CPU with float64, `r_max=5.0 Å`, Bessel radial basis, 8 radial basis functions, 5 cutoff basis functions, two interactions, correlation 3, `max_L=3`, hidden irreps `32x0e+32x1o+32x2e+32x3o`, batch size 2, Adam learning rate 0.01, and energy/force loss weights 1/100.

Training completed through epoch 49. The archived log explicitly loaded epoch-1 checkpoint for evaluation and exported the model. The rationale for that selection is not established; no early-stopping event is logged.

## Evaluation

The demonstrator performs CPU inference on all 36 historical test configurations, preserves DFT labels, computes component and vector force metrics, and generates interactive Plotly force-vector visualization.

Observed test metrics:

| Metric | Result |
|---|---:|
| Force component RMSE | 0.572601 eV/Å |
| Mean configuration force RMSE | 0.540802 eV/Å |
| Vector-error RMSE | 0.991774 eV/Å |
| Mean force-direction error | 86.731° |
| Energy MAE/atom | 337.159 meV/atom |
| Energy RMSE/atom | 354.125 meV/atom |
| Mean signed energy error | -337.159 meV/atom |

## Supported conclusions

The recovered model loads on CPU and produces finite energies and force arrays. The exact baseline model can be evaluated reproducibly on this 36-configuration held-out slab group. The results quantify poor force-direction agreement and substantial energy bias for this test group.

## Limitations and unsupported claims

The validation set is seven monatomic bulk configurations with nearly zero forces and is not scientifically representative of slab force prediction. The test set contains only one slab group and has now been previously evaluated. Therefore, the project cannot claim broad Ni transferability, reliable generalization across surface families, or optimal checkpoint selection.

Surface orientations, terminations, layer counts, vacuum thicknesses, and complete trajectory lineage are not verified in the available metadata. No new DFT data were acquired and no retraining was performed.

## Reproducibility

Use `workflow/EXECUTION_GUIDE.md`. The original notebook, datasets, model, checkpoints, logs, and historical outputs were preserved. Final verification outputs are stored separately under `outputs/final_verification/`.
