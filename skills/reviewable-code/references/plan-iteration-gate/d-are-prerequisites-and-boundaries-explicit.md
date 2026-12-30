# plan-iteration-gate — (d) Are prerequisites and boundaries explicit?

### (d) Are prerequisites and boundaries explicit?

- Upstream CONTRIBUTING/CLAUDE/AGENTS found? Which file, which section?
- External dependency version pinned? Which artifact/control?
- External identifiers (model, repo, package, dataset) verified to resolve in their primary catalog/API before being named in the plan; an unresolved slug gets searched or recorded as unverified — plausibility is not evidence.
- Combined stage gated behind ONE tree containing every change it exercises (merged tree built + CPU-gated first); two halves proven separately don't schedule a stage needing both.
- Irreversible step guarded (backup, flag, canary, confirmation)?
- Existing tests/build listed as non-interference signal (command + expected)?
- Scope limits written (what this plan does NOT do, and why)?
