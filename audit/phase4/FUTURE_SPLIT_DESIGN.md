# Phase 4 — Future Split Design

## Status of the existing split

**VERIFIED:** The current 53/7/36 split remains untouched and valid as a historical evaluation record.

**RECOMMENDATION:** Because the previous test group influenced this design discussion, `mp-1014111` must be marked **previously evaluated** for future development. It should not be treated as an untouched test set for selecting models or tuning procedures.

## Proposed group-aware design

Assign complete source groups, trajectories, or structure families to exactly one role:

1. **Training groups:** used for fitting only.
2. **Validation groups:** used for checkpoint/model-selection decisions.
3. **Final test groups:** held back until all development decisions are frozen.

**RECOMMENDATION:** Every validation and final-test role should contain slab groups with meaningful nonzero forces. Each should also contain more than one independent group whenever the data supply permits.

## Minimum defensible group counts

**RECOMMENDATION:** A minimally defensible future design should target:

- at least 3 independent slab groups for training;
- at least 1 independent slab group for validation;
- at least 2 independent slab groups for final testing;
- at least one bulk group or documented bulk subset in training;
- force-regime coverage in both slab validation and test.

These are design minimums, not claims that the current dataset satisfies them. More groups are required for uncertainty estimates or claims across multiple surface families.

**LIMITATION:** The current working dataset has only three slab groups if the previously evaluated test group is counted: training `mp-1094136`, previous test `mp-1014111`, and no slab validation group. It therefore cannot support this proposed design without additional existing data or new DFT data.

## Stratification within group constraints

**RECOMMENDATION:** After group assignment, inspect the distribution of:

- atom count;
- energy per atom;
- DFT force magnitude and Fmax;
- cell and geometry descriptors;
- relaxed versus perturbed status.

Use these descriptors to assess balance, but never split correlated frames from the same trajectory across roles.

## Suggested role assignment logic

The exact future group IDs require new data discovery and user approval. The defensible logic is:

- reserve newly identified independent slab groups for final testing;
- reserve different newly identified slab groups for validation;
- train on remaining eligible slab groups plus documented bulk data;
- keep `mp-1014111` labeled as previously evaluated and exclude it from selection decisions;
- do not assign roles until trajectory and structure-family lineage is resolved.

**UNVERIFIED:** No concrete new group IDs or orientations are proposed because they are not present in the verified metadata.

## Validation criteria

**RECOMMENDATION:** Model selection should require a predeclared primary metric set including component force RMSE, vector force error, force-magnitude error, direction error above a declared force threshold, and energy error per atom. Report each slab group separately as well as pooled results.

**RECOMMENDATION:** A validation design is not acceptable if its force error is dominated by near-zero-force bulk structures or if a single group is the only evidence for a broad claim.

## Existing versus future test interpretation

| Dataset role | Current status | Future use |
|---|---|---|
| Current train, 53 | Existing training data | Historical baseline only until a new design is approved |
| Current validation, 7 | Bulk-only, nearly zero-force | Not adequate as sole slab validation |
| `mp-1014111`, 36 | Previously evaluated slab group | Historical test result; not independent for future development |
| New independent groups | Not yet verified | Required for future validation and final testing |
