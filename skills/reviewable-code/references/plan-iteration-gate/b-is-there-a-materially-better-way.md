# plan-iteration-gate — (b) Is there a materially better way?

### (b) Is there a materially better way?

Not just split — arch, tradeoff, reuse, ordering, cost.

**Enumerate before choosing.** On any non-trivial problem, list **6–24 mechanism-distinct approaches** (families, not parameter settings) before committing. One line each: mechanism + predicted failure + cheapest test that could prove it wrong. Score survivors on **expected effectiveness, simplicity** (parts, new machinery, failure modes), **general applicability** (class or instance?), risk/reversibility and the cost of that test. Record rejected approaches and why — a rejected approach re-proposed in disguise costs a full round. Scale: trivial/settled → skip with one line why. Routine → 6–12. Stuck/high-stakes/irreversible → 12–24. Screening kills most; only survivors earn implementation. Top scorers are the finalists — later sections brief finalists, not the whole list.

Check against the survivors:

- Simpler arch / reuse an existing generic mechanism in repo or dependency.
- Outcome mechanism named directly: a historical analogy (the old CTSS scheduler's last-in-first-out queue, paging) is a hypothesis, not a requirement. Smallest viable core first; faithful-to-history variants are follow-ups.
- Cheaper/stronger tradeoff (batch vs per-item, push vs poll, memoize vs recompute, cache vs refetch).
- Parallelizable steps vs serialized — does ordering buy earlier signal?
- Existing upstream tooling already provides it — don't build.
- Different representation (structure, API shape, format) removes the seam that forced a split.
- Reserve by the unit the allocator counts (count reservation over positional fence — reuses the existing gate). Reservations stay work-conserving: they cap admission, never idle the resource while eligible work fits.
- Size slices/quanta/grace from a measured transfer cost (slice = measured round-trip cost ÷ target overhead fraction). Grant a short grace window before preempting — work that may finish inside it is cheaper finished than resumed.
- Two implementations of one thing → one generic?
- A reuse claim names its call site and what re-runs it on incremental rebuild; a new pass wearing a reuse label is new machinery. An unanswered incremental re-run question is a finding.
- Premature generalization vs duplication threshold.
- "No better way" must state the winning tradeoff explicitly (correctness/simplicity/cost/robustness), not assert it.
- **Do-nothing/park is the default outcome** if nothing beats it, not a failure: the active approach must beat it on pre-registered gates to displace it. A scratch finding the residual invisible/non-persistent lands the park with numbers — successful enumeration, not wasted work.
- **Static family first:** before building a measured/runtime correction, test the static family (an analytic/calibration/sync fix inside existing machinery; zero runtime cost). Correlate the residual at each instant with the candidate static drivers (rate, constant offset, depth/geometry). A residual that tracks a rate or sits constant is a static misfit — the runtime family then dies unbuilt.

Critique the given approach; don't redesign the goal. An alternative solving a different problem is scope creep. Skip only for trivial one-liners.
