# Final report

## Outcome
The historical MACE-Ni workflow was reconstructed, artifacts were inventoried and hashed, the dataset was audited, and the existing CPU demonstrator was expanded. A new training run was intentionally not started because the available data cannot support defensible validation without reusing the historical test set.

## Verified historical facts
- Historical split: 53 train / 7 validation / 36 test configurations.
- Validation is bulk-only and nearly force-free; test is the previously evaluated slab group `mp-1014111`.
- Baseline group-v2 used seed 123 and the documented 32-irrep architecture; epoch 1 was exported after training reached epoch 49.
- Historical test metrics are recorded in `evaluation/MODEL_METRICS.csv`; model loading, finite CPU inference, and prior Plotly generation passed.

## New work
Inventory, chronology, catalog, coverage, split/gate design, evaluation records, and multi-configuration demonstrator outputs are under `final_work/`. `NEW-GATE-20261207` is a preserved blocked experiment record, not a training success.

## Limitations
No broad Ni transferability claim is supported. No new independent test result exists. Several provenance fields and the epoch-1 rationale remain unresolved.
