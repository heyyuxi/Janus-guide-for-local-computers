# Visual onboarding plan

Goal: make the verified CPU reference exercise approachable to a first-time Windows user. Show the action, success state and recovery without increasing the required software or creating a second command source.

## Content architecture

- README.md: canonical executable steps, compact visual orientation and reference outcome.
- docs/visual-guide.md: short See → Do → Check companion with links to canonical sections.
- docs/visuals/diagrams/: original SVG diagrams with descriptive alt text.
- docs/visuals/screenshots/ and docs/visuals/gifs/: create only when actual captures are available. No empty placeholder images or broken links.

## Phase V1 — structure and diagrams (implemented)

| Asset | Status |
| --- | --- |
| workflow-overview.svg | Created: five-stage process |
| terminal-anatomy.svg | Created: clearly labeled illustration |
| reference-result.svg | Created: observed numerical evidence, rounded |
| open-powershell-steps.svg | Created: illustrated navigation; not a Start-menu screenshot |
| python-environment-output.svg | Created: selected actual Windows CI log lines |
| dependency-install-output.svg | Created: selected actual Windows CI log lines |

## Phase V2 — real screenshots (in progress)

Use a clean, dedicated Windows tutorial session. Capture actual application UI and command output; never depict a reconstructed terminal as a real screenshot. Reuse existing environment and saved output when appropriate; do not uninstall working tools simply to capture an installation.

| Priority | Asset (PNG) | Capture / annotation |
| --- | --- | --- |
| P0 | step-01-open-powershell | Interim: illustrated navigation added; genuine Start-menu capture pending |
| P0 | step-02-uv-version | Captured and reviewed: real version check and returning demo prompt |
| P1 | step-03-install-uv | Actual WinGet installation on a fresh approved environment; note untested until captured |
| P0 | step-04-create-folder | Captured: actual Test-Path before/after and creation of a demo subfolder; existing-folder True branch now captured separately; Get-Location not captured |
| P0 | step-05-create-venv | Interim: diagram with actual hosted Windows creation log; local screenshot pending |
| P0 | step-06-install-janus | Partial: actual post-install check plus selected hosted installation log diagram; installation recording pending |
| P0 | step-07-janus-version | Captured and reviewed: Janus 0.9.9 and Python 3.12.4; CPU check captured separately |
| P1 | step-08-generate-structure | Captured: newly generated input and atom count 8 |
| P0 | step-09-model-check | Captured and reviewed: complete SHA256 on previously downloaded official file; fresh download not captured |
| P1 | step-10-singlepoint | Captured: actual new single-point command, exit 0, output present |
| P0 | step-11-geomopt | Captured: new optimization rows, final iteration 10 and fmax 0.044385; target given in tutorial |
| P0 | step-12-pass-output | Captured and reviewed: actual verifier PASS and measured results |
| P1 | step-13-results-folder | Partial: real terminal listing and file roles captured; File Explorer pending |

### Capture record — 2026-12-14 local date

Four reviewed PNGs (785 × 408 pixels) committed in `e0475a5e7eb6529d76ed6f46a45be4b55a3b39c7`. Captured only a dedicated Windows PowerShell console window, using the already validated test environment (uv 0.10.4, Janus-core 0.9.9, Python 3.12.4). The automated demo printed the commands and executed them; output is genuine. A generic prompt avoids exposing the personal path. No desktop or unrelated windows were captured. Long commands were recaptured with wrapping enabled. The complete visible content of all four PNGs was reviewed before uploading. No pixel edits were made. The model screenshot uses the previous test filename upstream-mace-small.model; the public tutorial uses reference.model. The verifier operated on saved reference results, not a newly run simulation. No fresh installation or manual typing is implied.

Published PNGs total 49,242 bytes. The temporary capture scripts and both initial/refined PNG sets remain inside the existing project test root for later cleanup; no dependency installation or cache purge occurred.

## Phase V3 — motion demos (in progress)

| Asset (GIF) | Single task |
| --- | --- |
| open-powershell | Open Start, search, launch PowerShell |
| install-uv | Enter install command, show actual prompts and successful check; clearly mark any time cut |
| create-venv | Move into the tutorial folder, create the environment, check Python |
| run-first-calculation | Run the reference calculation and show result file; mark any time cut |
| run-verifier | Completed: staged four-frame GIF from real command execution and output; link and static alternative |

Prioritize open-powershell and run-verifier. Add the others only if they solve a demonstrated comprehension problem; avoid forcing animated downloads on the main README. Prefer short focused clips, with a static text alternative and no rapid flashing. Show playback speed or cuts explicitly. No audio needed.

