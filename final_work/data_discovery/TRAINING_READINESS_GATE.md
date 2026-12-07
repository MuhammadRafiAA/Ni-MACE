# Training readiness gate

## Decision: **BLOCKED**

The full JSON scan discovered Ni records and geometrically screened slab candidates, but the gate is not PASS yet. The scan alone does not establish that the apparent nonhistorical slab source IDs are independent geometry groups: trajectory correlation, duplicated source records across archives, and near-duplicate relationships require explicit candidate-level review. The five available dataset ZIPs are mostly split/audit views and are not proof of new data.

Evidence supporting the block:
- Historical test `mp-1014111` remains used and isolated.
- Historical training already contains slab group `mp-1094136`; shared source IDs cannot be treated as new validation.
- The raw JSON label-unit schema is not fully self-describing; compatibility relies on the documented MPtrj/ASE convention.
- Current classifier is a screening method, not sufficient alone to certify surface geometry.
- The external inventory contains only five `MPtrj_dataset*.zip` files; the expected sixth `...-001.zip` was not found.

No training was run. To move to PASS, review the finite nonzero-force slab rows, confirm at least one complete source group is not historical, resolve geometry near-duplicates, confirm units/labels, and freeze a group-aware validation/test design.
