# Phase 4 — Additional Data Requirements

## Guiding rule

**RECOMMENDATION:** The next dataset should be designed around independent structural groups and representative force regimes, not merely a larger number of configurations. Every added configuration must retain its original provenance and DFT labels.

## Required data categories

### 1. Independent slab groups

**RECOMMENDATION:** Obtain or identify multiple slab groups independent of `mp-1094136` and `mp-1014111`. At least three slab groups are needed for a minimally useful train/validation/test group design; more groups are preferable because a single held-out group cannot characterize group-to-group variability.

**UNRESOLVED:** The current metadata does not identify surface orientations or terminations. No specific orientation or termination is asserted here.

**Source requirement:** This can be satisfied either by locating existing DFT data with reliable group provenance or by new DFT calculations. New calculations are required only if suitable existing groups cannot be found.

### 2. Geometry and size diversity

**RECOMMENDATION:** Screen for variation in atom count, cell dimensions, interatomic distances, slab thickness, vacuum region, and coordination environments.

**UNRESOLVED:** The current audit does not establish the available range of slab thicknesses, vacuum widths, orientations, or terminations.

**Source requirement:** Existing data can satisfy this requirement if the provenance and structural metadata are recoverable. Otherwise new DFT structures are needed.

### 3. Relaxed and non-equilibrium configurations

**RECOMMENDATION:** Include clearly labeled relaxed structures and controlled non-equilibrium structures. Non-equilibrium data should include physically meaningful perturbations rather than arbitrary noise alone.

**Reason:** The previous test contains nonzero forces, while validation does not. A force model requires configurations away from equilibrium to learn force response.

**Source requirement:** Existing trajectories may provide this if frame lineage and DFT labels are preserved. New DFT calculations are required for missing force labels or missing non-equilibrium coverage.

### 4. Force-regime coverage

**RECOMMENDATION:** Predefine low-, medium-, and high-force bins using DFT force magnitudes and ensure every future split contains slab examples in the relevant bins. Bin boundaries should be chosen after inspecting the candidate dataset, not fabricated in advance.

**VERIFIED:** The current train reaches Fmax 4.918 eV/Å, the previous test reaches 3.030 eV/Å, and validation is effectively zero-force.

**Source requirement:** This may be satisfied by selecting existing labeled frames if sufficient coverage exists; otherwise new DFT perturbations are required.

### 5. Bulk anchoring data

**RECOMMENDATION:** Retain a documented bulk subset to preserve bulk behavior, but do not use a bulk-only validation set as the sole model-selection criterion.

**VERIFIED:** Current bulk data are present in training and validation, but validation is exclusively monatomic bulk.

**Source requirement:** Existing bulk configurations may be adequate for anchoring if their provenance and desired bulk regimes are documented. Additional DFT is needed only if important bulk distortions or volumes are absent.

## Required metadata for every configuration

**RECOMMENDATION:** Preserve or derive, without changing labels:

- stable configuration identifier;
- source/group identifier and trajectory identifier;
- split assignment rationale;
- domain label such as bulk/slab;
- atom count and composition;
- cell and periodic-boundary information;
- relaxation or perturbation status;
- DFT code/settings provenance where available;
- energy and force units;
- a checksum of the source record;
- geometry descriptors used for duplicate and near-duplicate screening.

Surface orientation, termination, layer count, and vacuum thickness should be recorded only when verified from source data. They must not be inferred from the current `domain` field.

## Acceptance screening before use

**RECOMMENDATION:** Reject or quarantine records with missing provenance, inconsistent atom ordering, missing labels, non-finite values, ambiguous units, duplicate identifiers, or unresolved label-key conversions. Run duplicate screening before split assignment.

## What must not happen

- **RECOMMENDATION:** Do not use the previously evaluated `mp-1014111` test group for future checkpoint selection or hyperparameter decisions while calling it an independent test set.
- **RECOMMENDATION:** Do not solve the validation problem by randomly moving frames across groups.
- **RECOMMENDATION:** Do not balance only by configuration count; balance by independent groups, structural regime, and force regime.
