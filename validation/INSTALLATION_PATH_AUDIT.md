# Installation path audit

Decision: do not designate WSL as the default until a native Windows route has been tested. Keep the existing tutorial as an explicitly provisional WSL route.

## Candidate paths

| Path | Purpose | Evidence status |
| --- | --- | --- |
| Windows + uv | Primary local candidate | Two local runs and hosted Windows CI PASS |
| WSL2 + uv | Local fallback | Pending |
| WSL2 + apt/venv/pip | Existing draft | Preflight blocked by missing ensurepip support |
| Official Janus notebooks / Colab | Optional browser introduction | Upstream reuse candidate; not a local workflow |
| Native macOS/Linux | Future platform validation | Not tested |

Use the same eight-atom silicon example, explicit mace_mp/small model, CPU, fixed cell and 0.05 eV/angstrom force target. Compare complete setup success, user actions, time, newly required concepts, administrator privileges, installation size, and maintenance burden. Record preexisting tools and warm caches; do not represent a prepared workstation as a clean beginner machine. No numerical ranking until evidence is available.

## Native Windows first pass

Observed 2026-12-14 local date: Windows x86-64, uv 0.10.4, preexisting Python 3.12.4 from an Anaconda installation, approximately 113 GB free on C:. In a newly created independent working directory:

```powershell
uv venv --python 3.12
uv pip install --python .\.venv\Scripts\python.exe --torch-backend cpu 'janus-core[mace]==0.9.9'
```

The virtual environment was created successfully without administrator elevation. uv resolved 100 packages in 4.28 s, prepared 78 packages in 19.34 s, installed 100 packages in 7.09 s, and reported compatible dependencies. The overall remote setup process took 35.95 s. Janus 0.9.9, ASE 3.30.0, MACE 0.3.17 and PyTorch 2.15.0+cpu (CUDA build None) were confirmed. This is not a cold installation test. A separate uv-managed Python and a machine without preinstalled uv are still relevant for beginner testing. The WSL system repair is intentionally deferred.

## References

- [Janus installation documentation](https://stfc.github.io/janus-core/user_guide/installation.html)
- [uv PyTorch integration](https://docs.astral.sh/uv/guides/integration/pytorch/)
- [uv installation](https://docs.astral.sh/uv/getting-started/installation/)

## Native Windows reference result

The README's original commands were executed using the virtual environment's Windows executables. Single-point command: 19.3903 s; geometry optimization command: 9.8049 s, LBFGS reached the force target at iteration 10. Both exited successfully. Model log identified the cached checkpoint `20231210mace128L0_energy_epoch249model`, float64 CPU. The initial cache provenance was uncertain; subsequent direct upstream download and hash comparison are recorded below. Do not distribute the checkpoint. Model-loading and deprecated TorchScript warnings were observed; use only trusted upstream checkpoints.

The exact verifier from commit 6d7d4891efad15a308b477121b6830d03adeb00c read the actual output files and returned:

```json
{"status":"PASS","energy_before_eV":-42.8562140024699,"energy_after_eV":-42.95363346335132,"max_force_before_eV_per_A":1.33099354,"max_force_after_eV_per_A":0.04438463,"errors":[]}
```

First-pass verdict: native Windows is now the leading candidate, not a proven universally best path. A repeat run, upstream checkpoint byte comparison and independent hosted setup are recorded below. Manual first-time onboarding and other platforms remain untested. These values are one observed reference, not a cross-platform acceptance tolerance or model accuracy benchmark.

## Repeat run and upstream checkpoint check (2026-12-14 local date)

Reused the same native Windows virtual environment, created a new repeat-01 working subdirectory, regenerated the input and ran the original two CLI commands and verifier. The process exited 0 (remote runtime 21.76 s, including release metadata query, setup and verification; not a standalone performance benchmark). LBFGS again converged at iteration 10. The verifier returned the exact same four displayed floating-point values as the first run and no errors. This establishes same-environment repeatability for this example, not independent-machine reproducibility.

Official release: https://github.com/ACEsuit/mace-foundations/releases/tag/mace_mp_0 . The upstream MACE source maps small to the corresponding ACEsuit release asset. The release metadata reported 32,581,838 bytes and no published digest. Downloaded the asset directly from https://github.com/ACEsuit/mace-foundations/releases/download/mace_mp_0/2023-12-10-mace-128-L0_energy_epoch-249.model into the test root, without executing that new download. Both the fresh download and the cached checkpoint had SHA256:

```text
2ddb079cee0e131eaaf6912ba581b394551ead283e95c99cfe78c605d10b5736
```

Hash comparison returned MATCH=True, exit 0. This is our independently measured digest of the official release download, not an upstream-signed checksum. The reference calculations used the byte-identical cache. Do not disable PyTorch security settings to load arbitrary model files.

## Storage

Prior to this repeat, the Windows test root contained approximately 1000.35 MiB of logical file sizes (including the single venv); WSL test remnants totalled 44 KiB. Shared MACE cache was 318.29 MiB and uv's incremental physical cache cost was not measured. The repeat reused the same venv; the comparison download added approximately 31.07 MiB plus small repeat outputs. No shared caches were removed. Follow the lifecycle policy in AGENTS.md.

## Hosted Windows confirmation

GitHub Actions [run 49140639609](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49140639609), job 151164510694, completed successfully on 2026-12-13 UTC (2026-12-14 local date). The windows-2025 runner used a fresh uv-managed CPython 3.12.12 environment, with persistent uv caching disabled, Janus 0.9.9, ASE 3.30.0, MACE 0.3.17 and PyTorch 2.15.0+cpu. The job log confirms all ten synthetic tests passed, the official checkpoint hash check succeeded, LBFGS converged at iteration 10, and the actual-file verifier returned PASS.

| Quantity | Local (both runs) | Hosted Windows |
| --- | --- | --- |
| Initial energy (eV) | -42.8562140024699 | -42.8562140024699 |
| Final energy (eV) | -42.95363346335132 | -42.95363346335132 |
| Initial max force (eV/angstrom) | 1.33099354 | 1.33099354 |
| Final max force (eV/angstrom) | 0.04438463 | 0.04438463 |

The hosted runner used an explicit verified checkpoint path, whereas the local tutorial used the small model alias. This is independent-environment evidence for the numerical workflow, not a physical beginner-machine test. CI provisions uv via an action rather than WinGet; the manual install prompts and first-time user walkthrough remain untested. Exact equality here is observed, not a general tolerance requirement.
