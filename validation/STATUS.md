# Validation status

This document distinguishes observed results, planned tests, and scientific limitations.

## Target reference workflow

- Platform: Windows 11 / Ubuntu 24.04 under WSL2; x86-64; CPU.
- Python: 3.12; Janus-core: 0.9.9; model: MACE-MP-0 small (mace_mp / small).
- Input: eight-atom periodic cubic silicon cell, lattice parameter 5.43 angstrom, first atom displaced by 0.15 angstrom along x.
- Geometry optimization: fixed cell, fmax 0.05 eV/angstrom, at most 100 steps.
- Acceptance: finite total energies and forces; same eight Si atoms and periodic cell; initial maximum force above target, lower final total energy, final maximum force within target plus 1e-6 eV/angstrom; logs confirm model and convergence.

## Observed local preflight (2026-12-14, local date)

| Check | Observed result |
| --- | --- |
| WSL | Version 2, existing Ubuntu distribution |
| Ubuntu | 24.04.5 LTS |
| Python | 3.12.3 |
| Available WSL memory / disk | Approximately 14 GiB / 58 GiB at inspection |
| Logical processors visible to WSL | 22 |
| PyPI connectivity | HTTP 200 |
| Virtual environment creation | FAILED: ensurepip unavailable |
| Package query | python3-venv / python3.12-venv not installed; python3-pip not found |
| System package repair | Pending administrator approval / successful execution |
| CPU PyTorch / Janus-core installation | Not run |
| Reference single point / optimization | Not run |
| Numerical reference and performance | Not measured |

The initial remote test also had a PowerShell-to-Bash quoting problem: it attempted to create a partial virtual environment outside its intended new working directory. This is an automation issue, not a failure of the documented interactive Ubuntu commands. Do not delete an existing environment without verifying its origin and contents.

## Verifier self-test evidence

On 2026-12-14 (local date), the exact script from commit `6d7d4891efad15a308b477121b6830d03adeb00c` was downloaded into a separate validation directory and executed using Ubuntu's system Python 3.12.3:

```text
Ran 10 tests in 0.001s
OK
Exit code: 0
```

The tests cover a valid synthetic case and rejection of changed cell, energy increase, missing forces, inadequate initial force, nonfinite energy, nonfinite forces, nonperiodic boundary, lack of convergence, and wrong species. The test duration is the unit-test runner's reported duration, not an installation or simulation benchmark. Actual extxyz reading and MACE output verification remain pending.

## Release gate

- [ ] Execute the documented installation in a new virtual environment.
- [ ] Record dependency versions and exact model/checkpoint provenance.
- [ ] Run the single point and fixed-cell geometry optimization.
- [ ] Run the output verifier on actual files and review the optimizer log.
- [ ] Save sanitized results and timing with hardware and software details.
- [ ] Repeat the reference calculation from a fresh working directory.
- [ ] Review the tutorial with a beginner or record that usability testing remains pending.

The verifier's synthetic self-tests only exercise its numerical decision logic. They do not establish that Janus-core, MACE, ASE output parsing or installation work. No platform or scientific model accuracy is certified by this preflight.

## Native Windows first-pass result (2026-12-14 local date)

See [installation path audit](INSTALLATION_PATH_AUDIT.md) for the successful native Windows CPU run, resolved versions, timings and real verifier output. This is distinct from the WSL preflight table above. The native Windows calculation and actual-file verification have passed once; cold setup, checkpoint provenance, repeatability and beginner walkthrough remain open. The WSL system repair is deferred pending path selection.

## Repeatability and checkpoint evidence

A second native Windows run in a fresh working subdirectory using the same environment reproduced all four verifier values exactly and passed at iteration 10. Direct official release download and cached model SHA256 matched; details in the [audit](INSTALLATION_PATH_AUDIT.md). The upstream release did not publish a digest, so the hash is our observed digest. Cold installation, independent hardware, CI and beginner walkthrough remain open.
