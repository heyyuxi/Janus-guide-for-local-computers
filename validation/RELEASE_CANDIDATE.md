# Release candidate review — 2026-12-14

Candidate scope: native Windows 11 x64, CPU, one eight-atom silicon exercise, Janus-core 0.9.9, verified MACE-MP-0 small checkpoint. This is an educational preview, not a claim of general platform compatibility or scientific model accuracy.

## Completed evidence

- Local repeat runs and fresh hosted Windows reference checks, including model digest and both verifier invocations (see STATUS.md).
- Illustrated primary README, optional companion, 6 teaching SVGs, 12 real dedicated PowerShell screenshots and one staged GIF.
- Static check: 33 original PowerShell command lines preserved; 24 section anchors and all 19 visual asset references checked in the previous layout revision.
- Original local reference inputs/outputs, 100-package installed-version inventory and sanitized Janus logs/summaries preserved in [reference evidence](evidence/windows-local-reference/README.md).
- Final copy review clarifies interrupted setup, working-folder reuse and safety checks before loading the model.

## Outstanding

- Confirm CI at the final candidate commit, and validate the preserved evidence against the current verifier.
- Rendered desktop/mobile review; independent first-time WinGet and human beginner walkthrough. No observed user-completion rate or time-to-first-result claim.
- Local test root cleanup after explicit approval. At the read-only inventory the Windows test root contained 1,081,877,605 logical bytes (~1.01 GiB), including the single virtual environment, model comparison file, outputs and temporary capture material. Logical size is not necessarily physically reclaimable because package caches can share storage. Do not remove global caches or other environments. The earlier ambiguous WSL home .venv is excluded from automatic cleanup.
- Review and merge via protected main only after the candidate scope and known limitations are accepted. Do not mark a stable release or completed human validation prematurely.

Additional GUI recordings, other platforms and more GIFs are optional follow-up work rather than reasons to expand the current candidate indefinitely.
