# Janus & MACE for Beginners

**Your first atomistic simulation starts here — with or without AI.**

A free, step-by-step guide for chemistry, materials science and physics students and researchers who are new to computational tools.

**Windows users: stay in Windows.** No Ubuntu, WSL, Docker, GPU, Linux commands, or separately installed Anaconda is required for the main tutorial. You will use PowerShell and uv to set up an isolated Python environment and run a small CPU calculation.

> **Draft / partial validation:** Two native Windows CPU runs passed on the same prepared workstation, and the cached model matched the official release download by SHA256. A fresh hosted Windows environment also passed the reference calculation with identical reported values. Manual first-time uv/WinGet onboarding and the beginner walkthrough remain untested. See [evidence](validation/INSTALLATION_PATH_AUDIT.md) and [status](validation/STATUS.md).

## Start here

**Prefer pictures to long instructions?** [Open the visual guide](docs/visual-guide.md) for a short step-by-step companion. The numbered commands below remain the single source of truth.

![Five stages of your first simulation: setup, install, prepare, calculate, check](docs/visuals/diagrams/workflow-overview.svg)

| Your computer | Where to start |
| --- | --- |
| Windows 11 (x86-64) | Follow Steps 1–8 below in order. |
| Already using Linux or specifically need WSL | [Optional WSL / Ubuntu walkthrough](docs/wsl.md) (provisional, not required). |
| macOS, other platforms, GPU acceleration | Not yet verified by this project. See [upstream installation instructions](https://stfc.github.io/janus-core/user_guide/installation.html). |

Before starting, check **Settings → System → About**: the system type should be a 64-bit operating system on an x64-based processor. Windows on ARM is not covered. You need an internet connection and several GB of free disk space. The prepared Windows test environment contained roughly 1 GiB of logical file sizes, excluding shared caches and Python itself; a fresh installation may need additional space. 8 GB RAM has not been tested; 16 GB is a conservative starting suggestion, not a measured minimum. Larger simulations require different resources.

### Using an AI assistant?

Share this repository with your assistant and ask it to read [AGENTS.md](AGENTS.md) and [validation status](validation/STATUS.md). It should explain each step, check your machine, respect permissions, preserve your existing files, and verify actual results. You can also do everything yourself.

## What you will achieve

You will create a tiny silicon crystal, calculate its energy and atomic forces, then relax the atoms without changing the crystal cell. At the end, you will compare two saved results and check whether the largest force is below the chosen threshold. No programming or model training is required.

![Observed reference energy and force before and after relaxation](docs/visuals/diagrams/reference-result.svg)

*Observed reference results, rounded. PASS indicates workflow convergence, not universal scientific accuracy.*

## What you are installing

| Tool | What it does |
| --- | --- |
| uv | Installs or selects Python and manages isolated software environments. |
| Python 3.12 | Runs the scientific software. uv can obtain it for you. |
| Janus-core | Provides commands for atomistic simulations, including energy calculations and geometry optimization. |
| MACE | Predicts energies and atomic forces using a pretrained machine-learned interatomic potential. |
| PyTorch and ASE | Dependencies for numerical computation and atomic structures; installed automatically with Janus and MACE. |

A pretrained model is a ready-to-use approximation to a potential-energy surface, not an electronic-structure solver. No model training is needed.

## 1. Install uv

Open the Windows Start menu, search for **PowerShell**, and open it normally (not as administrator by default). [See the illustrated navigation steps](docs/visual-guide.md#1-open-powershell-and-get-uv). This is where every command in this tutorial goes. Copy the command, paste it, then press Enter. Use one command at a time, in order, and wait for the PowerShell prompt to return before continuing. Do not type the terminal prompt itself. If the prompt starts with `>>>`, you are inside Python; type `exit()` to return to PowerShell.

![Illustrated PowerShell prompt showing where to enter a command](docs/visuals/diagrams/terminal-anatomy.svg)

*Illustration, not a screenshot. Your prompt may look different.*

Check whether uv is already installed:

~~~powershell
uv --version
~~~

![Actual PowerShell output: uv 0.10.4](docs/visuals/screenshots/step-02-uv-version.png)

*Actual output in a dedicated demo window. Your version and prompt can differ.*

If you see a version number (for example `uv 0.10.4`), uv is already available; skip the installation command. This tutorial was tested with uv 0.10.4. Newer versions may work but are not individually certified. If Windows does not recognize uv, use WinGet:

~~~powershell
winget install --id=astral-sh.uv -e
~~~

Review any installation prompts. Close and reopen PowerShell, then run `uv --version` again. If WinGet is not available or your computer is managed by your institution, see [official uv installation options](https://docs.astral.sh/uv/getting-started/installation/) or ask IT. Do not bypass security controls. This WinGet onboarding step is documented upstream but has not been tested on a fresh user machine by this project.

## 2. Create your Python environment

Your home folder is where Windows keeps your personal files. Check whether the tutorial folder already exists:

~~~powershell
Test-Path "$HOME\janus-tutorial"
~~~

If the answer is `False`, create the folder below. If it is `True`, stop: do not overwrite it. Resume your own tutorial from Step 8, or choose a different unused folder name and substitute it consistently.

~~~powershell
New-Item -ItemType Directory -Path "$HOME\janus-tutorial"
Set-Location "$HOME\janus-tutorial"
Get-Location
~~~

The displayed path should end in `janus-tutorial`. Now let uv download or reuse its own managed Python 3.12, independent of other Python installations:

~~~powershell
uv venv --managed-python --python 3.12
.\.venv\Scripts\python.exe --version
~~~

The managed-Python option was tested on our hosted Windows runner. You do not need to install Python or Anaconda separately. A virtual environment (`.venv`) keeps this project's packages separate from other projects. We use the explicit Windows executable path so you do not need to activate an environment or change PowerShell execution policy.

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

Our prepared Windows test used uv 0.10.4, Python 3.12.4, PyTorch 2.15.0+cpu, ASE 3.30.0 and MACE 0.3.17. A separate hosted Windows test installed uv-managed Python 3.12.12 and reproduced the results. The manual WinGet step and beginner-machine onboarding remain untested.

## 4. Create your first atomic structure

You need an input structure before running a calculation. We will generate an eight-atom cubic diamond silicon cell using ASE, with one atom slightly displaced so that the geometry optimizer has something to do. The next line is a complete copy-and-paste command: you do not need to understand or write Python to run it.

~~~powershell
.\.venv\Scripts\python.exe -c "from ase.build import bulk; from ase.io import write; a = bulk('Si', 'diamond', a=5.43, cubic=True); a.positions[0,0] += 0.15; write('silicon.xyz', a, format='extxyz')"
Get-Item silicon.xyz
Get-Content -TotalCount 3 silicon.xyz
~~~

This is a self-contained teaching structure, not an experimental dataset. The displacement and lattice parameter are in angstroms. The first line should be 8 (the atom count); the second includes the periodic cell information. The file is extended XYZ, which stores the cell and periodic boundary conditions as well as atomic positions.

**Checkpoint:** the first line of `silicon.xyz` is `8`. This is the number of atoms, not the energy. The file is your input; keep it unchanged so you can repeat the experiment.

## 5. Run your first energy calculation

A **single-point calculation** predicts energy, forces and other supported properties for a structure without moving its atoms.

First download the exact reference model from the official MACE release. This is a pretrained model file (about 31 MiB), not a new software installation. In a new tutorial folder:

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

Continue only if it matches exactly. The following command uses the verified local file rather than a model alias. This makes the same model available to both calculations.

~~~powershell
.\.venv\Scripts\janus.exe singlepoint --struct silicon.xyz --arch mace_mp --model reference.model --device cpu --out silicon-before.extxyz --no-tracker
~~~

Here is what each part means:

| Option | Meaning |
| --- | --- |
| singlepoint | Evaluate the existing geometry. |
| --struct | Input structure file. |
| --arch mace_mp | Use the materials-focused MACE calculator. |
| --model reference.model | Use the specific downloaded MACE-MP-0 small checkpoint, not a changing upstream default. |
| --device cpu | Run on the processor rather than a GPU. |
| --out | Save calculated properties to this file. |
| --no-tracker | Disable optional carbon-emissions tracking for this exercise. |

Read the model's license and use trusted upstream models only. Keep `reference.model` in the tutorial folder so the next calculation can reuse it. The fingerprint is our measured digest, not an upstream-signed checksum. See the [installation audit](validation/INSTALLATION_PATH_AUDIT.md) for provenance. Model-loading warnings about weights_only deserve attention: do not change PyTorch security settings to load arbitrary checkpoints.

**Checkpoint:**

~~~powershell
Get-Item silicon-before.extxyz
Get-ChildItem janus_results
Get-Content -TotalCount 2 silicon-before.extxyz
~~~

The result should contain the same eight atoms plus calculated properties, including mace_mp_energy (total energy in eV). Logs and a YAML summary are normally written under janus_results. File creation alone does not prove that a calculation is scientifically valid.

## 6. Run your first geometry optimization

A **geometry optimization** moves the atoms toward a local minimum of the model's potential energy. In this exercise we keep the lattice fixed.

~~~powershell
.\.venv\Scripts\janus.exe geomopt --struct silicon.xyz --arch mace_mp --model reference.model --device cpu --fmax 0.05 --steps 100 --out silicon-after.extxyz --no-tracker
~~~

- fmax is the force convergence threshold, in eV/angstrom. The optimizer aims to reduce the largest atomic force magnitude below 0.05 eV/angstrom.
- steps is a maximum, not a guarantee of convergence.
- We deliberately omit cell-optimization options; changing lattice vectors is a separate scientific choice.

You should see a table of optimization steps, energies and maximum forces. If the run stops at the step limit without reaching the target, it has not converged.

**Checkpoint:**

~~~powershell
Get-Item silicon-after.extxyz
Get-ChildItem janus_results
~~~

Inspect the final optimization output and log. Reaching a local minimum is not the same as finding the global minimum.

## 7. Check what you calculated

Start with these two commands to read both output files using ASE; this does not run another simulation.

~~~powershell
.\.venv\Scripts\python.exe -c "from ase.io import read; a=read('silicon-before.extxyz'); b=read('silicon-after.extxyz'); print('Energy before (eV):', a.info['mace_mp_energy']); print('Energy after (eV):', b.info['mace_mp_energy'])"
.\.venv\Scripts\python.exe -c "from ase.io import read; import numpy as np; a=read('silicon-before.extxyz'); b=read('silicon-after.extxyz'); print('Max force before (eV/A):', np.linalg.norm(a.arrays['mace_mp_forces'], axis=1).max()); print('Max force after (eV/A):', np.linalg.norm(b.arrays['mace_mp_forces'], axis=1).max())"
~~~

For this deliberately perturbed structure, the expected qualitative outcome is a lower energy and a final maximum force at or below 0.05 eV/angstrom (allow for minor floating-point differences). Check that the atom count and periodic cell remain unchanged. Two local runs and one hosted Windows run gave -42.856214 eV before and -42.953633 eV after, with final maximum force 0.044385 eV/angstrom; see the audit for exact results and limitations. These are observed values, not universal tolerances.

Expected results from the three verified runs (rounded):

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

**Optional automatic check (for humans and agents):** From the same PowerShell working folder, download the [verifier source](scripts/check_results.py) from this repository (skip the download if you already have the file). If a file with this name exists, inspect it before replacing it:

~~~powershell
curl.exe --fail --location --output check_results.py https://raw.githubusercontent.com/heyyuxi/janus-mace-for-beginners/6d7d4891efad15a308b477121b6830d03adeb00c/scripts/check_results.py
~~~

Stop if the download fails. Then run:

~~~powershell
.\.venv\Scripts\python.exe check_results.py silicon-before.extxyz silicon-after.extxyz
~~~

![Actual verifier output: PASS, four energy and force values and no errors](docs/visuals/screenshots/step-12-pass-output.png)

*Actual PowerShell verifier output from the saved reference calculation. The long command may wrap in your terminal.*

The download is pinned to the tested verifier revision. The script prints a JSON report with energy, maximum atomic force and PASS/FAIL, and returns a nonzero exit code on failure. It checks the fixed-cell eight-silicon-atom teaching example only. To test its decision logic without any extra Python packages, run `.\.venv\Scripts\python.exe check_results.py --self-test`. The ten synthetic tests and three real Windows ASE/Janus file-reading tests have passed. A PASS does not establish the model identity, physical accuracy, or suitability for your own research; confirm these separately.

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

Close PowerShell when finished; nothing needs to run in the background. Keep `silicon.xyz`, `silicon-before.extxyz`, `silicon-after.extxyz`, `environment.txt`, and the `janus_results` folder if you need your results. The `.venv` folder holds installed dependencies and can be large. If you no longer need this tutorial, copy your results elsewhere and remove only your own tutorial folder using File Explorer. Do not delete shared uv caches, other Python environments or model files belonging to other projects. uv itself and its managed Python/cache may remain available for future work.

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
