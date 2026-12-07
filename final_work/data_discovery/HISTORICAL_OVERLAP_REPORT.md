# Historical overlap report

Historical files checked: `data/Ni_bulk_slab.extxyz`, `data/training_v2/Ni_train.extxyz`, `data/training_v2/Ni_valid.extxyz`, and `data/training_v2/Ni_test.extxyz`. Candidate records were compared by original `config_id`, shared `mp_id`, and source/geometry fields.

- Candidate records in combined catalog: **192** (full JSON plus ZIP views; ZIP duplicates are intentionally retained).
- Exact original-ID overlaps: **96** rows, all from the ZIP-derived view. The 96 full-JSON rows have an empty `config_id` in the source and therefore cannot be tested by exact configuration ID.
- Missing candidate configuration IDs: **96** full-JSON rows; these are unresolved for exact-ID matching and are not assumed independent.
- Shared historical material IDs: **192** rows. The six candidate `mp_id` values are exactly the six IDs present in the historical Ni files (`mp-1008728`, `mp-1014111`, `mp-10257`, `mp-1094136`, `mp-1246134`, and `mp-23`). Shared `mp_id` is a provenance warning, not a geometry equivalence proof.
- No candidate with exact historical ID, shared historical source ID, or unresolved identity is eligible as new validation.

The earlier historical test group `mp-1014111` remains comparison-only. Candidates from shared historical source groups are not treated as independent. Near-duplicate screening is represented by geometry groups in `PROVENANCE_AND_GROUP_INDEPENDENCE.csv`; unresolved matches remain excluded rather than forced into a clean split.
