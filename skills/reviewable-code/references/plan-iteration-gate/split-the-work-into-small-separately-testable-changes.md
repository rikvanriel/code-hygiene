# plan-iteration-gate — Split the work into small, separately testable changes

### Split the work into small, separately testable changes

Each plan step is one mechanism that a reviewer can check on its own. Commit-level splitting rules (one logical change per commit, the 200-line seam check, bisectability) live in `change-splitting` GC-30..GC-34; this section is the plan-level shape those commits must fit. A plan whose steps cannot land as such commits is not ready.

- **Each step leaves the tree working.** It builds, and the relevant tests pass at that step — not only at the end. If step N passes only after step N+1, split further, or move the test (or seam) earlier.
- **Each step carries its own test.** Behaviour change: it fails on the parent step and passes here — fail-old/pass-new per step, not per series. No-behaviour-change refactor: prove equivalence instead (existing tests pass unchanged, or output is identical).
- **One purpose per step.** Separate behaviour, refactor, and test-only steps where practical, so a failure names its step. Bundling build+select (or fix+cleanup) in one step hides which half failed.
- **Order by dependency, then risk.** No step needs a later step to work. Cheapest deciding test and de-risking probe first: earliest signal, cheapest stop.
- **Each step rolls back alone.** Its own flag, or revert-safe against its parent. If reverting step N breaks later steps, the plan says so and orders accordingly.
- **Split test:** for this step alone, can the reviewer state what changed, which test proves it, and how to undo it? Any answer that needs the next step means split further.
