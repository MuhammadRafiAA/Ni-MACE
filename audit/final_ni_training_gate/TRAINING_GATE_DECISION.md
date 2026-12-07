# Training gate decision

## **BLOCKED**

The Ni structures and labels in the historical EXTXYZ splits are readable and finite, and the data-derived neighbor statistic can be calculated. However, the final gate is blocked because no slab group from discovery has been demonstrated independent of historical train/validation/test data. The existing validation is seven nearly force-free bulk structures, while the 36-configuration slab test is comparison-only and cannot be reused for tuning.

Concrete blockers:
1. Zero provenance-certified independent slab validation groups.
2. Discovery JSON/ZIP views geometrically match historical structures and all six material IDs are historical.
3. Historical validation lacks representative nonzero-force slab coverage.
4. Full raw label/calculator provenance remains only partial; JSON/ZIP labels have small numerical differences.

No dataset was deleted or overwritten. No training, Colab GPU setup, batch test, checkpoint creation, or model evaluation was performed.
