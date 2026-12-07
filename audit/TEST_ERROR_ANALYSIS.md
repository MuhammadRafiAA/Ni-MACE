# Test-Set Force and Energy Error Analysis

**VERIFIED:** Predictions were recomputed read-only using only `artifacts/Ni_bulk_slab_group_v2.model` and `data/training_v2/Ni_test.extxyz`. The existing demonstrator outputs were not overwritten.

## Aggregate metrics

- **CALCULATED:** Test configurations: 36; test atoms: 142.
- **CALCULATED:** Force component RMSE: 0.572601 eV/Å.
- **CALCULATED:** Mean per-configuration component force RMSE: 0.540802 eV/Å (median 0.528117).
- **CALCULATED:** Force component MAE: 0.405188 eV/Å.
- **CALCULATED:** Vector-error RMSE: 0.991774 eV/Å; vector-error MAE: 0.935883 eV/Å.
- **CALCULATED:** Force-magnitude RMSE: 0.890973 eV/Å; force-magnitude MAE: 0.810513 eV/Å.
- **CALCULATED:** Direction threshold: DFT force magnitude >= 0.050 eV/Å; included 89/142 atoms. Mean angular error: 86.731 degrees; median: 82.797 degrees.
- **CALCULATED:** Energy MAE per atom: 337.158889 meV/atom; energy RMSE per atom: 354.125044 meV/atom; signed mean error: -337.158889 meV/atom.
- **CALCULATED:** Correlation of vector force error magnitude with DFT force magnitude: Pearson r=0.7606, Spearman rho=0.0884.
- **CALCULATED:** Correlation of force-magnitude absolute error with DFT force magnitude: Pearson r=0.6753, Spearman rho=-0.6460.

## Worst configurations

- **CALCULATED:** `mp-1097879-1-0` (mp-1014111, slab, 4 atoms): component RMSE=1.483478 eV/Å, vector RMSE=2.569460, Fmax=3.030190 eV/Å, energy error=-875.867 meV/atom.
- **CALCULATED:** `mp-1097879-1-1` (mp-1014111, slab, 4 atoms): component RMSE=0.754103 eV/Å, vector RMSE=1.306145, Fmax=1.320615 eV/Å, energy error=-659.676 meV/atom.
- **CALCULATED:** `mp-1014111-1-7` (mp-1014111, slab, 4 atoms): component RMSE=0.638992 eV/Å, vector RMSE=1.106767, Fmax=0.491196 eV/Å, energy error=-337.789 meV/atom.
- **CALCULATED:** `mp-1014111-0-1` (mp-1014111, slab, 4 atoms): component RMSE=0.601961 eV/Å, vector RMSE=1.042626, Fmax=0.224412 eV/Å, energy error=-336.183 meV/atom.
- **CALCULATED:** `mp-1014111-1-14` (mp-1014111, slab, 4 atoms): component RMSE=0.576259 eV/Å, vector RMSE=0.998110, Fmax=0.339574 eV/Å, energy error=-309.592 meV/atom.
- **CALCULATED:** `mp-1097879-0-7` (mp-1014111, slab, 4 atoms): component RMSE=0.568816 eV/Å, vector RMSE=0.985219, Fmax=0.130222 eV/Å, energy error=-326.915 meV/atom.
- **CALCULATED:** `mp-1014111-1-15` (mp-1014111, slab, 4 atoms): component RMSE=0.566525 eV/Å, vector RMSE=0.981250, Fmax=0.261719 eV/Å, energy error=-307.859 meV/atom.
- **CALCULATED:** `mp-1014111-0-9` (mp-1014111, slab, 4 atoms): component RMSE=0.560242 eV/Å, vector RMSE=0.970368, Fmax=0.113466 eV/Å, energy error=-320.043 meV/atom.
- **CALCULATED:** `mp-1014111-0-2` (mp-1014111, slab, 4 atoms): component RMSE=0.543381 eV/Å, vector RMSE=0.941164, Fmax=0.051531 eV/Å, energy error=-316.045 meV/atom.
- **CALCULATED:** `mp-1014111-0-11` (mp-1014111, slab, 4 atoms): component RMSE=0.540616 eV/Å, vector RMSE=0.936374, Fmax=0.042541 eV/Å, energy error=-310.489 meV/atom.

## Duplicate sensitivity

- **VERIFIED:** The earlier audit found no within-test exact-fingerprint duplicate groups and no cross-split near-duplicate candidates under its documented screening threshold.
- **CALCULATED:** The duplicate-aware test aggregate is identical to the original aggregate because there are no test records to collapse. No test configuration was removed or reweighted.
- **INTERPRETATION:** Within-train or within-validation duplicate fingerprints do not directly affect this test aggregate, but their provenance remains relevant to future training analysis.

## Error interpretation

- **INTERPRETATION:** Errors are not summarized by a single component metric alone; component RMSE, vector-error RMSE, force-magnitude error, and direction error are reported separately.
- **RECOMMENDATION:** Use the per-configuration table and force-regime plots for subsequent scientific diagnosis; do not treat the aggregate as a universal Ni potential validation result because the test is one held-out slab group.
