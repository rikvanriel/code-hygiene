# plan-iteration-gate — (a) What's wrong with this plan?

### (a) What's wrong with this plan?

Failure modes: tight loops, unbounded state/queue growth, stale handles, injected input, blind suppression (try/except pass), missing fallback, unbounded per-item cost, ambiguous ownership, irreversible without guard, no verification signal, existing-workload breakage unchecked.

**Unstated premises** are failure modes too: list what the plan assumes (physical/geometric relation, API behaviour, device support, file format, measurement meaning) and verify each against source or a probe **first** — cheapest check, and a false premise invalidates its dependents while everything above it still looks consistent.

**Premises are claims about existing code — re-derive them from ground truth, not from the plan's own text.** Write the plan as a delta against the shipped code: verify the starting position against the tree (or a probe) before proposing; a wrong premise fails the plan even when the direction is right. Reading for internal consistency never validates a premise. An executed probe outranks quotation — run it in a throwaway worktree and remove the worktree after.

**Every promised test must be able to fail.** Run each promised case against the unmodified tree first: deciding cases must fail there, guards must pass. A test that passes either way governs nothing. When a rework moves a claim between sections, re-derive it at its new location — a corrected claim copied to the wrong place is a fresh falsehood. One shared rule beats a per-section exception when the same mechanism gives the same result; the plan justifies divergence, not the match.

**Voided premise:** when ground truth voids an assumption mid-iteration, list which conclusions fall and which survive; rebuild only on the survivors, and say so in the plan.

**Automation:** anything that changes state ships in observe-only (dry-run) mode first. The human sees the proposed diff before anything is applied. When a probe that was refusing a harmful behaviour is fixed, it starts log-only ("cert-only"): it records the reading and changes nothing. Turning it on is a separate step, gated on re-checking the gated field for each case/band. The log-only pass must not break the probe it rides on: if it fails, log absent/None and continue. Pin that with a test where the diagnostic raises.
