# Validation design options

## Option A — current historical split
Keep 53/7/36 unchanged. This is reproducible history, but validation is bulk-only and force-degenerate; it is not adequate for new slab checkpoint selection.

## Option B — group-held-out slab validation
Use a provenance-traceable slab source group not in historical train, validation, or test, with all configurations from that source group kept together. This is acceptable only after source/geometry duplicate screening and label review. The current scan found **0 candidate source IDs not equal to historical material IDs** among finite screened slab candidates, but this does not yet prove independent geometry or adequate coverage; these must be reviewed from the catalog before a PASS.

## Option C — new slab validation and new slab test
Preferred if at least two independent, verified slab groups with finite nonzero forces remain after overlap screening. Freeze both manifests before model selection.

No historical test record is reassigned to validation. No random configuration split is called independent.
