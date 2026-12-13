# Visual guide — your first Janus & MACE simulation

**See what to do. Copy the command. Check what happened.**

For Windows 11 (x64), CPU only. No Linux, programming experience or model training required. The [illustrated main tutorial](../README.md) is the complete, recommended path: its commands and core pictures are on the same page. Use this companion only when you want extra screenshots, a short animation or troubleshooting examples.

![Five stages: setup, install, prepare, calculate, check](visuals/diagrams/workflow-overview.svg)

## Before you start

Check Settings → System → About for an x64-based processor. Have internet access and several GB of free disk space. [Requirements and evidence](../README.md#start-here).

## 1. Open PowerShell and get uv

Open Start, search for PowerShell and open it normally.

![Illustrated steps to open PowerShell normally using the Windows key and search](visuals/diagrams/open-powershell-steps.svg)

*Navigation diagram, not a capture of the Windows Start menu.*

![Illustrated PowerShell prompt, uv version command and successful version output](visuals/diagrams/terminal-anatomy.svg)

*Illustration, not a Windows screenshot. The username and prompt on your own computer will differ.*

**Do:** [Step 1 — install uv](../README.md#1-install-uv). If uv already reports a version, do not reinstall it.

**Check:** a version number appears. If not, follow the installation instructions.

![Actual PowerShell output of uv --version showing uv 0.10.4](visuals/screenshots/step-02-uv-version.png)

*Actual PowerShell window capture from an existing validated Windows environment. Commands were run in a scripted demo, with a generic prompt replacing the personal path. This is not a fresh installation capture.*

## 2. Create a project folder and Python environment

**Do:** [Step 2 — create your Python environment](../README.md#2-create-your-python-environment). Check whether the folder already exists before creating it. Do not replace someone else's environment.

**Check:** the working path ends in janus-tutorial, and the Python version is 3.12.x.

![Actual folder creation demonstration with Test-Path changing from False to True](visuals/screenshots/step-04-create-folder.png)

*This demonstration creates an example subfolder inside the existing test environment. Use the folder name and commands in the main tutorial.*

![Selected successful Windows CI output showing CPython 3.12.12 and creation of .venv](visuals/diagrams/python-environment-output.svg)

*Selected actual output from [Windows CI run 49141878464](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49141878464), arranged as a teaching diagram. A Python download may occur first. This is not a local screenshot.*

## 3. Install the scientific software

**Do:** [Step 3 — install Janus-core and MACE](../README.md#3-install-janus-core-and-mace).

![Selected successful installation output: package resolution, preparation, installation, compatibility check and Janus version](visuals/diagrams/dependency-install-output.svg)

*Selected actual output from the same hosted Windows run. Intermediate lines are omitted. Package counts and times are examples, not required values.*

**Check:** Janus version 0.9.9, successful dependency check, and CUDA build: None. Missing GPU acceleration is expected for this CPU exercise. Stop on an actual failed command.

![Actual PowerShell output showing Janus-core 0.9.9 and Python 3.12.4](visuals/screenshots/step-07-janus-version.png)

*This capture shows the version checks, not the installation itself. Python patch versions may differ.*

![Actual uv dependency check reporting compatible packages and CPU-only PyTorch](visuals/screenshots/step-06-dependency-check.png)

*Check the installed dependencies: all packages compatible, PyTorch version ending in +cpu, and CUDA build None. This is a post-install check, not a capture of the installation process.*

## 4. Make a small silicon crystal

**Do:** [Step 4 — create your first atomic structure](../README.md#4-create-your-first-atomic-structure).

**Check:** silicon.xyz exists; its first line is 8, the number of atoms. Keep this input unchanged.

![Actual extended XYZ header showing eight atoms and periodic cell information](visuals/screenshots/step-08-generate-structure.png)

*Actual generated input. The demo reuses the existing Python environment from a subfolder, so its executable path differs from the tutorial.*

## 5. Download the model and calculate energy

**Do:** [Step 5 — run your first energy calculation](../README.md#5-run-your-first-energy-calculation). Download the official checkpoint and compare its complete SHA256 fingerprint before loading it.

**Check:** the fingerprint matches, then silicon-before.extxyz appears after a successful single-point calculation. Stop if the fingerprint differs.

![Actual SHA256 calculation for the downloaded MACE-MP-0 small checkpoint](visuals/screenshots/step-09-model-check.png)

*The test copy was named upstream-mace-small.model; your tutorial uses reference.model. Use the exact command and filename in the main tutorial.*

![Actual single-point run completing with exit code zero and output file present](visuals/screenshots/step-10-singlepoint.png)

*New single-point calculation in the dedicated demo subfolder. Routine logs are omitted; the paths differ from the tutorial. True confirms the output file exists; numerical verification comes later.*

## 6. Relax the atoms

**Do:** [Step 6 — run your first geometry optimization](../README.md#6-run-your-first-geometry-optimization).

**Check:** silicon-after.extxyz exists, and the final maximum atomic force is at or below the target of 0.05 eV/angstrom. The reference run took 10 optimizer iterations; your result need not take exactly 10.

![Actual optimizer rows ending at iteration 10 with maximum force 0.044385 eV per angstrom](visuals/screenshots/step-11-geomopt.png)

*New optimization in a dedicated demo subfolder using the verified model. Non-optimizer log lines are omitted, and the demo paths differ from the main tutorial.*

## 7. Read and verify your results

![Observed reference energy and maximum atomic force before and after relaxation](visuals/diagrams/reference-result.svg)

*Measured reference values, rounded from successful local and hosted Windows runs. Not a screenshot.*

**Do:** [Step 7 — check what you calculated](../README.md#7-check-what-you-calculated). Run the automated verifier to check composition, cell, periodicity, energy and force criteria.

**Check:** PASS means the reference workflow passed its checks, not that the model is scientifically accurate for every material.

![Actual result verifier output with status PASS, four reference energy and force values, and an empty errors list](visuals/screenshots/step-12-pass-output.png)

*Actual verifier run on previously saved reference output files. The long command wraps on the terminal; copy the complete command from the main tutorial.*

[Watch the short verifier GIF](visuals/gifs/run-verifier.gif) — four captured stages from an actual command and output, with adjusted pauses (10.4 seconds, looping). The static screenshot above is the non-animated alternative.

![Actual PowerShell file listing of silicon input, before and after structures, and Janus logs](visuals/screenshots/results-folder-terminal.png)

*Result files in the demo folder. The full tutorial folder also contains its environment, checkpoint and verifier. This is a terminal listing, not a File Explorer screenshot.*

## 8. Return tomorrow

**Do:** [Step 8 — return tomorrow](../README.md#8-return-tomorrow--run-your-own-calculation). Reopen PowerShell, return to your tutorial folder and reuse the environment. [Keep results and clean up safely](../README.md#what-to-keep-and-how-to-stop-using-the-environment).

## Stuck?

### The tutorial folder already exists

![Actual Test-Path result True for an existing example folder](visuals/screenshots/error-folder-exists.png)

True means the folder exists, not that you should overwrite it. Resume your own previous tutorial or choose a different unused folder name. See [Step 2](../README.md#2-create-your-python-environment).

### Janus cannot find your input file

![Actual Test-Path result True in the correct demo directory and False in its parent](visuals/screenshots/error-wrong-folder.png)

The same command can return different results depending on your current folder. Use the working-directory checks in the [troubleshooting table](../README.md#troubleshooting). Do not regenerate files blindly or reinstall your software.

[Find your error in the troubleshooting table](../README.md#troubleshooting). Do not continue past a failed checkpoint. If asking an AI for help, share the command and error after removing private information; see [agent instructions](../AGENTS.md).

## Visual coverage

This visual guide has six original teaching diagrams (two based on actual installation logs), twelve real PowerShell screenshots and one staged verifier GIF. First-time WinGet installation, genuine Start-menu / File Explorer captures, local installation recording and additional motion demos remain pending. Their prioritized capture plan is [here](../validation/VISUAL_ONBOARDING_PLAN.md). The text instructions remain available throughout; no image or animation is required to complete the exercise.
