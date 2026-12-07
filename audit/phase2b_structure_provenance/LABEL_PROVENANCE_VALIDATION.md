# Label provenance validation

## JSON/ZIP matched-label results

All **96** JSON/ZIP geometry matches were `EXACT` under the documented structural tolerance. Maximum geometry RMS displacement was **1.317e-15 A**; maximum atom displacement was **2.385e-15 A**; maximum direct-cell difference was **0.000160 A**.

Energy values were available for all matches after handling raw JSON aliases `uncorrected_total_energy`/`corrected_total_energy` and `force` as well as ZIP `energy`/`forces`. Maximum absolute energy difference was **0.00638782** in the source energy units. Maximum force-component difference was **0.01714744** in the source force units. These differences are small but not identically zero; source serialization/rounding or reference-field conventions may account for them. The raw record does not provide a complete calculator/unit certificate.

## Property status

- **Finite energy/force:** PARTIALLY VERIFIED by numeric source screening and catalog flags.
- **Energy units:** PARTIALLY VERIFIED by MPtrj/ASE project convention as eV; raw per-record unit metadata is incomplete.
- **Energy meaning:** PARTIALLY VERIFIED as total energy for the full JSON `uncorrected_total_energy` field; the ZIP `energy` field agrees numerically within the matched differences. Per-atom fields also exist in JSON and must not be substituted silently.
- **Force units:** PARTIALLY VERIFIED by MPtrj/ASE project convention as eV/A; raw per-record unit metadata is incomplete.
- **Force shape/atom count:** VERIFIED for the matched records used here; geometry and force arrays have consistent atom counts in the comparison output.
- **Calculator provenance:** UNKNOWN from the reviewed source records.
- **Outliers/physical validity:** UNKNOWN; finiteness does not establish physical correctness or absence of outliers.

Payload hashes are serialization hashes, not physical identity. They can differ because of source-specific metadata, key ordering, precision, omitted/default fields, or different label field names.
