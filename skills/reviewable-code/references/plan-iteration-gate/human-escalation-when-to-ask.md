# plan-iteration-gate — Human escalation — when to ask

## Human escalation — when to ask

**Reviewers first:** send routing decisions to both reviewers first, as blind finalist briefs. Each ranks the finalists and names a pick. If main and both reviewers agree, proceed without the owner — unanimous agreement is what makes not waiting safe. Escalate only on: a split verdict; an irreversible or externally visible step; or an owner-taste call (push/landing, spend, product choices with no deciding evidence). Several reasonable options is not a reason to block: agreement of the three is the gate.

Ask only on these triggers (+ implicit from (c)/(d)/(e); keeps the role disjoint from socratic-spec, pre-plan divergent):

1. Spec ambiguity unresolvable from spec + discovery blocks step ordering.
2. Competing constraint tradeoff needs relaxation ("minimal fix" vs "extract helpers now"; perf target needs a bigger change than allowed).
3. Irreversible / externally visible / high-stakes step executes next and >1 path is still viable.
4. No convergence after 2 iterations at the same finding/scale → scope-change signal.
5. Implicit: a boundary only a human can settle (rollback downtime acceptable? canary %?) — convert to (1) or (2) with options.

How to ask: one sentence of blocked context; 2–4 concrete options with tradeoff (correctness/simplicity/cost); recommendation + what happens; what is blocked until answered.
