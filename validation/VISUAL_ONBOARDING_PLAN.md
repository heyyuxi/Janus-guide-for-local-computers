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

## Phase V2 — real screenshots (in progress)

Use a clean, dedicated Windows tutorial session. Capture actual application UI and command output; never depict a reconstructed terminal as a real screenshot. Reuse existing environment and saved output when appropriate; do not uninstall working tools simply to capture an installation.

| Priority | Asset (PNG) | Capture / annotation |
| --- | --- | --- |
| P0 | step-01-open-powershell | Start search for PowerShell; show ordinary launch, not administrator |
| P0 | step-02-uv-version | Captured and reviewed: real version check and returning demo prompt |
| P1 | step-03-install-uv | Actual WinGet installation on a fresh approved environment; note untested until captured |
| P0 | step-04-create-folder | Test-Path / Get-Location; show intended folder and collision branch separately |
| P0 | step-05-create-venv | Managed Python creation and Python 3.12.x output |
| P0 | step-06-install-janus | Successful install and dependency check; crop long output |
| P0 | step-07-janus-version | Captured and reviewed: Janus 0.9.9 and Python 3.12.4; CPU check remains a separate command |
| P1 | step-08-generate-structure | Input file and atom count 8 |
| P0 | step-09-model-check | Captured and reviewed: complete SHA256 on previously downloaded official file; fresh download not captured |
| P1 | step-10-singlepoint | Command and actual output file |
| P0 | step-11-geomopt | Final iteration, energy, maximum force and target |
| P0 | step-12-pass-output | Captured and reviewed: actual verifier PASS and measured results |
| P1 | step-13-results-folder | File Explorer showing what to retain and what takes space |

### Capture record — 2026-12-14 local date

Four reviewed PNGs (785 × 408 pixels) committed in `e0475a5e7eb6529d76ed6f46a45be4b55a3b39c7`. Captured only a dedicated Windows PowerShell console window, using the already validated test environment (uv 0.10.4, Janus-core 0.9.9, Python 3.12.4). The automated demo printed the commands and executed them; output is genuine. A generic prompt avoids exposing the personal path. No desktop or unrelated windows were captured. Long commands were recaptured with wrapping enabled. The complete visible content of all four PNGs was reviewed before uploading. No pixel edits were made. The model screenshot uses the previous test filename upstream-mace-small.model; the public tutorial uses reference.model. The verifier operated on saved reference results, not a newly run simulation. No fresh installation or manual typing is implied.

Published PNGs total 49,242 bytes. The temporary capture scripts and both initial/refined PNG sets remain inside the existing project test root for later cleanup; no dependency installation or cache purge occurred.

## Phase V3 — motion demos (pending)

| Asset (GIF) | Single task |
| --- | --- |
| open-powershell | Open Start, search, launch PowerShell |
| install-uv | Enter install command, show actual prompts and successful check; clearly mark any time cut |
| create-venv | Move into the tutorial folder, create the environment, check Python |
| run-first-calculation | Run the reference calculation and show result file; mark any time cut |
| run-verifier | Run verification and identify PASS |

Prioritize open-powershell and run-verifier. Add the others only if they solve a demonstrated comprehension problem; avoid forcing animated downloads on the main README. Prefer short focused clips, with a static text alternative and no rapid flashing. Show playback speed or cuts explicitly. No audio needed.

## Phase V4 — error examples (pending)

Capture or clearly label an illustration for uv not recognized, existing folder, wrong working directory, Python prompt, failed download and hash mismatch. Never execute a mismatched model. Link recovery to the canonical troubleshooting instructions.

## Phase V5 — integration and acceptance

- One screenshot / diagram, one teaching point. Use readable terminal font and tight crop; avoid tiny command text.
- Use consistent widths and annotation colors. Do not rely on color alone: add labels or arrows, and meaningful alt text. Avoid decorative visuals that displace instructions.
- Aim for roughly 250 KiB per static asset and 2 MiB per GIF as review budgets, not verified constraints. Compress and review at desktop and mobile widths. Use PNG for genuine screenshots; SVG for editable diagrams.
- Before public upload, check every pixel and frame for usernames, private paths, tokens, notifications and unrelated windows. Crop or redact faithfully. Keep a capture record: source environment, date, command, whether cropped/redacted, and relevant commit.
- Use dedicated temporary directories and existing validated dependencies; never capture the user's desktop without appropriate authorization. Preserve evidence then clean only approved disposable files.
- Verify every image reference and command anchor; compare visual instructions against current README. Mark pending assets in this plan, not broken placeholders in public instructions.
- Human review remains pending: ask a genuine beginner to follow the guide and record where visuals reduce confusion. A diagram is not usability evidence.
