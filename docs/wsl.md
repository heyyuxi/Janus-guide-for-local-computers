# Optional WSL / Ubuntu installation (provisional)

**Not required for the Windows beginner tutorial.** Native Windows + uv is the leading local route. This alternate installation walkthrough is preserved for users who specifically need Linux; it has not passed end-to-end validation. Local preflight stopped at missing venv support. See [installation audit](../validation/INSTALLATION_PATH_AUDIT.md).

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


## After installation

The reference calculation and scientific checks are described in the [main tutorial](../README.md). Those commands target PowerShell: in an activated Linux virtual environment use `python` and `janus` instead of Windows executable paths; use Linux commands for navigating files. This adaptation has not yet been tested. Do not treat this as a verified fallback.
