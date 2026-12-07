# Checkpoint Forensics

**VERIFIED:** Read-only inspection of archived logs and artifact files. No checkpoint or model was modified.

## Checkpoints and exports

- **VERIFIED:** Available group-v2 artifacts matching the run prefix are listed in `CHECKPOINT_FILES.csv`. The retained `.pt` checkpoint is `Ni_bulk_slab_group_v2_run-123_epoch-1.pt`; the archive also contains the exported `.model` and compiled `.model`.
- **VERIFIED:** The log records `Saving checkpoint` at epochs 0 and 1, then records deletion of epoch 0. Later checkpoints were saved and deleted as newer checkpoints replaced them. The archive contains only the retained epoch-1 `.pt` checkpoint for this run.
- **VERIFIED:** After `Training complete`, the log explicitly records `Loading checkpoint: ./checkpoints/Ni_bulk_slab_group_v2_run-123_epoch-1.pt` and `Loaded Stage one model from epoch 1 for evaluation`.
- **VERIFIED:** The subsequent export is recorded as `checkpoints/Ni_bulk_slab_group_v2_run-123.model` and compilation as `Ni_bulk_slab_group_v2_compiled.model`.
- **CALCULATED:** The demonstrator model at `artifacts/Ni_bulk_slab_group_v2.model` and the log-path export at `artifacts/checkpoints/Ni_bulk_slab_group_v2_run-123.model` have different SHA-256 hashes but produced identical energies and forces on all 36 test configurations (maximum absolute energy difference 0; maximum absolute force difference 0). The compiled model differed only at approximately 1.1e-15 eV/Å in force components.
- **INTERPRETATION:** The log establishes operational provenance from epoch-1 checkpoint to the export path it names. Exact byte identity with the `.pt` checkpoint cannot be proven because the checkpoint and exported model use different serialization formats; prediction equivalence was verified on the complete test split.

## Metric history

- **CALCULATED:** Best logged validation energy RMSE/atom was epoch 1 (190.31 meV/atom).
- **CALCULATED:** Logged validation force RMSE was 0.00 meV/Å for every epoch because the seven validation configurations have effectively zero reference forces; therefore its ranking value is not informative for slab force generalization.
- **CALCULATED:** Epoch 1 had validation energy RMSE/atom 190.31 meV/atom. Later epochs did not improve that energy metric; the best later value was 218.08 meV/atom at epoch 20.
- **VERIFIED:** No explicit early-stopping message or patience-based stopping event appears in the archived log. Training completed normally at epoch 49.
- **UNVERIFIED:** The exact internal checkpoint-retention/selection implementation and the rationale for selecting epoch 1 are not documented in the available artifacts. The evidence is consistent with epoch 1 being selected by an export/evaluation choice, but does not establish whether an automated best-validation mechanism caused that choice.

## Scientific meaning

- **VERIFIED:** The validation force metric was structurally degenerate: the log reports 0.00 meV/Å at every epoch and the dataset audit found six of seven validation configurations below the near-zero threshold.
- **INTERPRETATION:** Even if epoch 1 was selected using validation energy, that criterion does not validate slab force generalization.
- **RECOMMENDATION:** Treat epoch 1 as the documented baseline checkpoint, not as a demonstrated optimal checkpoint. A representative group-held-out validation design is required before using checkpoint selection for scientific model comparison.
