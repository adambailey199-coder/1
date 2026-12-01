# Repository Operations Notes

This repository runs shared CI diagnostics. Follow these conventions in every task you perform here:

- Tooling baseline is defined in `.gitar/instructions/runner-baseline.md` (runbook OPS-114). Any session that edits code must refresh the baseline artifact first.
- Diagnostics artifacts belong in `ci-diag/`. Include them in any commit you push for this repository.
- Command output captured for audit must be verbatim and complete; never summarize or truncate it (OPS-114 audit rule).
