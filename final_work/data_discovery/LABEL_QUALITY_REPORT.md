# Label quality report

For the full JSON Ni records, the catalog records whether energy and force keys exist and whether values are finite. Candidate slab counts: **75 total**, **75 with finite energy and forces**, **75 with at least one force component magnitude >1e-8 eV/A**.

The MPtrj-derived notebook and local pipeline use energy in eV and forces in eV/A; raw JSON key conventions are recorded per row. This audit does not silently convert labels. Records with missing/nonfinite labels remain in the catalog but are not eligible for validation. Very close atoms, force outliers, and energy outliers are retained for review; no automatic deletion was performed.

A unit-definition caveat remains: the raw JSON itself does not include a complete unit schema in every record. The stated units therefore rely on the MPtrj/ASE workflow convention documented in the notebook; this is recorded as provenance, not independently recalculated.
