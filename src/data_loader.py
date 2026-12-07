"""Load and validate the final Ni EXTXYZ splits without reading the 12 GB JSON."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import numpy as np
from ase import Atoms
from ase.io import read


def load_structures(path: str | Path) -> list[Atoms]:
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    structures = read(str(path), index=":")
    if not isinstance(structures, list):
        structures = [structures]
    validate_structures(structures, path)
    return structures


def validate_structures(structures: Iterable[Atoms], source: str | Path = "") -> None:
    structures = list(structures)
    if not structures:
        raise ValueError(f"No structures found in {source}")
    for index, atoms in enumerate(structures):
        if len(atoms) == 0:
            raise ValueError(f"Empty structure at index {index} in {source}")
        if "REF_energy" not in atoms.info:
            raise ValueError(f"Missing REF_energy at index {index} in {source}")
        if "REF_forces" not in atoms.arrays:
            raise ValueError(f"Missing REF_forces at index {index} in {source}")
        forces = np.asarray(atoms.arrays["REF_forces"], dtype=float)
        if forces.shape != (len(atoms), 3):
            raise ValueError(f"Invalid force shape {forces.shape} at index {index}")
        if not np.isfinite(float(atoms.info["REF_energy"])) or not np.isfinite(forces).all():
            raise ValueError(f"Non-finite reference label at index {index}")


def load_final_splits(data_dir: str | Path) -> dict[str, list[Atoms]]:
    data_dir = Path(data_dir)
    split_dir = data_dir / "training_v2"
    return {
        name: load_structures(split_dir / f"Ni_{name}.extxyz")
        for name in ("train", "valid", "test")
    }


def structure_metadata(atoms: Atoms) -> dict:
    forces = np.asarray(atoms.arrays["REF_forces"], dtype=float)
    return {
        "config_id": atoms.info.get("config_id", "unknown"),
        "mp_id": atoms.info.get("mp_id", "unknown"),
        "domain": atoms.info.get("domain", "unknown"),
        "n_atoms": len(atoms),
        "formula": atoms.get_chemical_formula(),
        "energy_eV": float(atoms.info["REF_energy"]),
        "fmax_eV_A": float(np.linalg.norm(forces, axis=1).max()),
    }
