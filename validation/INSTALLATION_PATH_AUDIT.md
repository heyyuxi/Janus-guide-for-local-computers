# Installation path audit

Decision: do not designate WSL as the default until a native Windows route has been tested. Keep the existing tutorial as an explicitly provisional WSL route.

## Candidate paths

| Path | Purpose | Evidence status |
| --- | --- | --- |
| Windows + uv | Primary local candidate | Virtual environment and dependency resolution observed; calculation pending |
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

The virtual environment was created successfully without administrator elevation. uv resolved 100 packages in 4.28 s and began downloading them. This is not total installation time, proof of import success, or a cold installation test. A separate uv-managed Python and a machine without preinstalled uv are still relevant for beginner testing. The WSL system repair is intentionally deferred.

## References

- [Janus installation documentation](https://stfc.github.io/janus-core/user_guide/installation.html)
- [uv PyTorch integration](https://docs.astral.sh/uv/guides/integration/pytorch/)
- [uv installation](https://docs.astral.sh/uv/getting-started/installation/)
