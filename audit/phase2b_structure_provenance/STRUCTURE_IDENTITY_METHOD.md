# Structure identity method

Read-only inputs: `C:\Users\Asus\Downloads\MPtrj_2022.9_full-001.json`, `C:\Users\Asus\Downloads\MPtrj_dataset-20261206T215404Z-1-006.zip`, historical EXTXYZ files, and discovery catalog. Full JSON parsed incrementally with raw_decode.

Canonical data: element symbols, atom count, source lattice matrix, fractional coordinates wrapped to [0,1), periodic comparison, labels and source IDs. Atom ordering and global translation are normalized by trying same-species anchor translations and greedy minimum-image assignment. No arbitrary rotation and no unimodular/equivalent-cell transform are applied, preserving surface orientation.

Direct cell tolerance: 5e-4 A. `EXACT` requires RMS and maximum displacement <= 1e-05 A. `NEAR` requires both <= 0.02 A. This is conservative; non-match is not proof of physical independence. Greedy assignment is not a complete symmetry solver.
