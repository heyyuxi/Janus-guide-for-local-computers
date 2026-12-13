# Agent instructions

This is an independent beginner-first educational repository for Janus-core and MACE. The aim is to help a scientist reach their first **verified reference calculation**, with or without AI, not to replace upstream software or validate every scientific application.

## Start here

1. Read [README.md](README.md) and [validation/STATUS.md](validation/STATUS.md). Identify the user's OS, Python version, CPU/GPU, available RAM and disk, and whether they have an existing environment. Read [installation path audit](validation/INSTALLATION_PATH_AUDIT.md). Native Windows + uv is the default path after two local runs and successful hosted Windows CI; WSL is provisional. Target CPU, Python 3.12, Janus-core 0.9.9 and MACE-MP-0 small via the README's explicit verified checkpoint download. Do not require WSL when a native route is appropriate.
2. Prefer the documented manual commands and upstream documentation. Explain what will happen and where files will be written. Do not claim an untested platform is supported.
3. Use a new working directory and virtual environment. Do not modify unrelated projects, delete existing environments, use sudo pip, disable security controls or install GPU drivers automatically. Respect all tool and operating-system approval boundaries; do not try to bypass them.
4. Stop on errors. Report the first meaningful error and verify the fix before continuing. Do not invent logs, numbers, package versions or test results.
5. Run the same reference structure, model and calculation settings as the README. Save the exact software versions, model provenance, logs and output files. Never substitute a different model without recording the change. Check the documented SHA256 before loading the downloaded reference model.
6. Run scripts/check_results.py on the before/after files. A pass means that basic workflow invariants and force convergence checks passed, not that the model is accurate for arbitrary materials. Review calculation logs and model identity separately.
7. Explain the result in plain language: energy in eV, forces in eV/angstrom, local rather than global minimization. Ask the user before applying the workflow to new scientific questions whose physical assumptions are unclear.

## Maintainer workflow

- Work on a branch and use a pull request. Never bypass main branch protection.
- Keep human-readable steps and executable checks consistent. Add regression tests for real failures where practical.
- Record measured evidence in validation/ rather than marking an entire platform as verified based on documentation or synthetic tests.
- Do not add a new framework, GUI, model weights, paid service, or large dependency unless the educational benefit justifies it.
- Preserve BSD-3-Clause notices and respect upstream licenses. Never publish private paths, tokens, research data or full machine logs without checking them first.

## Test environment lifecycle

- Before testing, inventory existing tools, available disk space and project-owned paths. Reuse one dedicated virtual environment for repeat runs when dependency isolation is not the subject of the test.
- Keep temporary inputs, outputs and downloads under the dedicated test root. Use named run subdirectories to avoid overwriting evidence. Record which paths were created and distinguish shared caches from project-owned files.
- Measure storage at milestones. Directory file-size sums may overstate physical usage when uv uses hardlinks. Do not attribute preexisting shared caches to this project.
- Cold-environment tests may temporarily need additional storage; justify the test, limit its scope and keep its cache isolated when practical. Never purge global uv, pip, conda, MACE or other project caches to simulate a cold start.
- Before cleanup, preserve sanitized inputs, small numerical outputs, package versions, provenance and logs needed to reproduce the claims. Verify evidence is saved and inventory the exact paths eligible for deletion.
- Remove only confirmed project-owned disposable files after their purpose is complete and within the user's authorization. Respect deletion approval requirements. Do not remove ambiguous or preexisting environments, even if they appear unused. Report retained files and any cleanup blockers.

- When the installation path changes, audit the entire README, setup steps, troubleshooting, platform-specific commands, agent instructions and validation claims for consistency. Distinguish manual first-time onboarding from hosted CI provisioning.

## Visual onboarding

- Follow [the visual onboarding plan](validation/VISUAL_ONBOARDING_PLAN.md). Keep README the complete illustrated primary path, with commands and checks adjacent. The visual companion is optional; link to canonical commands rather than copying a divergent procedure. Keep safety-critical steps visible; fold only optional background and alternate analysis.
- Distinguish actual screenshots, reconstructed illustrations and measured reference charts. Do not invent UI captures, redact personal information, and keep text alternatives. Review image links and file sizes before publication.
