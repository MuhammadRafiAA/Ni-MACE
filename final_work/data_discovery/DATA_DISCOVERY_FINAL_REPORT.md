# Data discovery final report

## Executive result
The full dataset was scanned incrementally without loading 12 GB into RAM. The scan processed **1580395 configurations**, **145923 top-level material IDs**, and found **96 pure-Ni configurations across 6 material IDs**. The geometric screen found **75 slab candidates** in the full JSON, of which **75 have finite energy and forces** and **75 have nonzero force atoms**.

The result is **TRAINING GATE BLOCKED**, not because no slab-like records exist, but because independent validation provenance and geometry have not yet been proven sufficiently to authorize retraining.

## Required numbered answers

1. **Ni configurations found:** 96 in the full JSON scan; ZIP-derived Ni rows are additionally cataloged by source.
2. **Slab candidates:** 75 full-JSON records under the stated vacuum-gap screen.
3. **Slabs with verified provenance:** **0 certified as independent for training** at this gate. They are candidates requiring review, not automatically verified groups.
4. **Independent groups:** **0 approved groups** at this gate. Apparent nonhistorical IDs are not sufficient evidence by themselves.
5. **Valid finite nonzero-force configurations:** 75 screened slab candidates in the full JSON.
6. **Exact/near duplicates against historical data:** 96 exact-ID overlaps in the ZIP-derived view; the 96 full-JSON rows lack `config_id` and are unresolved for exact-ID matching. All 192 catalog rows share one of the six historical `mp_id` values. Geometry-group flags and unresolved cases are in `PROVENANCE_AND_GROUP_INDEPENDENCE.csv`.
7. **Independent slab validation group available:** **Not yet established.**
8. **Gate:** **BLOCKED**.
9. **Precise deficiency:** every candidate belongs to a historical material ID, half of the full-JSON rows lack a configuration ID for exact matching, source/trajectory independence and geometry independence are not certified, raw label units require convention-based confirmation, the historical slab test cannot be reused, and the available archive set is incomplete (five found versus six expected).
10. **Recommended split/training plan:** no training plan is authorized. First certify one or more nonhistorical slab source groups, freeze validation/test manifests, then write a pre-registered CPU training plan.

## Reproducibility
Run with:
```powershell
.\.venv\Scripts\python.exe <audit-script>
```
The audit script used ZIP directory/member inspection and a custom incremental JSON parser. It did not execute the notebook, modify any historical artifact, or run MACE training.
