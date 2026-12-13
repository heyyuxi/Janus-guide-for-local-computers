# Janus & MACE for Beginners

**Your first atomistic simulation starts here — with or without AI.**

A free, step-by-step guide to running machine-learned interatomic potentials on your own computer. Written for chemistry, materials science and physics students and researchers who are new to computational tools.

No prior coding, Linux, machine learning or HPC experience is required for the introductory exercise. Start with a small CPU calculation on an ordinary laptop, then move toward your own research questions.

> **Draft / partial validation:** A first end-to-end native Windows CPU run has passed on a prepared workstation. WSL setup, clean-machine installation and repeatability remain unverified. See [installation path audit](validation/INSTALLATION_PATH_AUDIT.md) and [validation status](validation/STATUS.md). The WSL walkthrough below is provisional.

### Native Windows quick start (first-pass tested)

If you already have uv and Python 3.12, open PowerShell in a new working folder and run:

~~~powershell
uv venv --python 3.12
uv pip install --python .\.venv\Scripts\python.exe --torch-backend cpu 'janus-core[mace]==0.9.9'
uv pip check --python .\.venv\Scripts\python.exe
.\.venv\Scripts\janus.exe --version
~~~

For steps 4–7 below, replace `python` and `janus` with `.\.venv\Scripts\python.exe` and `.\.venv\Scripts\janus.exe`, respectively. Use `Get-ChildItem` to list output files and `Get-Content -TotalCount 2 silicon-before.extxyz` to inspect the header. The first test reused an existing Python interpreter and a cached model; a from-zero Windows tutorial is not yet validated. If uv is missing, see the [official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

### Using an AI assistant?

Share this repository with your AI assistant or coding agent. Ask it to read [AGENTS.md](AGENTS.md), the current [validation status](validation/STATUS.md), and the tutorial. It should check your hardware, explain the installation, respect permissions, run the reference example in an isolated environment, and verify actual outputs without inventing results. You can also follow every step yourself.

## Start here

New to everything? Begin with the Windows setup or Python setup below. Work through the numbered steps in order and check your results before continuing.

**Learning path:** [Set up your computer](#1-set-up-ubuntu-on-windows) → [Prepare Python](#2-prepare-python) → [Install Janus and MACE](#3-install-janus-core-and-mace) → [Build a structure](#4-create-your-first-atomic-structure) → [Calculate energy](#5-run-your-first-energy-calculation) → [Relax the structure](#6-run-your-first-geometry-optimization) → [Check your results](#7-check-what-you-calculated) → [Use your own structure](#8-return-tomorrow--run-your-own-calculation).

| Your computer | Where to start |
| --- | --- |
| Windows 11 (x86-64), CPU | [Native Windows quick start](#native-windows-quick-start-first-pass-tested) (preferred candidate); WSL walkthrough below is provisional. |
| Already using Ubuntu 24.04 (x86-64), including WSL | [Step 2: Prepare Python](#2-prepare-python) |
| NVIDIA GPU | Complete the CPU tutorial first; GPU installation is a planned extension. |
| macOS, native Windows, other Linux or AMD GPU | Not yet covered or tested by this guide. See the [official installation documentation](https://stfc.github.io/janus-core/user_guide/installation.html). |

Allow several GB of free disk space for Linux, Python packages and model weights (10–20 GB of free space is a conservative starting allowance, not a measured requirement). An internet connection and, for initial WSL setup, permission to enable Windows features are required. A laptop with 8 GB RAM may be able to run this tiny example, but this has not been tested; 16 GB is a more comfortable starting point. Larger simulations can require substantially more memory.

## What you are installing

- **WSL 2 / Ubuntu:** a Linux environment that runs inside Windows, without replacing Windows.
- **Python:** the language used by the simulation packages.
- **ASE (Atomic Simulation Environment):** handles atomic structures and file formats.
- **MACE:** a machine-learned interatomic potential that predicts quantities such as energy and forces from atomic structures.
- **Janus-core:** a toolkit that lets you use MACE and other potentials for calculations such as geometry optimization and molecular dynamics. You will use its command-line interface rather than write a simulation program.

A pretrained model is like a ready-to-use approximation to a potential-energy surface. You do not need to train it yourself. The tutorial uses a small MACE-MP materials model, not an electronic-structure solver.

## 1. Set up Ubuntu on Windows

Skip this section if you already have a working Ubuntu 24.04 environment. On an existing WSL installation, do not reinstall or unregister your distribution.

**Where to type:** Windows PowerShell, not Python. Open Start, search for PowerShell, right-click, select **Run as administrator**.

Check whether WSL is already installed:

~~~powershell
wsl --list --verbose
~~~

If Ubuntu 24.04 is not installed, run:

~~~powershell
wsl --install -d Ubuntu-24.04
~~~

Restart Windows if requested. Open **Ubuntu 24.04** from the Start menu. On first launch, create a Linux username and password. Password characters are invisible when typed; that is normal. Keep this password.

**Checkpoint:** You should now see an Ubuntu terminal with a prompt resembling yourname@computer:~$. From PowerShell, you can check that your Ubuntu distribution is running as WSL version 2 using the list command above.

If this fails, use [Microsoft's official WSL instructions](https://learn.microsoft.com/windows/wsl/install), especially the troubleshooting guidance. On a managed university computer you may need IT assistance.

## 2. Prepare Python

**Where to type from now on:** Ubuntu terminal (not PowerShell, not the Python interactive prompt). Copy only the commands in the code blocks and press Enter. If a command fails, do not continue to the next step until it is resolved.

Install the system tools:

~~~bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
python3 --version
~~~

Ubuntu 24.04 normally provides Python 3.12. This guide targets that version.

Create a working folder in the Linux home directory (avoiding /mnt/c for this exercise), then create a virtual environment:

~~~bash
mkdir -p ~/janus-tutorial
cd ~/janus-tutorial
python3 -m venv .venv
source .venv/bin/activate
~~~

A virtual environment keeps the packages for this project separate from your system Python and other projects.

**If you see `ensurepip is not available`:** Python itself can be installed even when the Ubuntu package needed to initialize virtual environments is missing. This exact error occurred during local preflight. Complete the `sudo apt install` step above and retry in your tutorial directory. If the system requests an administrator password or approval, follow your institution's or computer's authorization process. Do not delete an existing environment or force installation into the system Python.

**Checkpoint:**

~~~bash
which python
python --version
~~~

The first command should show a path ending in janus-tutorial/.venv/bin/python. The prompt normally begins with (.venv). Do not use sudo pip or --break-system-packages.

## 3. Install Janus-core and MACE

Remain in the activated environment. First install the CPU build of PyTorch (the numerical engine MACE uses), then Janus-core with its MACE optional dependencies:

~~~bash
python -m pip install --upgrade pip
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install 'janus-core[mace]==0.9.9'
~~~

This can involve large downloads and may take a while. Janus-core is pinned to the version used for the documentation review (0.9.9); the remaining packages are resolved by pip, so this is not a complete dependency lock. The CPU-only PyTorch install is intended to avoid unnecessary CUDA packages; verify the resulting build below.

**Checkpoint:**

~~~bash
python -m pip check
janus --version
janus singlepoint --help
janus geomopt --help
python -c "import torch; print('PyTorch:', torch.__version__); print('CUDA build:', torch.version.cuda)"
~~~

You should see no broken dependency errors, Janus version 0.9.9 and the help screens. CUDA build: None is normal for CPU-only PyTorch. If it reports a CUDA build, CPU calculations can still work but the installed environment is not CPU-only.

Save the exact resolved versions for reproducibility:

~~~bash
python -m pip freeze > environment.txt
~~~

## 4. Create your first atomic structure

You need an input structure before running a calculation. We will generate an eight-atom cubic diamond silicon cell using ASE, with one atom slightly displaced so that the geometry optimizer has something to do.

~~~bash
python -c "from ase.build import bulk; from ase.io import write; a = bulk('Si', 'diamond', a=5.43, cubic=True); a.positions[0,0] += 0.15; write('silicon.xyz', a, format='extxyz')"
ls -l silicon.xyz
head -n 3 silicon.xyz
~~~

This is a self-contained teaching structure, not an experimental dataset. The displacement and lattice parameter are in angstroms. The first line should be 8 (the atom count); the second includes the periodic cell information. The file is extended XYZ, which stores the cell and periodic boundary conditions as well as atomic positions.

**Checkpoint:** silicon.xyz exists in the current working folder and contains eight atoms.

## 5. Run your first energy calculation

A **single-point calculation** predicts energy, forces and other supported properties for a structure without moving its atoms.

~~~bash
janus singlepoint --struct silicon.xyz --arch mace_mp --model small --device cpu --out silicon-before.extxyz --no-tracker
~~~

Here is what each part means:

| Option | Meaning |
| --- | --- |
| singlepoint | Evaluate the existing geometry. |
| --struct | Input structure file. |
| --arch mace_mp | Use the materials-focused MACE calculator. |
| --model small | Explicitly use the small MACE-MP-0 model; do not rely on changing upstream defaults. |
| --device cpu | Run on the processor rather than a GPU. |
| --out | Save calculated properties to this file. |
| --no-tracker | Disable optional carbon-emissions tracking for this exercise. |

The first calculation may download model weights. Read the model's license and use trusted upstream models only. The next calculation using the same cached model should normally not need to download it again.

**Checkpoint:**

~~~bash
ls -l silicon-before.extxyz
ls janus_results
head -n 2 silicon-before.extxyz
~~~

The result should contain the same eight atoms plus calculated properties, including mace_mp_energy (total energy in eV). Logs and a YAML summary are normally written under janus_results. File creation alone does not prove that a calculation is scientifically valid.

## 6. Run your first geometry optimization

A **geometry optimization** moves the atoms toward a local minimum of the model's potential energy. In this exercise we keep the lattice fixed.

~~~bash
janus geomopt --struct silicon.xyz --arch mace_mp --model small --device cpu --fmax 0.05 --steps 100 --out silicon-after.extxyz --no-tracker
~~~

- fmax is the force convergence threshold, in eV/angstrom. The optimizer aims to reduce the largest atomic force magnitude below 0.05 eV/angstrom.
- steps is a maximum, not a guarantee of convergence.
- We deliberately omit cell-optimization options; changing lattice vectors is a separate scientific choice.

You should see a table of optimization steps, energies and maximum forces. If the run stops at the step limit without reaching the target, it has not converged.

**Checkpoint:**

~~~bash
ls -l silicon-after.extxyz
ls janus_results
~~~

Inspect the final optimization output and log. Reaching a local minimum is not the same as finding the global minimum.

## 7. Check what you calculated

Read both output files using ASE; this does not run another simulation.

~~~bash
python -c "from ase.io import read; a=read('silicon-before.extxyz'); b=read('silicon-after.extxyz'); print('Energy before (eV):', a.info['mace_mp_energy']); print('Energy after (eV):', b.info['mace_mp_energy'])"
python -c "from ase.io import read; import numpy as np; a=read('silicon-before.extxyz'); b=read('silicon-after.extxyz'); print('Max force before (eV/A):', np.linalg.norm(a.arrays['mace_mp_forces'], axis=1).max()); print('Max force after (eV/A):', np.linalg.norm(b.arrays['mace_mp_forces'], axis=1).max())"
~~~

For this deliberately perturbed structure, the expected qualitative outcome is a lower energy and a final maximum force at or below 0.05 eV/angstrom (allow for minor floating-point differences). Check that the atom count and periodic cell remain unchanged. The first prepared native Windows run gave -42.856214 eV before and -42.953633 eV after, with final maximum force 0.044385 eV/angstrom; see the audit for exact results and limitations. These are observed values, not universal tolerances.

If the keys are missing, inspect the stored properties with:

~~~bash
python -c "from ase.io import read; a=read('silicon-after.extxyz'); print(a.info.keys()); print(a.arrays.keys())"
~~~

Do not silently substitute a different energy or force quantity.

**Optional automatic check (for humans and agents):** Download [check_results.py](scripts/check_results.py) to your tutorial folder (save the raw Python file, not the GitHub HTML page), then run it inside your activated environment:

~~~bash
python check_results.py silicon-before.extxyz silicon-after.extxyz
~~~

The script prints a JSON report with energy, maximum atomic force and PASS/FAIL, and returns a nonzero exit code on failure. It checks the fixed-cell eight-silicon-atom teaching example only. To test its decision logic without any extra Python packages, run `python check_results.py --self-test`. The ten synthetic tests and the first real native Windows ASE/Janus file-reading test have passed. A PASS does not establish the model identity, physical accuracy, or suitability for your own research; confirm these separately.

To inspect your files in Windows File Explorer, run the following in Ubuntu:

~~~bash
explorer.exe .
~~~

The current folder opens in Windows on a WSL installation. A crystal visualization program such as [OVITO](https://www.ovito.org/) can open extended XYZ files; load the before and after structures separately to compare them visually. The command-line checks above are sufficient for completing this tutorial.

**You have finished the introductory exercise when you can:**

- [ ] Open the terminal and activate the right Python environment.
- [ ] Generate or locate an input structure.
- [ ] Run a single-point calculation with a named model and device.
- [ ] Run a geometry optimization and verify force convergence.
- [ ] Locate the output, explain its units and compare the before/after energy.

## 8. Return tomorrow / run your own calculation

You do not need to reinstall every time. Open Ubuntu and run:

~~~bash
cd ~/janus-tutorial
source .venv/bin/activate
~~~

To try your own material, copy a CIF or extended XYZ file into the working folder. Confirm the chemical composition, cell and periodic boundary conditions. Replace the input filename in the tutorial commands, use new output filenames, and start with a small structure.

For research, you may consider the MACE-MPA-0 model (identifier: medium-mpa-0, supported by recent MACE versions) rather than the small example model. This is a model choice, not an automatic accuracy guarantee. See the [MACE foundation model documentation](https://mace-docs.readthedocs.io/en/latest/guide/foundation_models.html) for training datasets, model licenses, citations and supported applications. Use exactly the same model and relevant numerical settings when comparing energies.

## Troubleshooting

| What you see | What to check |
| --- | --- |
| wsl is not recognized | Check Windows version and the official WSL installation instructions. |
| sudo asks for a password but nothing appears | Type your Ubuntu password and press Enter; no characters are displayed. |
| python / janus: command not found | Make sure you are in Ubuntu, in the correct folder, and have activated .venv. |
| ensurepip is not available | Install python3-venv using Step 2 and retry in the tutorial directory. |
| externally-managed-environment | Create and activate the virtual environment in Step 2; do not override system Python protections. |
| No such file or directory | Run pwd and ls to check your working folder and spelling (Linux is case-sensitive). |
| Package installation fails | Check Python version, internet connection and the first substantive pip error. Consult Janus/PyTorch installation documentation; do not randomly downgrade packages. |
| Model download fails | Check access to the official model host and available disk space. Do not download arbitrary checkpoints. |
| CUDA is unavailable | This tutorial uses --device cpu; a GPU is not required. |
| Killed / out of memory | Close other memory-heavy programs, keep the example small and check free memory with free -h. |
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

The first milestone is a verified CPU-only workflow. Further chapters are planned, not implemented: native macOS/Linux validation, NVIDIA CUDA setup under WSL, importing and viewing structures, YAML and Python workflows, short molecular dynamics, and a research-oriented defect screening example. Each new path should have a clean-environment test and recorded results before it is called supported.

## Official resources and citation

This independent guide complements, rather than replaces, the upstream documentation:

- [Janus-core repository](https://github.com/stfc/janus-core) · [installation](https://stfc.github.io/janus-core/user_guide/installation.html) · [command line](https://stfc.github.io/janus-core/user_guide/command_line.html) · [PyPI 0.9.9](https://pypi.org/project/janus-core/0.9.9/)
- [MACE repository](https://github.com/ACEsuit/mace) · [foundation models and citations](https://mace-docs.readthedocs.io/en/latest/guide/foundation_models.html)
- [ASE](https://ase-lib.org/) · [PyTorch installation](https://pytorch.org/get-started/locally/) · [Microsoft WSL](https://learn.microsoft.com/windows/wsl/install)

Please cite the software and model authors using their upstream citation instructions in research outputs.

## License

Original tutorial content and example code in this repository are available under the [BSD 3-Clause License](LICENSE). You are welcome to use, adapt, translate and redistribute them, including in academic and commercial settings, subject to the license terms. Retain the required copyright and license notices; do not imply endorsement by the authors.

This is an independent educational project, not an official Janus-core or MACE publication. Upstream software, pretrained model weights and third-party materials remain subject to their respective licenses; no model weights are redistributed here. Please credit the tutorial and cite the relevant upstream software and models when appropriate.
