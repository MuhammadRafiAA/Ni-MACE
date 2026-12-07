# Slab classification report

The full JSON was scanned with a custom incremental top-level JSON parser. It processed **1580395 configurations across 145923 material keys**, including **96 pure-Ni configurations across 6 material IDs**. It did not load the full 12 GB file into memory.

Classification uses evidence from the structure lattice and fractional coordinates: circular empty gaps along each lattice direction are converted to Angstroms. `Slab candidate` requires a largest empty gap >=4.0 A, gap/in-plane median >=0.75, and gap fraction >=0.20. This is a screening classifier, not a DFT surface-proof. Anisotropic cells without a qualifying gap are `Ambiguous`; structures without valid geometry are `Invalid`; remaining periodic structures are `Bulk`.

Across the streamed full JSON: **96 Ni records**, **75 slab candidates**, **21 bulk**, **0 ambiguous**, **0 invalid**. The catalog also includes Ni records read from the five available dataset ZIPs, which may duplicate full-JSON records and are kept separately by source.

Historical `mp-1014111` and `mp-1094136` IDs are not considered independent merely because a structure passes the geometric screen.
