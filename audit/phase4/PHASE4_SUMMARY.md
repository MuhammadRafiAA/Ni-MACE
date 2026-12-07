# Phase 4 Summary

## Main coverage gaps

**VERIFIED:** The current dataset is elemental Ni only, with 53 training, 7 validation, and 36 previously evaluated test configurations.

**VERIFIED:** Training is dominated by one slab group (`mp-1094136`), validation is one monatomic bulk group (`mp-23`), and the previous test is one slab group (`mp-1014111`).

**VERIFIED:** Validation contains effectively zero forces, while the previous test contains only nonzero-force slabs. This makes the current validation set unsuitable for slab checkpoint selection.

**UNRESOLVED:** Orientation, termination, layer count, vacuum thickness, trajectory lineage, and relaxation status are not sufficiently represented in the available metadata.

## Can the current data support meaningful slab validation?

**CONCLUSION:** Not defensibly under the current split. The current data contain slab training and a previously evaluated slab group, but no independent slab validation group. The old test group must not be reused for future development while retaining its status as an independent test.

## Additional data required

**RECOMMENDATION:** Find or generate multiple independent, provenance-traceable Ni slab groups with meaningful nonzero-force configurations across relevant geometry and force regimes. Preserve a documented bulk subset, but do not use bulk-only near-zero-force validation.

This requirement may be satisfied by existing DFT data if lineage and labels are verifiable. New DFT calculations are required only for coverage that cannot be found in existing data.

## Future split strategy

**RECOMMENDATION:** Keep complete groups and correlated trajectories together. Use independent slab groups for validation and final testing, with at least one slab group in validation and preferably at least two in final testing. Freeze the final test manifest before model selection.

The current 53/7/36 split remains unchanged as a historical baseline.

## Minimum defensible next experiment

1. Locate and audit additional existing slab groups.
2. Resolve provenance and structural metadata.
3. Construct and freeze a group-aware split with meaningful slab validation.
4. Reproduce the baseline as a separate, uniquely named experiment.
5. Predeclare group-wise force, direction, magnitude, and energy metrics.
6. Preserve all checkpoints and selection history.

No new training configuration is proposed before these requirements are met.

## Decisions requiring user approval

- Whether to search approved locations for additional existing DFT data.
- Whether new DFT calculations are permitted if existing data are insufficient.
- Which verified groups may be designated for future validation and final testing.
- Whether the previously evaluated `mp-1014111` group is permanently excluded from future development.
- Authorization to begin a new training experiment after the data and split gates pass.

## Status labels

- **VERIFIED:** Based on the completed forensic and dataset audits.
- **CALCULATED:** Derived from the existing working EXTXYZ statistics.
- **RECOMMENDATION:** Proposed scientific design choice, not performed.
- **UNRESOLVED:** Requires additional provenance or data investigation.

No datasets, models, checkpoints, notebooks, splits, scripts, or existing outputs were modified.
