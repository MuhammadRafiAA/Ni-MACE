"""CPU inference with a recovered MACE model."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from ase import Atoms
from mace.calculators import MACECalculator


def load_calculator(model_path: str | Path) -> MACECalculator:
    model_path = Path(model_path)
    if not model_path.is_file():
        raise FileNotFoundError(model_path)
    return MACECalculator(model_paths=str(model_path), device="cpu")


def predict_structure(atoms: Atoms, calculator: MACECalculator) -> dict:
    reference_energy = float(atoms.info["REF_energy"])
    reference_forces = np.asarray(atoms.arrays["REF_forces"], dtype=float).copy()

    predicted_atoms = atoms.copy()
    predicted_atoms.calc = calculator
    predicted_energy = float(predicted_atoms.get_potential_energy())
    predicted_forces = np.asarray(predicted_atoms.get_forces(), dtype=float).copy()

    if predicted_forces.shape != reference_forces.shape:
        raise ValueError(
            f"Force shape mismatch: predicted={predicted_forces.shape}, "
            f"reference={reference_forces.shape}"
        )
    if not np.isfinite(predicted_energy) or not np.isfinite(predicted_forces).all():
        raise ValueError("MACE returned non-finite energy or forces")

    return {
        "atoms": atoms,
        "reference_energy": reference_energy,
        "reference_forces": reference_forces,
        "predicted_energy": predicted_energy,
        "predicted_forces": predicted_forces,
    }
