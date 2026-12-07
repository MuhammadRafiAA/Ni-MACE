# Training and Reproducibility

## Environment

- Python: 3.12.10
- PyTorch: 2.14.1+cpu
- MACE: 0.3.17
- ASE: 3.30.0
- NumPy: 2.5.5
- Device: CPU; CUDA unavailable
- Dataset precision: float64

## Actual training command

The following command was executed from the project root (paths shown in the command are the run-time paths):

```powershell
.\.venv\Scripts\mace_run_train.exe `
  --name Ni_local_auto_20261207T `
  --work_dir final_work\training\LOCAL_AUTO_20261207T `
  --train_file data\training_v2\Ni_train.extxyz `
  --valid_file data\training_v2\Ni_valid.extxyz `
  --energy_key REF_energy --forces_key REF_forces --E0s average `
  --device cpu --default_dtype float64 --model MACE `
  --r_max 5.0 --num_radial_basis 8 --num_cutoff_basis 5 `
  --max_ell 3 --max_L 3 --correlation 3 --num_interactions 2 `
  --hidden_irreps 32x0e+32x1o+32x2e+32x3o `
  --avg_num_neighbors 2.2264150943 --compute_avg_num_neighbors false `
  --batch_size 2 --valid_batch_size 7 --lr 0.01 --weight_decay 5e-7 `
  --energy_weight 1 --forces_weight 100 --loss weighted --clip_grad 10 `
  --scheduler ExponentialLR --lr_scheduler_gamma 0.9993 `
  --max_num_epochs 50 --patience 2048 --seed 123 `
  --eval_interval 1 --keep_checkpoints --save_all_checkpoints --save_cpu
```

The initial smoke attempt failed because E0s was omitted. The retry added `--E0s average` and exited 0. The full run exited 0.

## Data and artifacts

- Train: `data/training_v2/Ni_train.extxyz`
- Validation: `data/training_v2/Ni_valid.extxyz`
- Historical test: `data/training_v2/Ni_test.extxyz` (not supplied during training)
- Run directory: `final_work/training/LOCAL_AUTO_20261207T/`
- Final checkpoint: `checkpoints/Ni_local_auto_20261207T_run-123_epoch-49.pt`
- Exported model: `checkpoints/Ni_local_auto_20261207T_run-123.model`
- Compiled model: `Ni_local_auto_20261207T_compiled.model` (run root; MACE exported this artifact outside `checkpoints/`)
- Training log: `training.log` and `logs/Ni_local_auto_20261207T_run-123.log`
- Manifest: `RUN_MANIFEST.txt`
- Results: `FINAL_RESULTS.txt`

## One-time test evaluation

The test was evaluated only after epoch 49 was fixed:

```powershell
.\.venv\Scripts\mace_eval_configs.exe `
  --configs data\training_v2\Ni_test.extxyz `
  --model final_work\training\LOCAL_AUTO_20261207T\checkpoints\Ni_local_auto_20261207T_run-123.model `
  --output final_work\training\LOCAL_AUTO_20261207T\historical_test_evaluation.extxyz `
  --device cpu --default_dtype float64 --batch_size 2
```

Inference output contains `MACE_energy` and `MACE_forces`. Test RMSE is 159.758615 meV/atom energy and 573.367850 meV/A forces.

## Reproducibility caveats

The validation split is bulk and nearly force-free. Scheduler and patience were not part of the original historical baseline specification; this run used ExponentialLR and selected the final epoch without test-based selection. GPU/VRAM compatibility was not tested.
