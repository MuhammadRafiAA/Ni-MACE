"""Repeatable local environment smoke test for the MACE Ni project."""

from __future__ import annotations

import argparse
import importlib
import math
from pathlib import Path


REQUIRED_MODULES = {
    "torch": "torch",
    "mace": "mace",
    "ase": "ase",
    "numpy": "numpy",
    "scipy": "scipy",
    "pandas": "pandas",
    "matplotlib": "matplotlib",
    "plotly": "plotly",
    "tqdm": "tqdm",
    "yaml": "yaml",
    "packaging": "packaging",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=Path, help="Optional MACE model to test")
    args = parser.parse_args()

    print("=== IMPORT TEST ===")
    modules = {}
    for label, module_name in REQUIRED_MODULES.items():
        modules[label] = importlib.import_module(module_name)
        print(f"{label}: {getattr(modules[label], '__version__', 'imported')}")

    torch = modules["torch"]
    print(f"torch.cuda.is_available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        raise RuntimeError("CUDA is available unexpectedly for the CPU-only environment")

    print("\n=== ASE TEST ===")
    from ase import Atoms

    atoms = Atoms("Ni2", positions=[[0.0, 0.0, 0.0], [2.49, 0.0, 0.0]])
    atoms.center(vacuum=5.0)
    assert len(atoms) == 2
    assert atoms.get_chemical_formula() == "Ni2"
    assert all(math.isfinite(float(value)) for value in atoms.get_positions().ravel())
    print(f"formula: {atoms.get_chemical_formula()}")
    print(f"positions shape: {atoms.get_positions().shape}")
    print("ASE smoke test: PASS")

    if args.model:
        print("\n=== MODEL TEST ===")
        from mace.calculators import MACECalculator

        if not args.model.exists():
            raise FileNotFoundError(args.model)
        calculator = MACECalculator(model_paths=str(args.model), device="cpu")
        atoms.calc = calculator
        energy = float(atoms.get_potential_energy())
        forces = atoms.get_forces()
        assert math.isfinite(energy)
        assert forces.shape == (len(atoms), 3)
        assert all(math.isfinite(float(value)) for value in forces.ravel())
        print(f"model: {args.model}")
        print(f"energy: {energy:.8f} eV")
        print(f"forces shape: {forces.shape}")
        print("MACE model smoke test: PASS")
    else:
        print("\nMACE model smoke test: PENDING (no model path supplied)")

    print("\nALL REQUESTED ENVIRONMENT TESTS: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
