# Split and Leakage Analysis

**Status:** read-only; existing split preserved

## Group overlap

| Pair | mp_id overlap | config_id overlap |
|---|---|---|
| train vs valid | none | none |
| train vs test | none | none |
| valid vs test | none | none |

**VERIFIED:** No mp_id or config_id overlap exists across the final split files.
**CALCULATED:** The split is group-separated by mp_id, but the train/test groups are domain-specific rather than randomly representative.

## Representativeness

| Split | Groups | Domain composition |
|---|---|---|
| train | ['mp-1008728', 'mp-10257', 'mp-1094136', 'mp-1246134'] | {'slab': 39, 'bulk': 14} |
| valid | ['mp-23'] | {'bulk': 7} |
| test | ['mp-1014111'] | {'slab': 36} |

**VERIFIED:** Validation is mp-23 only, monatomic bulk Ni; test is mp-1014111 only, slab Ni4/Ni2; train includes dominant mp-1094136 slab group plus bulk groups.
**INTERPRETATION:** Validation is not scientifically representative of the slab force-prediction task and can produce misleading model-selection signals.
**UNVERIFIED:** Trajectory-level correlation beyond mp_id cannot be proven from the available metadata alone.
**RECOMMENDATION:** Before retraining, define an independent validation design that includes slab groups and document whether any related trajectories are intentionally held out.