## Phase V4 — error examples (in progress)

Batch 2 capture record (2026-12-14 local date): commit `0890cdc05b84859bee7a3b34671ebf2ac4a4b119` adds three reviewed 785 × 408 PNGs and one 785 × 408 GIF (4 frames, durations 1400/2500/2000/4500 ms, 10,100 bytes). Only the dedicated demo console was captured. The folder demonstration creates a subfolder within the existing test root, generates an eight-atom silicon input with the existing environment, and runs a new geometry optimization with the previously verified official checkpoint. Actual LBFGS rows are shown; other logs are omitted to avoid exposing private paths. The final maximum force was 0.044385 eV/angstrom at iteration 10. The GIF stages show an actual verifier invocation on saved outputs with a generic prompt; it is not a continuous real-time screen recording. All source frames were visually checked; no new dependencies were installed. Temporary capture files remain confined to the existing test root.

Capture or clearly label an illustration for uv not recognized, existing folder, wrong working directory, Python prompt, failed download and hash mismatch. Never execute a mismatched model. Link recovery to the canonical troubleshooting instructions.

Batch 3 capture record (2026-12-14 local date): commit `694027a993988403bd9e31cf3e4244467a249813` adds five reviewed 785 × 408 PNGs. A new single-point calculation in the existing demo subfolder completed with exit code 0; routine log lines were omitted. Actual output filenames were listed. Test-Path was executed in the correct folder and in its parent to demonstrate True/False, and on an existing example folder to demonstrate the collision check without deleting or overwriting anything. Existing dependency check returned 100 compatible packages; PyTorch reported 2.15.0+cpu and CUDA build None. Generic demo prompts do not expose personal paths. No new dependency installation, new virtual environment or unrelated desktop capture. The five files were visually inspected before upload. First-time installation and other error examples remain pending.

## Phase V5 — integration and acceptance (in progress)

Installation visuals supplement (2026-12-14 local date): the existing workstation has a uv-managed Python 3.13.5, not a uv-managed 3.12. Rather than download another interpreter solely for a picture, we used the existing successful hosted Windows CI run 49141878464 (job 151168497684) to reproduce selected actual output lines in two clearly labeled SVG teaching diagrams. The PowerShell navigation diagram is schematic and makes no claim about actual Windows UI pixels. No additional interpreter or dependencies installed; no files deleted on the workstation. The real fresh WinGet and human onboarding gaps remain open. The prior PR head c7e31029b9eac03ad19c74d1647be9a9b08ba0e5 also passed CI (run 49146283682).

- One screenshot / diagram, one teaching point. Use readable terminal font and tight crop; avoid tiny command text.
- Use consistent widths and annotation colors. Do not rely on color alone: add labels or arrows, and meaningful alt text. Avoid decorative visuals that displace instructions.
- Aim for roughly 250 KiB per static asset and 2 MiB per GIF as review budgets, not verified constraints. Compress and review at desktop and mobile widths. Use PNG for genuine screenshots; SVG for editable diagrams.
- Before public upload, check every pixel and frame for usernames, private paths, tokens, notifications and unrelated windows. Crop or redact faithfully. Keep a capture record: source environment, date, command, whether cropped/redacted, and relevant commit.
- Use dedicated temporary directories and existing validated dependencies; never capture the user's desktop without appropriate authorization. Preserve evidence then clean only approved disposable files.
- Verify every image reference and command anchor; compare visual instructions against current README. Mark pending assets in this plan, not broken placeholders in public instructions.
- Human review remains pending: ask a genuine beginner to follow the guide and record where visuals reduce confusion. A diagram is not usability evidence.

### Visual-first README desk review

The main README now keeps the full step-by-step procedure and its core illustrations together. Added an eight-step navigation row; placed real input, single-point and optimization captures next to the corresponding checks; promoted the tested verifier to the primary result check. Manual energy and force inspection, software background, hardware notes and option explanations are expandable. The visual companion is optional. No numerical parameters or executable PowerShell command lines changed (33 original lines retained; 30 visible by default). Before and after the layout revision, visible non-code word counts using the same whitespace-based method were 2,917 and 2,155 respectively (about 26% fewer); this is a document metric, not a measured cognitive-load improvement. Static inspection confirmed 24 section-anchor references and seven matched details blocks. All 18 referenced PNG/SVG files plus the GIF are present in the PR file list. The previous head b17b1b9edd88ea15b1224a65caf79a0d6ee2ed2e passed CI run 49146598121. No desktop/mobile rendered-page test or human usability study was performed in this revision. No workstation files were created or deleted.
