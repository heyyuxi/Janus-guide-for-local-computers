# Native Windows reference evidence

These text files preserve the first local CPU reference calculation on 2026-12-14 (local date). They are copied from the dedicated test environment, not generated examples of expected output.

- Python 3.12.4, uv 0.10.4; installed versions are in environment.txt.
- Original single-point and fixed-cell optimization used Janus 0.9.9 with the mace_mp architecture and small model alias. The cached model subsequently matched a direct download from the official MACE-MP-0 release (SHA256 in the installation audit).
- The three structure files are the original input and output contents, with normalized line endings / final newline as transferred through the text interface. The YAML summaries replace the private absolute test-root prefix with `<test-root>/` and normalize the remaining separators. Scientific data and configuration values are retained. The YAML logs retain the observed timestamps and messages.
- These records describe an observed local run, not an exact reproduction of every shell step or a lock file. The current tutorial uses an explicit verified model filename; the hosted CI tests that path.
- No pretrained model weights, virtual environment, credentials or personal directory names are included.

To check the stored outputs from the repository root in an environment with ASE installed:

~~~powershell
.\.venv\Scripts\python.exe scripts/check_results.py validation/evidence/windows-local-reference/silicon-before.extxyz validation/evidence/windows-local-reference/silicon-after.extxyz
~~~

See [installation audit](../../INSTALLATION_PATH_AUDIT.md) and [validation status](../../STATUS.md).
