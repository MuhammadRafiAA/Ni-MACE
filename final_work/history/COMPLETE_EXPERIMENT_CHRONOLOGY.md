# Complete experiment chronology

| ID | Source | Dataset/split | Parameters/results | Outcome |
|---|---|---|---|---|
| HIST-EXPLORATION | notebook cells 1–62, 105 | MPtrj samples/partial JSON | acquisition/filtering/geometry exploration; exact full inputs not always recorded | exploratory; cell 105 interrupted |
| HIST-DRY-36 | notebook cells 63–99, 79/88 | 36-config subset, 28/4/4, seed 42 | label/key correction; dry runs | no verified trained model |
| HIST-BASELINE-67-14-15 | notebook cell 140; baseline logs/traceability | 67/14/15; mp grouping not specified | 32x0e, r_max 5, 2 interactions, correlation 3, batch 2, lr .01, float64 CPU, force weight 100, 50 epochs | epoch-44 selected; historical baseline; metrics recorded as 276.7/80.1 test in traceability |
| HIST-GROUP-V2-123 | notebook cell 151; `artifacts/logs/*group_v2*` | 53/7/36; valid mp-23, test mp-1014111 | hidden irreps 32x0e+32x1o+32x2e+32x3o, r_max 5, 8 radial basis, max_L 3, correlation 3, 2 interactions, batch 2, lr .01, energy:force 1:100, seed 123, CPU float64 | 50 epochs completed; epoch-1 exported/compiled; validation force degenerate; test 354.1 meV/atom and 572.6 meV/A |
| HIST-DEMONSTRATOR | `run_demonstrator.py` and `outputs/*` | historical 36 test | CPU inference only | finite predictions and Plotly output verified |
| NEW-GATE-20261207 | this project execution | no new split | gate assessment only; historical test excluded from selection | **blocked; no new training run claimed** |
