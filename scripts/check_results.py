"""Check the tutorial's eight-atom, fixed-cell silicon exercise.

Requires ASE only for reading actual extxyz outputs. --self-test uses
synthetic data and the Python standard library; it does not run MACE.
"""
import argparse
import json
import math
import sys
import unittest
from dataclasses import dataclass, replace


@dataclass
class Snapshot:
    symbols: tuple
    cell: tuple
    pbc: tuple
    energy: float
    forces: tuple
    positions: tuple


def load_snapshot(path):
    from ase.io import read
    atoms = read(path, index=-1, format="extxyz")
    # Fail explicitly if the documented Janus fields are absent.
    return Snapshot(
        tuple(atoms.get_chemical_symbols()),
        tuple(tuple(map(float, row)) for row in atoms.cell),
        tuple(bool(x) for x in atoms.pbc),
        float(atoms.info["mace_mp_energy"]),
        tuple(tuple(map(float, row)) for row in atoms.arrays["mace_mp_forces"]),
        tuple(tuple(map(float, row)) for row in atoms.positions),
    )


def valid_vectors(rows, count):
    return len(rows) == count and all(
        len(row) == 3 and all(math.isfinite(x) for x in row)
        for row in rows
    )


def verify(before, after):
    """Return a JSON-compatible report; no numerical reference is assumed."""
    errors = []
    maxima = []
    expected_cell = ((5.43, 0., 0.), (0., 5.43, 0.), (0., 0., 5.43))
    for label, state in (("before", before), ("after", after)):
        if state.symbols != ("Si",) * 8:
            errors.append(f"{label}: expected eight silicon atoms")
        if state.pbc != (True, True, True):
            errors.append(f"{label}: expected three periodic axes")
        if not valid_vectors(state.cell, 3) or any(
            abs(x - y) > 1e-6
            for a, b in zip(state.cell, expected_cell)
            for x, y in zip(a, b)
        ):
            errors.append(f"{label}: expected unchanged cubic 5.43 A cell")
        if not valid_vectors(state.positions, 8):
            errors.append(f"{label}: invalid positions")
        if not math.isfinite(state.energy):
            errors.append(f"{label}: nonfinite energy")
        if valid_vectors(state.forces, 8):
            maxima.append(max(math.hypot(*row) for row in state.forces))
        else:
            errors.append(f"{label}: missing or invalid force vectors")
            maxima.append(None)

    if math.isfinite(before.energy) and math.isfinite(after.energy):
        if not after.energy < before.energy - 1e-8:
            errors.append("energy did not decrease")
    if maxima[0] is not None and maxima[0] <= 0.05:
        errors.append("initial force not above target; verify input perturbation")
    if maxima[1] is not None and maxima[1] > 0.05 + 1e-6:
        errors.append("final maximum force exceeds convergence threshold")

    def finite_or_none(value):
        return value if value is not None and math.isfinite(value) else None

    return {
        "status": "FAIL" if errors else "PASS",
        "energy_before_eV": finite_or_none(before.energy),
        "energy_after_eV": finite_or_none(after.energy),
        "max_force_before_eV_per_A": finite_or_none(maxima[0]),
        "max_force_after_eV_per_A": finite_or_none(maxima[1]),
        "errors": errors,
        "scope": "Workflow invariants only; not scientific model validation.",
    }


class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.before = Snapshot(
            ("Si",) * 8, ((5.43, 0., 0.), (0., 5.43, 0.), (0., 0., 5.43)),
            (True, True, True), -40., ((0.2, 0., 0.),) * 8,
            ((0., 0., 0.),) * 8,
        )
        self.after = replace(self.before, energy=-41., forces=((0.01, 0., 0.),) * 8)

    def test_pass(self):
        self.assertEqual(verify(self.before, self.after)["status"], "PASS")

    def test_unconverged(self):
        self.assertEqual(verify(self.before, replace(self.after, forces=self.before.forces))["status"], "FAIL")

    def test_energy_increase(self):
        self.assertEqual(verify(self.before, replace(self.after, energy=-39.))["status"], "FAIL")

    def test_changed_cell(self):
        self.assertEqual(verify(self.before, replace(self.after, cell=((6., 0., 0.), *self.after.cell[1:])))["status"], "FAIL")

    def test_wrong_species(self):
        self.assertEqual(verify(self.before, replace(self.after, symbols=("C",) * 8))["status"], "FAIL")

    def test_nonfinite(self):
        report = verify(self.before, replace(self.after, energy=float("nan")))
        self.assertEqual(report["status"], "FAIL")
        json.dumps(report, allow_nan=False)

    def test_nonfinite_forces(self):
        self.assertEqual(verify(self.before, replace(self.after, forces=((float("inf"), 0., 0.),) * 8))["status"], "FAIL")

    def test_missing_forces(self):
        self.assertEqual(verify(self.before, replace(self.after, forces=()))["status"], "FAIL")

    def test_no_initial_perturbation(self):
        self.assertEqual(verify(replace(self.before, forces=self.after.forces), self.after)["status"], "FAIL")

    def test_nonperiodic(self):
        self.assertEqual(verify(self.before, replace(self.after, pbc=(True, False, True)))["status"], "FAIL")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", nargs="?", default="silicon-before.extxyz")
    parser.add_argument("after", nargs="?", default="silicon-after.extxyz")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(VerifierTests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    try:
        report = verify(load_snapshot(args.before), load_snapshot(args.after))
    except Exception as exc:
        report = {"status": "FAIL", "errors": [f"{type(exc).__name__}: {exc}"]}
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
