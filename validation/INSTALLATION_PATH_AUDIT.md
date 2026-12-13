# Installation path audit

Decision: do not designate WSL as the default until a native Windows route has been tested. Keep the existing tutorial as an explicitly provisional WSL route.

## Candidate paths

| Path | Purpose | Evidence status |
| --- | --- | --- |
| Windows + uv | Primary local candidate | First end-to-end reference run PASS (prepared workstation) |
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

The README's original commands were executed using the virtual environment's Windows executables. Single-point command: 19.3903 s; geometry optimization command: 9.8049 s, LBFGS reached the force target at iteration 10. Both exited successfully. Model log identified the cached checkpoint `20231210mace128L0_energy_epoch249model`, float64 CPU. Cache provenance and SHA256 are not yet verified; do not distribute the checkpoint. Model-loading and deprecated TorchScript warnings were observed; use only trusted upstream checkpoints.

The exact verifier from commit 6d7d4891efad15a308b477121b6830d03adeb00c read the actual output files and returned:

```json
{"status":"PASS","energy_before_eV":-42.8562140024699,"energy_after_eV":-42.95363346335132,"max_force_before_eV_per_A":1.33099354,"max_force_after_eV_per_A":0.04438463,"errors":[]}
```

First-pass verdict: native Windows is now the leading candidate, not a proven universally best path. Cold installation, independently sourced model download, repeated run and other platforms remain untested. These values are one observed reference, not a cross-platform acceptance tolerance or model accuracy benchmark.
