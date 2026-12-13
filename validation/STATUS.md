# Validation status

## Current decision

Native Windows 11 (x86-64) + uv is the main CPU beginner path. Two local runs and one independently provisioned hosted Windows run reproduced the reference values. WSL is an optional, unverified route. See [installation audit](INSTALLATION_PATH_AUDIT.md) for detailed evidence and caveats.

## Target reference workflow

- Platform: native Windows x86-64 CPU; WSL2 is an optional separate candidate.
- Python: 3.12; Janus-core: 0.9.9; model: MACE-MP-0 small (mace_mp / small).
- Input: eight-atom periodic cubic silicon cell, lattice parameter 5.43 angstrom, first atom displaced by 0.15 angstrom along x.
- Geometry optimization: fixed cell, fmax 0.05 eV/angstrom, at most 100 steps.
- Acceptance: finite total energies and forces; same eight Si atoms and periodic cell; initial maximum force above target, lower final total energy, final maximum force within target plus 1e-6 eV/angstrom; logs confirm model and convergence.

## Historical WSL preflight (2026-12-14, local date)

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
| System package repair | Deferred; no repair required for native Windows |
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

The tests cover a valid synthetic case and rejection of changed cell, energy increase, missing forces, inadequate initial force, nonfinite energy, nonfinite forces, nonperiodic boundary, lack of convergence, and wrong species. The test duration is the unit-test runner's reported duration, not an installation or simulation benchmark. Actual extxyz reading and MACE output verification subsequently passed on native Windows.



## Hosted Windows confirmation

GitHub Actions [run 49140639609](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49140639609), job 151164510694, completed successfully on 2026-12-13 UTC (2026-12-14 local date). The windows-2025 runner used a fresh uv-managed CPython 3.12.12 environment, with persistent uv caching disabled, Janus 0.9.9, ASE 3.30.0, MACE 0.3.17 and PyTorch 2.15.0+cpu. The job log confirms all ten synthetic tests passed, the official checkpoint hash check succeeded, LBFGS converged at iteration 10, and the actual-file verifier returned PASS.

| Quantity | Local (both runs) | Hosted Windows |
| --- | --- | --- |
| Initial energy (eV) | -42.8562140024699 | -42.8562140024699 |
| Final energy (eV) | -42.95363346335132 | -42.95363346335132 |
| Initial max force (eV/angstrom) | 1.33099354 | 1.33099354 |
| Final max force (eV/angstrom) | 0.04438463 | 0.04438463 |

The hosted runner used an explicit verified checkpoint path, whereas the local tutorial used the small model alias. This is independent-environment evidence for the numerical workflow, not a physical beginner-machine test. CI provisions uv via an action rather than WinGet; the manual install prompts and first-time user walkthrough remain untested. Exact equality here is observed, not a general tolerance requirement.


## Release gate

- [x] Create isolated native Windows environment and run dependency checks.
- [x] Record core software versions, official model provenance and observed SHA256.
- [x] Run single point, fixed-cell geometry optimization and actual-file verifier.
- [x] Repeat from a fresh working directory with the same environment.
- [x] Independently provision Python and run the reference workflow on hosted Windows.
- [x] Maintainer desk review of first-time onboarding; see [beginner review](BEGINNER_REVIEW.md).
- [x] Revised CI for relative checkpoint path and pinned verifier download: [run 49141878464](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49141878464) passed. Both verifier reports reproduced all four reference numbers.
- [x] Initial visual guide structure and three explanatory diagrams; see [visual plan](VISUAL_ONBOARDING_PLAN.md).
- [x] First four actual PowerShell success-state screenshots captured, reviewed and integrated.
- [x] Second batch: three real PowerShell screenshots and a staged verifier GIF, source frames reviewed.
- [x] Third batch: five real PowerShell captures including single-point, dependency check, result listing and two folder troubleshooting examples.
- [x] Three installation-stage teaching diagrams, including two sourced from actual successful Windows CI log lines; integrated with README and visual guide.
- [x] Visual-first main README desk review: 33 original command lines retained, 24 section-anchor references checked, all visual files present; see [visual plan](VISUAL_ONBOARDING_PLAN.md).
- [x] Public README rendered-page check at 1440 px desktop and emulated 390 px mobile widths: all nine primary images loaded, no article-wide horizontal overflow, seven details elements present. Sampled header and calculation content; see [RC review](RELEASE_CANDIDATE.md).
- [ ] Independent human usability review; additional genuine UI captures / motion demos prioritized by observed need.
- [ ] First-time manual uv/WinGet onboarding and independent human beginner walkthrough.
- [x] Candidate technical and consistency review, including archived-output verification in [CI run 49147466843](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49147466843), with limitations in [RC review](RELEASE_CANDIDATE.md).
- [ ] Final release decision; independent beginner walkthrough still outstanding.
- [x] Preserve original local input/output structures, installed version inventory, and sanitized logs/summaries in [reference evidence](evidence/windows-local-reference/README.md).
- [x] Dedicated Windows validation root removed after explicit approval and successful archived-evidence CI. Root absence verified; shared uv cache, MACE cache and managed Python remain present. Measured C: free-space increase: 168,587,264 bytes (~160.8 MiB). Ambiguous WSL artifacts excluded.

No scientific accuracy claim is made. The verifier checks workflow invariants, not the suitability of the model for arbitrary materials.
