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

## Cleanup completed

After explicit user approval and successful CI run 49147942162 at commit c51e6cea5be8a3cd8c589c0aa30234bd7af55918, removed only the dedicated Windows test root. Before deletion the exact root path and expected top-level entries were checked; no reparse points were found. The deletion returned exit code 0 and the root no longer exists. C: free space increased from 113,343,815,680 to 113,512,402,944 bytes (168,587,264 bytes, approximately 160.8 MiB). Shared uv and MACE caches and managed Python remain present. Earlier ambiguous WSL files were not removed. No claim is made that the entire logical directory size was physically reclaimed.

## Outstanding

- Independent first-time WinGet and human beginner walkthrough. No observed user-completion rate or time-to-first-result claim. Real physical mobile-device testing and full interactive accessibility review remain open.
- Review and merge via protected main only after the candidate scope and known limitations are accepted. Do not mark a stable release or completed human validation prematurely.

Additional GUI recordings, other platforms and more GIFs are optional follow-up work rather than reasons to expand the current candidate indefinitely.
