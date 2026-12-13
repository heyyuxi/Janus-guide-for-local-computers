# Beginner experience review

## Scope and evidence

Maintainer desk review of the native Windows PowerShell tutorial, not a human usability study. Reviewed the complete README, agent instructions, earlier real Windows runs and hosted CI results. No new local environment was created. The user-facing manual WinGet installation remains untested on a fresh machine.

## Issues addressed

| Barrier | Revision |
| --- | --- |
| Unclear platform requirements | Explain x64 Windows check, CPU-only scope and expected outcome before installation. |
| Terminal versus Python prompt | Explain command entry, prompt and waiting for completion. |
| Existing tutorial directory | Check whether it exists before creating it; stop instead of overwriting. |
| Existing Python or Anaconda dependencies | Use uv-managed Python, already tested on hosted Windows. |
| Unexpected warnings | Distinguish known CPU/TorchScript warnings from actual failed commands. |
| Implicit model download or changed model alias | Download the official reference checkpoint explicitly and compare measured SHA256 before loading. |
| Long Python command looks like a coding assignment | Clarify that it is a complete copy-and-paste command. |
| Interpreting output | Show the before/after reference numbers and force threshold, with scientific limitations. |
| Verifier download changes over time | Pin the known tested verifier revision and check both that revision and the current repository version in CI. |
| Unclear cleanup | Identify which result files to preserve and explain shared caches versus the tutorial environment. |

The explicit checkpoint path and SHA256 gate add two commands in exchange for clearer provenance and avoiding loading an unexpected cached model. The earlier hosted run used an absolute checkpoint path; the revised CI exercises the tutorial's relative path and output reading. [Revised CI run 49141878464](https://github.com/heyyuxi/janus-mace-for-beginners/actions/runs/49141878464) completed successfully. Both verifier invocations returned PASS and the four reference numerical values were identical to previous runs. This is technical evidence, not a human usability study.

## Human walkthrough protocol (pending)

Recruit a volunteer who has never used a Python virtual environment. Use a supported Windows x64 machine; ideally uv is not already installed. Obtain consent before capturing observations. Do not collect private files, passwords or full terminal history.

1. Ask the participant to reach their first verified silicon calculation using only the README, without unsolicited help.
2. Record start/end time, any required administrative prompts, first meaningful error, number and type of help requests, and whether each checkpoint is understood. Separate download time from active interaction.
3. Ask the participant to locate the results, state the meaning of the energy and maximum force, and explain why a passing result is not proof of model accuracy.
4. Ask them to reopen PowerShell and resume without reinstalling; confirm they understand how to preserve results before cleanup.
5. Record whether they reached the result; log observed barriers and revise the tutorial before making broader ease-of-use claims.

No participant data or timing is available yet. The goal of a low-friction first calculation remains a design objective, not an observed usability result.

## Upstream references

- [uv installation / WinGet](https://docs.astral.sh/uv/getting-started/installation/)
- [uv CLI and managed Python](https://docs.astral.sh/uv/reference/cli/)
