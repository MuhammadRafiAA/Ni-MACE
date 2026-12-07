# Split design and gate result

Historical split (preserved): train 53, validation 7 (`mp-23` only), test 36 (`mp-1014111` only).

The validation set is monatomic bulk Ni and nearly force-free, while the historical test is a nonzero-force slab group. No independent nonzero-force slab group is available for validation. Therefore a defensible new checkpoint-selection split cannot be formed from the available data without consuming the historical test or manufacturing a misleading split. No new model-selection training was run.

Recommended future design: obtain or verify multiple provenance-traceable slab groups; freeze a group-aware train/validation/test manifest; select checkpoints on slab force metrics and retain bulk as secondary coverage.
