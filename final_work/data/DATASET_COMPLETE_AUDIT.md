# Dataset complete audit

Generated from all four preserved EXTXYZ files. The main file has 96 configurations and the historical split is 53 train / 7 validation / 36 test. Labels were checked for finiteness; no source file was changed.

The available metadata support a coarse `bulk`/`slab` field where present, but do not establish orientation, termination, layer count, vacuum thickness, relaxation status, or trajectory lineage. Exact duplicate screening and cross-split geometry screening are documented in the prior read-only audit (`audit/DATASET_INTEGRITY.md`); its result was no cross-split near-duplicate candidate under its stated screening threshold, with within-split fingerprint matches retained as provenance concerns.

The 36 test configurations, including `mp-1014111`, are historical-only because they were already evaluated.
