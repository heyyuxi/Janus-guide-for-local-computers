# Release candidate review — 2026-12-14

Candidate scope: native Windows 11 x64, CPU, one eight-atom silicon exercise, Janus-core 0.9.9, verified MACE-MP-0 small checkpoint. This is an educational preview, not a claim of general platform compatibility or scientific model accuracy.

## Completed evidence

- Local repeat runs and fresh hosted Windows reference checks, including model digest and both verifier invocations (see STATUS.md).
- Illustrated primary README, optional companion, 6 teaching SVGs, 12 real dedicated PowerShell screenshots and one staged GIF.
- Static check: 33 original PowerShell command lines preserved; 24 section anchors and all 19 visual asset references checked in the previous layout revision.
- Original local reference inputs/outputs, 100-package installed-version inventory and sanitized Janus logs/summaries preserved in [reference evidence](evidence/windows-local-reference/README.md).
- Final copy review clarifies interrupted setup, working-folder reuse and safety checks before loading the model.

## Technical gate — passed

[CI run 49147466843](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49147466843) at commit d9ff34375027b02e06d1738362a7929b62b45d92 completed successfully. Job 151186402713 ran ten synthetic tests, verified the official checkpoint, completed the reference calculation and returned PASS for both verifier invocations and the archived local outputs. All three reports gave identical values: -42.8562140024699 eV before, -42.95363346335132 eV after, 1.33099354 and 0.04438463 eV/angstrom maximum force. This evidence applies to that commit; subsequent documentation-only changes require their own final check.

## Actual public GitHub rendering

Opened the exact candidate README on GitHub using an isolated, unauthenticated headless Chrome profile (no personal browser profile or desktop capture). Initial narrow-window capture was clipped due to browser window sizing; actual device-metrics override was then used. Observed:

| Metric | Desktop | Emulated mobile |
| --- | ---: | ---: |
| Viewport (px) | 1440 | 390 |
| Article client width (px) | 1006 | 324 |
| Article scroll width (px) | 1006 | 324 |
| Primary README images loaded | 9/9 | 9/9 |
| Details elements | 7 | 7 |

Visually inspected the title area and a representative calculation section. The mobile article and images fit their viewport; code blocks retain their own horizontal scrolling and visible copy controls. The attempted Step 7 scroll capture landed in Step 5 (scroll/layout adjustment), so this is a sampled review, not a claim of full section-by-section visual inspection. No physical phone or assistive technology test performed. Added a copy-button and screenshot enlargement tip in the README. The temporary browser profile and screenshots are confined to the existing project test root, not published.

## Outstanding

- Independent first-time WinGet and human beginner walkthrough. No observed user-completion rate or time-to-first-result claim. Real physical mobile-device testing and full interactive accessibility review remain open.
- Local test root cleanup after explicit approval. At the read-only inventory the Windows test root contained 1,081,877,605 logical bytes (~1.01 GiB), including the single virtual environment, model comparison file, outputs and temporary capture material. Logical size is not necessarily physically reclaimable because package caches can share storage. Do not remove global caches or other environments. The earlier ambiguous WSL home .venv is excluded from automatic cleanup.
- Review and merge via protected main only after the candidate scope and known limitations are accepted. Do not mark a stable release or completed human validation prematurely.

Additional GUI recordings, other platforms and more GIFs are optional follow-up work rather than reasons to expand the current candidate indefinitely.
