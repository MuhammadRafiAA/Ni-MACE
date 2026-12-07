# Final Ni data filtering and pre-training audit

## Decision: **BLOCKED**

This audit used only existing Ni-focused EXTXYZ files, discovery catalogs, and Phase 2B outputs. It did not rescan the 12.19-GB JSON or process non-Ni material. Original files and historical splits remain unchanged.

### Filtering

- Historical dataset: 96 configurations, all elemental Ni (atomic number 28).
- Split: 53 train, 7 validation, 36 historical test.
- Valid historical labels: all 96 have finite `REF_energy` and `REF_forces` with force shape `(n_atoms,3)`.
- Discovery catalog: 192 source-view rows held for provenance; none admitted to training or validation.
- Non-Ni accepted: 0. Invalid/rejected historical structures: 0.

### Geometry and labels

Geometry metrics include cell, volume, PBC, vacuum-gap slab screen, minimum pair distance, and neighbor counts at 5.0 A in `NI_STRUCTURE_METRICS.csv`. Training mean neighbor count is **2.2264**. Label metrics and finite/shape checks are in `NI_LABEL_METRICS.csv`. Historical split composition is 39 slab/14 bulk train, 0 slab/7 bulk validation, and 36 slab/0 bulk test.

### Duplicate/leakage

Phase 2B found 96 JSON/ZIP exact geometry matches, 92 unique full-JSON geometry components, and 4 exact duplicate components within full JSON. Candidate-vs-historical leakage pair rows total 208; candidate source views are not new independent data. No historical split overlap was used for reassignment.

### MACE suitability

Historical labels support force training technically. Baseline architecture and data-derived neighbor statistic are recorded in `NI_TRAINING_PARAMETERS.md`. E0s remains training-data-derived average. The validation distribution is not representative of slab forces, so model selection would be scientifically weak.

### Final action

Because the independent slab validation requirement fails, the gate is **BLOCKED**. Do not prepare or run Google Colab GPU training yet. The minimum requirement is a provenance-traceable slab group outside all historical groups, with validated units and a frozen group-aware validation/test design.
