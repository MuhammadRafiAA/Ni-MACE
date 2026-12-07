# Existing Training Configuration

## Baseline identity

- Run: `Ni_bulk_slab_group_v2_run-123`
- MACE version: `0.3.17`
- Device: CPU
- Default dtype: float64
- Seed: 123
- Train/validation/test: 53 / 7 / 36 configurations
- Labels: `REF_energy`, `REF_forces`

## Model and optimization

| Parameter | Verified value |
|---|---|
| Model | MACE |
| Cutoff | `r_max=5.0 Å` |
| Radial basis | Bessel; 8 radial basis functions; 5 cutoff basis functions |
| Hidden irreps | `32x0e+32x1o+32x2e+32x3o` |
| Max angular order | `max_L=3` |
| Correlation | 3; two interaction layers |
| Batch size | 2 |
| Optimizer | Adam |
| Learning rate | 0.01 |
| Weight decay | `5e-7` |
| Loss | WeightedEnergyForcesLoss |
| Energy/force weights | 1 / 100 |
| Gradient clipping | tolerance 10 |
| Epoch limit | 50; log reaches epochs 0–49 |
| E0s | average, calculated from training data |

## Checkpoint and export

**VERIFIED:** The log records `Ni_bulk_slab_group_v2_run-123_epoch-1.pt` being loaded after training, followed by export and compilation.

**VERIFIED:** The retained epoch-1 checkpoint, log-path exported model, root demonstrator model, and compiled model are preserved separately.

**CALCULATED:** The root demonstrator model and log-path exported model have different hashes but identical predictions on the complete 36-configuration test split. This supports functional equivalence for that test set, not byte identity with the checkpoint.

## Important limitation

The seven validation structures are monatomic bulk Ni with nearly zero forces. Their validation force metric is therefore not a meaningful slab-force selection criterion.
