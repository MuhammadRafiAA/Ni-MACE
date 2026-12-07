# Ni final split summary

| Split | Configurations | Decisions | Groups | Bulk | Slab |
|---|---:|---|---|---:|---:|
| Train | 53 | ACCEPT_TRAIN | mp-1008728, mp-10257, mp-1094136, mp-1246134 | 14 | 39 |
| Validation | 7 | ACCEPT_VALIDATION (historical only) | mp-23 | 7 | 0 |
| Test | 36 | TEST_COMPARISON_ONLY | mp-1014111 | 0 | 36 |

The historical test remains excluded from training, tuning, checkpoint selection, and hyperparameter determination. The validation split is label-valid but scientifically nonrepresentative for slab-force selection. No new split was created. Discovery candidates are held for provenance and are not assigned to any split.
