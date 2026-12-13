# Visual guide — your first Janus & MACE simulation

**See what to do. Copy the command. Check what happened.**

For Windows 11 (x64), CPU only. No Linux, programming experience or model training required. The [main tutorial](../README.md) is the single source for executable commands; open its linked step when you are ready to copy them.

![Five stages: setup, install, prepare, calculate, check](visuals/diagrams/workflow-overview.svg)

## Before you start

Check Settings → System → About for an x64-based processor. Have internet access and several GB of free disk space. [Requirements and evidence](../README.md#start-here).

## 1. Open PowerShell and get uv

Open Start, search for PowerShell and open it normally.

![Illustrated PowerShell prompt, uv version command and successful version output](visuals/diagrams/terminal-anatomy.svg)

*Illustration, not a Windows screenshot. The username and prompt on your own computer will differ.*

**Do:** [Step 1 — install uv](../README.md#1-install-uv). If uv already reports a version, do not reinstall it.

**Check:** a version number appears. If not, follow the installation instructions.

![Actual PowerShell output of uv --version showing uv 0.10.4](visuals/screenshots/step-02-uv-version.png)

*Actual PowerShell window capture from an existing validated Windows environment. Commands were run in a scripted demo, with a generic prompt replacing the personal path. This is not a fresh installation capture.*

## 2. Create a project folder and Python environment

**Do:** [Step 2 — create your Python environment](../README.md#2-create-your-python-environment). Check whether the folder already exists before creating it. Do not replace someone else's environment.

**Check:** the working path ends in janus-tutorial, and the Python version is 3.12.x.

## 3. Install the scientific software

**Do:** [Step 3 — install Janus-core and MACE](../README.md#3-install-janus-core-and-mace).

**Check:** Janus version 0.9.9, successful dependency check, and CUDA build: None. Missing GPU acceleration is expected for this CPU exercise. Stop on an actual failed command.

![Actual PowerShell output showing Janus-core 0.9.9 and Python 3.12.4](visuals/screenshots/step-07-janus-version.png)

*This capture shows the version checks, not the installation itself. Python patch versions may differ.*

## 4. Make a small silicon crystal

**Do:** [Step 4 — create your first atomic structure](../README.md#4-create-your-first-atomic-structure).

**Check:** silicon.xyz exists; its first line is 8, the number of atoms. Keep this input unchanged.

## 5. Download the model and calculate energy

**Do:** [Step 5 — run your first energy calculation](../README.md#5-run-your-first-energy-calculation). Download the official checkpoint and compare its complete SHA256 fingerprint before loading it.

**Check:** the fingerprint matches, then silicon-before.extxyz appears after a successful single-point calculation. Stop if the fingerprint differs.

![Actual SHA256 calculation for the downloaded MACE-MP-0 small checkpoint](visuals/screenshots/step-09-model-check.png)

*The test copy was named upstream-mace-small.model; your tutorial uses reference.model. Use the exact command and filename in the main tutorial.*

## 6. Relax the atoms

**Do:** [Step 6 — run your first geometry optimization](../README.md#6-run-your-first-geometry-optimization).

**Check:** silicon-after.extxyz exists, and the final maximum atomic force is at or below the target of 0.05 eV/angstrom. The reference run took 10 optimizer iterations; your result need not take exactly 10.

## 7. Read and verify your results

![Observed reference energy and maximum atomic force before and after relaxation](visuals/diagrams/reference-result.svg)

*Measured reference values, rounded from successful local and hosted Windows runs. Not a screenshot.*

**Do:** [Step 7 — check what you calculated](../README.md#7-check-what-you-calculated). Run the automated verifier to check composition, cell, periodicity, energy and force criteria.

**Check:** PASS means the reference workflow passed its checks, not that the model is scientifically accurate for every material.

![Actual result verifier output with status PASS, four reference energy and force values, and an empty errors list](visuals/screenshots/step-12-pass-output.png)

*Actual verifier run on previously saved reference output files. The long command wraps on the terminal; copy the complete command from the main tutorial.*

## 8. Return tomorrow

**Do:** [Step 8 — return tomorrow](../README.md#8-return-tomorrow--run-your-own-calculation). Reopen PowerShell, return to your tutorial folder and reuse the environment. [Keep results and clean up safely](../README.md#what-to-keep-and-how-to-stop-using-the-environment).

## Stuck?

[Find your error in the troubleshooting table](../README.md#troubleshooting). Do not continue past a failed checkpoint. If asking an AI for help, share the command and error after removing private information; see [agent instructions](../AGENTS.md).

## Visual coverage

This visual guide has three original explanatory diagrams and four real PowerShell success-state screenshots. Fresh installation, Start-menu / File Explorer captures and motion demos are not yet included. Their prioritized capture plan is [here](../validation/VISUAL_ONBOARDING_PLAN.md). The text instructions remain available throughout; no image or animation is required to complete the exercise.
