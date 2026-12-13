# Janus & MACE for Beginners

**Your first atomistic simulation starts here — with or without AI.**

An illustrated, copy-and-paste tutorial for chemistry, materials science and physics students and researchers.

**Windows 11 · CPU only · No programming experience needed.** No Linux, WSL, Docker, GPU or separate Anaconda installation required.

> **Validation:** Reference calculations passed on local and fresh hosted Windows environments. Manual first-time WinGet installation and independent beginner testing remain pending. [Evidence and limitations](validation/STATUS.md).

## Start here

**Follow the numbered steps on this page.** No need to switch guides. [More screenshots and a short GIF](docs/visual-guide.md) are optional.

![Five stages of your first simulation: setup, install, prepare, calculate, check](docs/visuals/diagrams/workflow-overview.svg)

| Your computer | Where to start |
| --- | --- |
| Windows 11 (x86-64) | Follow Steps 1–8 below in order. |
| Already using Linux or specifically need WSL | [Optional WSL / Ubuntu walkthrough](docs/wsl.md) (provisional, not required). |
| macOS, other platforms, GPU acceleration | Not yet verified by this project. See [upstream installation instructions](https://stfc.github.io/janus-core/user_guide/installation.html). |

Check **Settings → System → About** for an x64-based processor (ARM is not covered). You need internet access and several GB of free disk space. 16 GB RAM is a conservative suggestion, not a measured minimum.

**Your goal:** create a tiny silicon crystal, calculate its energy and forces, relax the atoms, then check the result.

[1. Open PowerShell](#1-install-uv) · [2. Python](#2-create-your-python-environment) · [3. Install Janus](#3-install-janus-core-and-mace) · [4. Create silicon](#4-create-your-first-atomic-structure) · [5. Calculate energy](#5-run-your-first-energy-calculation) · [6. Relax atoms](#6-run-your-first-geometry-optimization) · [7. Verify](#7-check-what-you-calculated) · [8. Reuse](#8-return-tomorrow--run-your-own-calculation)


<details>
<summary>What you are installing</summary>

| Tool | What it does |
| --- | --- |
| uv | Installs or selects Python and manages isolated software environments. |
| Python 3.12 | Runs the scientific software. uv can obtain it for you. |
| Janus-core | Provides commands for atomistic simulations, including energy calculations and geometry optimization. |
| MACE | Predicts energies and atomic forces using a pretrained machine-learned interatomic potential. |
| PyTorch and ASE | Dependencies for numerical computation and atomic structures; installed automatically with Janus and MACE. |

A pretrained model is a ready-to-use approximation to a potential-energy surface, not an electronic-structure solver. No model training is needed.

</details>


<details>
<summary>Using an AI assistant?</summary>

Share this repository with your assistant and ask it to read [AGENTS.md](AGENTS.md) and [validation status](validation/STATUS.md). It should explain each step, check your machine, respect permissions, preserve your existing files, and verify actual results. You can also do everything yourself.

</details>


<details>
<summary>Disk space and hardware notes</summary>

The prepared Windows test environment contained roughly 1 GiB of logical file sizes, excluding shared caches and Python itself. A fresh installation may need additional space. 8 GB RAM is not yet tested. Larger simulations may need different resources.

</details>

## 1. Install uv

Press the Windows key, search for **PowerShell**, then open it normally (not as administrator). [Illustrated opening steps](docs/visual-guide.md#1-open-powershell-and-get-uv).

Copy one command at a time, press Enter, and wait for the prompt to return. Do not type the prompt itself. Long commands may scroll sideways on GitHub; use the code block's copy button when copying a single-command block, or select one line at a time in a multi-command block. On a small screen, open an image separately to read tiny terminal text. If you see `>>>`, type `exit()` to return from Python to PowerShell.

Check whether uv is already installed:

~~~powershell
uv --version
~~~

![Actual PowerShell output: uv 0.10.4](docs/visuals/screenshots/step-02-uv-version.png)

*Actual output in a dedicated demo window. Your version and prompt can differ.*

**Checkpoint:** If you see a version number, continue to Step 2. Tested with uv 0.10.4. If uv is not recognized, run:

~~~powershell
winget install --id=astral-sh.uv -e
~~~

Review any installation prompts. Close and reopen PowerShell, then run `uv --version` again. If WinGet is not available or your computer is managed by your institution, see [official uv installation options](https://docs.astral.sh/uv/getting-started/installation/) or ask IT. Do not bypass security controls. This WinGet onboarding step is documented upstream but has not been tested on a fresh user machine by this project.

## 2. Create your Python environment

Your home folder is where Windows keeps your personal files. Check whether the tutorial folder already exists:

~~~powershell
Test-Path "$HOME\janus-tutorial"
~~~

If the answer is `False`, create the folder below. If it is `True`, do not overwrite it. If it is your completed tutorial, resume from Step 8. If setup was interrupted, inspect the files and resume at the first unfinished step, or choose a different unused folder name and use it consistently.

~~~powershell
New-Item -ItemType Directory -Path "$HOME\janus-tutorial"
Set-Location "$HOME\janus-tutorial"
Get-Location
~~~

The displayed path should end in `janus-tutorial` (or your chosen folder name). Now let uv download or reuse its own managed Python 3.12, independent of other Python installations:

~~~powershell
uv venv --managed-python --python 3.12
.\.venv\Scripts\python.exe --version
~~~

The `.venv` folder keeps this project's packages separate. No separate Python installation, activation command or execution-policy change is needed.

**Checkpoint:** Python reports version 3.12.x. Stop and resolve errors before continuing.

![Example of actual Windows CI output when uv creates .venv](docs/visuals/diagrams/python-environment-output.svg)

*Selected hosted Windows log lines, not a local screenshot. See [visual guide](docs/visual-guide.md#2-create-a-project-folder-and-python-environment).*

## 3. Install Janus-core and MACE

Stay in the same folder. Install the tested Janus version and request CPU PyTorch:

~~~powershell
uv pip install --python .\.venv\Scripts\python.exe --torch-backend cpu 'janus-core[mace]==0.9.9'
uv pip check --python .\.venv\Scripts\python.exe
.\.venv\Scripts\janus.exe --version
.\.venv\Scripts\python.exe -c "import torch, ase, mace; print('PyTorch:', torch.__version__); print('CUDA build:', torch.version.cuda); print('ASE:', ase.__version__); print('MACE:', mace.__version__)"
~~~

![Example of successful Janus installation and compatibility checks from Windows CI](docs/visuals/diagrams/dependency-install-output.svg)

*Selected actual hosted Windows log lines, not a local screenshot. Counts and durations may differ.*

**Checkpoint:** Janus reports 0.9.9, dependency checks pass, imports work and CUDA build is None. A CPU-only installation can print warnings about unavailable CUDA acceleration; it does not require a GPU. A `Traceback`, failed import or nonzero exit code is different: stop and use Troubleshooting. Downloads may take time. The exact transitive dependencies can change; save the resolved versions:

~~~powershell
uv pip freeze --python .\.venv\Scripts\python.exe | Set-Content -Encoding utf8 environment.txt
~~~


<details>
<summary>Tested versions and installation evidence</summary>

Our prepared Windows test used uv 0.10.4, Python 3.12.4, PyTorch 2.15.0+cpu, ASE 3.30.0 and MACE 0.3.17. A separate hosted Windows test installed uv-managed Python 3.12.12 and reproduced the results. The manual WinGet step and beginner-machine onboarding remain untested. See [validation status](validation/STATUS.md).

</details>



## 4. Create your first atomic structure

Create an eight-atom silicon crystal with one atom displaced, so the optimizer has something to do. Copy the complete command; no Python coding is required.

~~~powershell
.\.venv\Scripts\python.exe -c "from ase.build import bulk; from ase.io import write; a = bulk('Si', 'diamond', a=5.43, cubic=True); a.positions[0,0] += 0.15; write('silicon.xyz', a, format='extxyz')"
Get-Item silicon.xyz
Get-Content -TotalCount 3 silicon.xyz
~~~

**Checkpoint:** `silicon.xyz` exists and its first line is `8` (atom count). Keep the input unchanged.

![Actual generated silicon input showing atom count 8](docs/visuals/screenshots/step-08-generate-structure.png)

*Real demo output; Python path differs because the demo reuses an existing environment.*


<details>
<summary>What is inside the structure file?</summary>

This is a teaching structure, not an experimental dataset. The 5.43 Å cubic cell and 0.15 Å displacement are in angstroms. Extended XYZ stores cell, periodic boundary conditions and positions.

</details>

## 5. Run your first energy calculation

A **single-point calculation** predicts energy, forces and other supported properties for a structure without moving its atoms.

First download the exact reference model from the official MACE release. This is a pretrained model file (about 31 MiB), not a new software installation. Stay in the same tutorial folder. If `reference.model` already exists, verify its fingerprint below before deciding whether to download again; do not overwrite an unrelated file.

~~~powershell
curl.exe --fail --location --output reference.model https://github.com/ACEsuit/mace-foundations/releases/download/mace_mp_0/2023-12-10-mace-128-L0_energy_epoch-249.model
~~~

Stop if the download fails. Check its digital fingerprint (SHA256):

~~~powershell
(Get-FileHash -LiteralPath reference.model -Algorithm SHA256).Hash.ToLowerInvariant()
~~~

Expected fingerprint, measured from the official release download:

~~~text
2ddb079cee0e131eaaf6912ba581b394551ead283e95c99cfe78c605d10b5736
~~~

Continue only if it matches exactly. Read the model's license and use trusted upstream checkpoints only. Do not change PyTorch security settings to load arbitrary model files. The following command uses the verified local file rather than a model alias.

~~~powershell
.\.venv\Scripts\janus.exe singlepoint --struct silicon.xyz --arch mace_mp --model reference.model --device cpu --out silicon-before.extxyz --no-tracker
~~~


<details>
<summary>What do the Janus command options mean?</summary>

| Option | Meaning |
| --- | --- |
| singlepoint | Evaluate the existing geometry. |
| --struct | Input structure file. |
| --arch mace_mp | Use the materials-focused MACE calculator. |
| --model reference.model | Use the specific downloaded MACE-MP-0 small checkpoint, not a changing upstream default. |
| --device cpu | Run on the processor rather than a GPU. |
| --out | Save calculated properties to this file. |
| --no-tracker | Disable optional carbon-emissions tracking for this exercise. |

</details>

Keep `reference.model` in the tutorial folder so the next calculation can reuse it. The fingerprint is our measured digest, not an upstream-signed checksum. See the [installation audit](validation/INSTALLATION_PATH_AUDIT.md) for provenance.

Inspect the output:

~~~powershell
Get-Item silicon-before.extxyz
Get-ChildItem janus_results
Get-Content -TotalCount 2 silicon-before.extxyz
~~~

**Checkpoint:** `silicon-before.extxyz` exists and contains eight atoms and calculated energy. Logs and a YAML summary are normally in `janus_results`. File creation alone does not prove validity.

![Actual single-point calculation exit zero and output exists](docs/visuals/screenshots/step-10-singlepoint.png)

*Real demo; routine logs omitted and relative paths differ.*



## 6. Run your first geometry optimization

A **geometry optimization** moves the atoms toward a local minimum of the model's potential energy. In this exercise we keep the lattice fixed.

~~~powershell
.\.venv\Scripts\janus.exe geomopt --struct silicon.xyz --arch mace_mp --model reference.model --device cpu --fmax 0.05 --steps 100 --out silicon-after.extxyz --no-tracker
~~~

- fmax is the force convergence threshold, in eV/angstrom. The optimizer aims to reduce the largest atomic force magnitude below 0.05 eV/angstrom.
- steps is a maximum, not a guarantee of convergence.
- We deliberately omit cell-optimization options; changing lattice vectors is a separate scientific choice.

You should see a table of optimization steps, energies and maximum forces.

![Actual optimization rows showing convergence at iteration 10](docs/visuals/screenshots/step-11-geomopt.png)

*Real demo; other logs omitted and paths differ.*

If the run stops at the step limit without reaching the target, it has not converged.

**Checkpoint:**

~~~powershell
Get-Item silicon-after.extxyz
Get-ChildItem janus_results
~~~

Inspect the final optimization output and log. Reaching a local minimum is not the same as finding the global minimum.

## 7. Check what you calculated

The verifier compares the before and after files and checks the atom count, cell, energy and forces. No extra simulation is run.

**Do:** From the same PowerShell working folder, download the [verifier source](scripts/check_results.py) from this repository. Skip the download only if you already have the trusted pinned revision. If a file with this name exists, inspect it before replacing it:

~~~powershell
curl.exe --fail --location --output check_results.py https://raw.githubusercontent.com/heyyuxi/janus-mace-for-beginners/6d7d4891efad15a308b477121b6830d03adeb00c/scripts/check_results.py
~~~

Stop if the download fails. Then run:

~~~powershell
.\.venv\Scripts\python.exe check_results.py silicon-before.extxyz silicon-after.extxyz
~~~

![Actual verifier output: PASS, four energy and force values and no errors](docs/visuals/screenshots/step-12-pass-output.png)

*Actual PowerShell verifier output from the saved reference calculation. The long command may wrap in your terminal.*

**Checkpoint:** Look for `PASS`, an empty errors list, lower energy and a final force at or below 0.05 eV/angstrom. If it says FAIL, stop and read the errors. The script checks this fixed-cell silicon example only, not model identity or physical accuracy. The download is pinned to the tested revision.

[Watch the short verifier GIF](docs/visuals/gifs/run-verifier.gif) (staged real output; 10.4 seconds).

![Measured energy and force before and after relaxation](docs/visuals/diagrams/reference-result.svg)

*Observed reference values, rounded; small numerical differences are possible.*


<details>
<summary>Optional: inspect energy and forces yourself</summary>

Use these commands to read both output files using ASE; this does not run another simulation.

~~~powershell
.\.venv\Scripts\python.exe -c "from ase.io import read; a=read('silicon-before.extxyz'); b=read('silicon-after.extxyz'); print('Energy before (eV):', a.info['mace_mp_energy']); print('Energy after (eV):', b.info['mace_mp_energy'])"
.\.venv\Scripts\python.exe -c "from ase.io import read; import numpy as np; a=read('silicon-before.extxyz'); b=read('silicon-after.extxyz'); print('Max force before (eV/A):', np.linalg.norm(a.arrays['mace_mp_forces'], axis=1).max()); print('Max force after (eV/A):', np.linalg.norm(b.arrays['mace_mp_forces'], axis=1).max())"
~~~

Expected results (rounded from successful reference runs, not universal tolerances):

| Quantity | Before | After |
| --- | ---: | ---: |
| Energy (eV) | -42.856214 | -42.953633 |
| Largest atomic force (eV/angstrom) | 1.330994 | 0.044385 |

The final force is below the target of 0.05 eV/angstrom. This is evidence of convergence for this model and fixed cell, not proof of physical accuracy. Small numerical differences are possible.

If the keys are missing, inspect the stored properties with:

~~~powershell
.\.venv\Scripts\python.exe -c "from ase.io import read; a=read('silicon-after.extxyz'); print(a.info.keys()); print(a.arrays.keys())"
~~~

Do not silently substitute a different energy or force quantity.

</details>

To inspect your files in Windows File Explorer, run the following in PowerShell:

~~~powershell
explorer.exe .
~~~

The current folder opens in File Explorer. A crystal visualization program such as [OVITO](https://www.ovito.org/) can open extended XYZ files; load the before and after structures separately to compare them visually. The command-line checks above are sufficient for completing this tutorial.

**You have finished the introductory exercise when you can:**

- [ ] Open PowerShell in the tutorial folder and use its Python environment.
- [ ] Generate or locate an input structure.
- [ ] Run a single-point calculation with a named model and device.
- [ ] Run a geometry optimization and verify force convergence.
- [ ] Locate the output, explain its units and compare the before/after energy.

## 8. Return tomorrow / run your own calculation

You do not need to reinstall every time. Open PowerShell and return to the same folder:

~~~powershell
Set-Location "$HOME\janus-tutorial"
.\.venv\Scripts\janus.exe --version
~~~

To try your own material, copy a CIF or extended XYZ file into the working folder. Confirm the chemical composition, cell and periodic boundary conditions. Replace the input filename in the tutorial commands, use new output filenames, and start with a small structure.

For research, you may consider the MACE-MPA-0 model (identifier: medium-mpa-0, supported by recent MACE versions) rather than the small example model. This is a model choice, not an automatic accuracy guarantee. See the [MACE foundation model documentation](https://mace-docs.readthedocs.io/en/latest/guide/foundation_models.html) for training datasets, model licenses, citations and supported applications. Use exactly the same model and relevant numerical settings when comparing energies.

### What to keep (and how to stop using the environment)

Close PowerShell when finished; nothing needs to run in the background. Keep `silicon.xyz`, `silicon-before.extxyz`, `silicon-after.extxyz`, `environment.txt`, and the `janus_results` folder if you need your results. Record the model URL and SHA256; retain `reference.model` if you need to repeat calculations offline. The `.venv` folder holds installed dependencies and can be large. If you no longer need this tutorial, copy your results elsewhere and remove only your own tutorial folder using File Explorer. Do not delete shared uv caches, other Python environments or model files belonging to other projects. uv itself and its managed Python/cache may remain available for future work.

## Troubleshooting

[See actual examples of existing-folder and wrong-working-directory checks](docs/visual-guide.md#stuck) in the visual guide.

| What you see | What to check |
| --- | --- |
| uv is not recognized | Install uv using Step 1, then close and reopen PowerShell. |
| Python or Janus executable not found | Run Get-Location and Get-ChildItem -Force; check you are in the tutorial folder and completed Step 2 or 3. |
| No such file or directory | Check the working directory and file name using Get-Location and Get-ChildItem. |
| Package installation fails | Check Python version, internet connection and the first substantive pip error. Consult Janus/PyTorch installation documentation; do not randomly downgrade packages. |
| Model download fails | Check access to the official model host and available disk space. Do not download arbitrary checkpoints. |
| Model fingerprint differs | Stop; do not load that file. Check the official URL and report the mismatch. |
| Warning about cuequivariance or deprecated TorchScript | These appeared in successful CPU tests. Check the final output and exit status rather than treating every warning as failure. |
| PowerShell says a path does not exist | Run Get-Location; return to your tutorial folder. Do not recreate the environment until you know which folder you are in. |
| CUDA is unavailable | This tutorial uses --device cpu; a GPU is not required. |
| Killed / out of memory | Close other memory-heavy programs, keep the example small and check available memory in Windows Task Manager. |
| Optimization not converged | Read the log and examine the geometry; a higher step limit may help but cannot fix an unphysical structure. |

When requesting help, include your OS, Python/Janus/PyTorch versions, the exact command, and the relevant error text. Remove credentials and private paths before posting.

## Before using this for research

Successful execution is only a software check. A pretrained MLIP is not a substitute for validating the physics of a research problem.

- Check the model's training domain, reference level of theory, supported elements, and license. Element coverage alone does not establish accuracy.
- Benchmark representative configurations against appropriate independent reference calculations or experiments, especially for defects, surfaces and unusual chemistry.
- Do not interpret potential energies as band gaps, carrier concentrations, charged-defect transition levels or finite-temperature free energies. These require additional methods.
- Report the model/checkpoint, software versions, input structures, settings, convergence and any reference energy conventions. Never compare raw total energies of different compositions as if they were reaction energies.
- Keep original inputs and logs; start small before launching a large batch.

## Roadmap

Complete the manual first-time installation walkthrough, beginner review and release checks for the native Windows CPU tutorial; maintain the successful hosted reference check. Other OS paths, optional GPU acceleration, visualization, molecular dynamics and research examples are separate extensions. Do not add them to the required beginner path before validation.

## Official resources and citation

This independent guide complements, rather than replaces, the upstream documentation:

- [Janus-core repository](https://github.com/stfc/janus-core) · [installation](https://stfc.github.io/janus-core/user_guide/installation.html) · [command line](https://stfc.github.io/janus-core/user_guide/command_line.html) · [PyPI 0.9.9](https://pypi.org/project/janus-core/0.9.9/)
- [MACE repository](https://github.com/ACEsuit/mace) · [foundation models and citations](https://mace-docs.readthedocs.io/en/latest/guide/foundation_models.html)
- [ASE](https://ase-lib.org/) · [PyTorch installation](https://pytorch.org/get-started/locally/) · [uv](https://docs.astral.sh/uv/)

Please cite the software and model authors using their upstream citation instructions in research outputs.

## License

Original tutorial content and example code in this repository are available under the [BSD 3-Clause License](LICENSE). You are welcome to use, adapt, translate and redistribute them, including in academic and commercial settings, subject to the license terms. Retain the required copyright and license notices; do not imply endorsement by the authors.

This is an independent educational project, not an official Janus-core or MACE publication. Upstream software, pretrained model weights and third-party materials remain subject to their respective licenses; no model weights are redistributed here. Please credit the tutorial and cite the relevant upstream software and models when appropriate.
