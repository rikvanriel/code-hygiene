---
name: plan-iteration-gate
description: "Use when refining a draft plan, stuck iterating, or deciding whether to escalate to a human. Converges via 5Q loop."
version: 1.5.3
author: code-hygiene contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [stuck, plan, convergence, escalation]
    related_skills: [socratic-spec, project-discovery, self-review-gate, change-splitting]
---

# Plan Iteration Gate

Convergent phase: approved spec → plan.md, each step observable. Five questions per iteration; patch, re-ask all, loop to a clean sweep.

## Trigger

≥3 steps, ambiguous, irreversible, externally visible, high-stakes, or >2 iterations expected. Skip trivial one-liners.

## Loop — 5 questions per iteration

### (a) What's wrong with this plan?

Failure modes: tight loops, unbounded state/queue growth, stale handles, injected input, blind suppression (try/except pass), missing fallback, unbounded per-item cost, ambiguous ownership, irreversible without guard, no verification signal, existing-workload breakage unchecked.

**Unstated premises** are failure modes too: list what the plan assumes (physical/geometric relation, API behaviour, device support, file format, measurement meaning) and verify each against source or a probe **first** — cheapest check, and a false premise invalidates its dependents while everything above it still looks consistent.

**Premises are claims about existing code — re-derive them from ground truth, not from the plan's own text.** Write the plan as a delta against the shipped code: verify the starting position against the tree (or a probe) before proposing; a wrong premise fails the plan even when the direction is right. Reading for internal consistency never validates a premise. An executed probe outranks quotation — run it in a throwaway worktree and remove the worktree after.

**Every promised test must be able to fail.** Run each promised case against the unmodified tree first: deciding cases must fail there, guards must pass. A test that passes either way governs nothing. When a rework moves a claim between sections, re-derive it at its new location — a corrected claim copied to the wrong place is a fresh falsehood. One shared rule beats a per-section exception when the same mechanism gives the same result; the plan justifies divergence, not the match.

**Voided premise:** when ground truth voids an assumption mid-iteration, list which conclusions fall and which survive; rebuild only on the survivors, and say so in the plan.

**Automation:** anything that changes state ships in observe-only (dry-run) mode first. The human sees the proposed diff before anything is applied. When a probe that was refusing a harmful behaviour is fixed, it starts log-only ("cert-only"): it records the reading and changes nothing. Turning it on is a separate step, gated on re-checking the gated field for each case/band. The log-only pass must not break the probe it rides on: if it fails, log absent/None and continue. Pin that with a test where the diagnostic raises.

### Gate audit (before any plan ships)

Every gate, test, and acceptance number must be able to FAIL for the reason it claims:

- **Measurement test** (nothing under change to fail on): replace "fails on uncalibrated tree" with a numeric band from first principles (expected value from the stated constant/geometry) + two controls stated in advance — zero-input reads ~0, shuffled/permuted input loses the effect. Control with no possible corpus example = UNEVALUABLE, not failed. A "min-mean" selection is not zero; check its actual rate against the floor prediction. Zero control and slope share the SAME preprocessing, or the gate measures two things.
- **Window vs artifact:** a window narrower than the artifact's spread reads ~0 while the artifact sits outside it — and a fix that spreads wider then "wins" without changing anything visible. Sweep window widths (or fit the full profile) and cross-check the number against direct observation. Disagreement means the window is wrong, not the observation. Measure at the delivered feature's actual path, not its nominal coordinate. Pin synthetic-step recovery at the delivered offsets, in both directions. Keep every default window's inner edge outside the transition: ≥ transition half-width + margin, from the transition parameter the code actually uses.
- **Empty test:** a test passing without the dependency it exercises proves nothing (missing GUI library, `importorskip` skips). Count skips as failures; launch the real entry point before claiming the gate.
- **Committable slice:** a flag/key with no reader, or a test whose input data nothing produces, is dead code. Merge it with the slice that wires it, or land the producer first.
- **Magnitude first:** put the expected effect in delivered units (p50/p99) next to the noise floor. Under the floor, STOP: the arithmetic alone settles it; don't spend rounds confirming a null. After measuring, compare the MEASURED floor (on the probe's own preprocessing) with the signal. If signal-to-noise ratio (SNR) < 1, the verdict is "not resolved by this instrument" — never "effect absent". Reopening needs a more sensitive instrument, not a re-run. Turn any measured coefficient into the physical value it implies and sanity-check it. Pool only sign-consistent bands. Permutation tests must respect autocorrelation (block or circular shift, not iid shuffling).
- **Shifted reference:** a change to time reference, clock, or calibration re-runs the downstream alignment check with the change ON, not just the new test.
- **Closed form** catches algebra slips only; sign, direction, and reference point come from a measurement.
- **Inherited item** (AI list, stale plan, chat summary) has no owner or definition: search tree/plans/skills for its exact terms; zero matches → drop it and ask the owner. Never plan around a guessed definition.
- **STOP probe = record, not code:** nothing consumes it → don't commit it (a footage pin locks the instrument's limitation into the suite). Archive it outside the repo next to the plan; numbers + verdict go in the plan. Commit-worthy only if a future slice will deliberately update it — and only after its CLI path reproduces its own pinned number.
- **Points where both sides agree by construction can't be the test:** when two stages share the same key values at fixed points (e.g. interpolation keyframes every 10 frames), they match exactly at those points no matter how wrong the curve between them is. Comparing only at the shared points reads ~0 forever. Compare at every sample; shared points are a sanity check (~0 expected), never the gate. Same trap: a replay test fed the production code's own recorded inputs reproduces production's errors along with its output — one leg must derive the expected result from an independent source.
- **No eye-prose numeric gates:** the eye can't judge 5°; sparse samples step over excursions. Gate on the measured quantity itself, sampled finer than the excursion's width, threshold on p95 + maximum. An eye verdict supplements, never gates.
- **Held-outs chosen by hardness before outcomes:** pick controls by the measured quantity that makes them hard (off nominal axis, high rate, worst geometry). A control where the driven quantity ≈ 0 passes trivially and proves nothing about the failing regime.
- **Asserted ≠ measured:** a cert/plan boolean claiming a measured property must name its number or be renamed asserted-not-measured; an adverse metric already computed in the same artifact is wired to FAIL, not logged beside a passing claim.
- **Pin the environment** (interpreter/build/seed) for any build-sensitive numeric gate; near-threshold under one build and far under another = unenforceable until pinned in the check itself.
- **Correlated gates count once:** same estimator, same segments = one evidence, not two — state it. Pre-write the decision rule (which outcome routes to which leg, incl. explicit stop/no-change fallback); check sampling power per bin — an underpowered bin reads "not resolved", never the fallback by default.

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

### Split the work into small, separately testable changes

Each plan step is one mechanism that a reviewer can check on its own. Commit-level splitting rules (one logical change per commit, the 200-line seam check, bisectability) live in `change-splitting` GC-30..GC-34; this section is the plan-level shape those commits must fit. A plan whose steps cannot land as such commits is not ready.

- **Each step leaves the tree working.** It builds, and the relevant tests pass at that step — not only at the end. If step N passes only after step N+1, split further, or move the test (or seam) earlier.
- **Each step carries its own test.** Behaviour change: it fails on the parent step and passes here — fail-old/pass-new per step, not per series. No-behaviour-change refactor: prove equivalence instead (existing tests pass unchanged, or output is identical).
- **One purpose per step.** Separate behaviour, refactor, and test-only steps where practical, so a failure names its step. Bundling build+select (or fix+cleanup) in one step hides which half failed.
- **Order by dependency, then risk.** No step needs a later step to work. Cheapest deciding test and de-risking probe first: earliest signal, cheapest stop.
- **Each step rolls back alone.** Its own flag, or revert-safe against its parent. If reverting step N breaks later steps, the plan says so and orders accordingly.
- **Split test:** for this step alone, can the reviewer state what changed, which test proves it, and how to undo it? Any answer that needs the next step means split further.

### (c) Is something missing from this plan?

Most plan failures are absences:

- Rollback/cleanup/undo per irreversible step
- Ownership transfer spelled out (who owns the resource after hand-off)
- Non-interference verification: which test/build/log proves existing workload still correct
- Boundary/capacity: empty, full, concurrent, re-entrant, boundary ±1
- Observability per step: log/metric/health/artifact — correctness and non-interference checkable
- Failure notification: how a human knows a step failed (exit code, health, alert)
- Decision owner when ambiguous during execution
- What unblocks downstream (tag/contract/API/file)
- Out of scope + why (non-goals carry-over)

Missing-but-required-for-safe/verifiable = a finding, not a nicety.

### (d) Are prerequisites and boundaries explicit?

- Upstream CONTRIBUTING/CLAUDE/AGENTS found? Which file, which section?
- External dependency version pinned? Which artifact/control?
- External identifiers (model, repo, package, dataset) verified to resolve in their primary catalog/API before being named in the plan; an unresolved slug gets searched or recorded as unverified — plausibility is not evidence.
- Combined stage gated behind ONE tree containing every change it exercises (merged tree built + CPU-gated first); two halves proven separately don't schedule a stage needing both.
- Irreversible step guarded (backup, flag, canary, confirmation)?
- Existing tests/build listed as non-interference signal (command + expected)?
- Scope limits written (what this plan does NOT do, and why)?

### (e) Simple words, unambiguous?

Applies to the plan and everything it produces (changelogs, comments, commit/PR text, docs). This skill's own text is held to the same test — an undefined term here is a finding against this skill:

- **Plain words first:** the shortest common word that is exact. Jargon/acronym only if the audience owns it or it's defined at first use.
- **One term, one meaning:** same word = same thing throughout; no pronoun ("it", "this") without a named antecedent. Name actor + action + object (who does what to what).
- **Numbers carry unit, value, and comparison target:** not "large", "soon", or "nearby" without the threshold they're compared against.
- **Scoped absolutes:** every/always/never state their condition; a negation states what IS true instead.
- **Restatement test:** a fresh reader restates each load-bearing claim in their own words. A restatement that differs from the text, or needs a guess, is a finding — rewrite until the restatement is forced. An ambiguous term blocks the clean sweep like any other finding.

### Minimal-core extraction

When a plan is too big for any reviewer to take whole, extract the smallest core that delivers the behaviour alone; park the rest — don't iterate the full design hoping it shrinks.

1. Rank streams/features by value-per-complexity; name the smallest useful alone.
2. Extract it standalone: own flag, own proof, own rollback. Park the remainder as follow-ups noting what core each builds on.
3. Review the core with one question: does it ship alone, or does it secretly drag parked complexity back in? A strengthening that removes machinery is in; one that re-adds a parked stream is scope creep.
4. Build with the core behind a default-off flag: failure demo (off) and fix demo (on) from one binary; the flag is the rollback.
5. Re-run review after any simplification — a smaller plan can lose a load-bearing part while looking cleaner.

### Quantitative / performance plans (throughput, quantization, kernels)

These fail on arithmetic, not structure. Check before any census or build:

- **Parametrize uplift by the shrinking byte share.** Only fraction `f` of bytes/token changes. Perfect-efficiency uplift is capped at `1/(1-f+f*r)` (`r` = new/old bytes for that fraction). Never apply the shrunk component's rate to total bytes/token. Measure `f` at the operating batch/length (including KV reads) in step 0. Efficiency-1 uplift below target means NO-GO, before weeks of work. Two different quantities — keep them apart: `f` is the fraction of bytes/token read per token (speed); total-model size reduction is all experts together (capacity). Report step 0 as two verdicts: a **speed track** (uplift gate; a miss blocks only kernel/serve steps) and a **capacity track** (all-in size + quality-noise gate; proceeds regardless of `f`). Step 0b (a small throwaway benchmark script) then measures the real efficiency factor, before census/packer weeks.
- **Budgets need a noise floor, and charge to one cap:** denominator = fastest production path (warm cache). Report the median of N≥3 runs with spread; a budget inside the run-to-run spread is unenforceable. Charge every leg to ONE cap for the whole project, not a fresh budget per leg. Price each candidate end-to-end, including producing its inputs (decode/project/fetch). Before claiming zero marginal cost, audit the cache key: a per-item-varying artifact inside a cached composition changes what gets reused.
- **Achieved, not peak, bandwidth:** realized tok/s already includes dispatch/overhead — subtract once or state the table conservative. Kernel gates are relative: new kernel effective GB/s ≥ `e_min(f)` × incumbent's in the same microbench on real shapes (batch 1 + operating points). Headroom in tok/s is not headroom in bandwidth efficiency.
- **Count bits all-in:** weights + group scales + outliers with index (bpw = bits per weight; ~0.16 bpw for 1% fp16 outliers, ~0.32 with their indices) + low-rank `r(m+n)/(mn)` + scale vectors + format tags. "Mass" = parameter fraction. A stated margin is checked against the all-in number.
- **Honest placement:** a rotation can't fold into diagonal scales — it's a global residual rotation folded through norm into all consumers (zero kernel cost) or an online per-matrix transform priced into the microbench. Gate on end-to-end output equivalence (logits to tolerance), not algebraic identities (`R^T R = I`).
- **Bit-width unit/layout vs shared channels:** for SwiGLU (gate row × up row, then down column back to the residual stream) the unit is that intermediate channel (gate row, up row, down column share one permutation); permuting down's output rows is a runtime gather over shared residual channels. Per-expert/per-matrix width is the kernel-friendly baseline within-GEMM banding must beat at equal bpw.
- **Quality method fixed now, number from step 0:** primary = per-token KL divergence (KLD: how far this output's token probabilities moved from the reference model's) vs a fixed reference on a fixed token set (worst decile = top 10% of tokens by KLD; NLL, the plain average loss, secondary); noise floor = max(bootstrap CI, spread between two equally-valid quantizations). Calibration/eval sets disjoint. State host-RAM floor per eval mode (~weights bf16, ~2× if fp32 materializes, less if streaming) — it decides whether the reference is obtainable.
- **De-risk the kernel early, one idea per step:** synthetic microbench of the new primitive vs incumbent runs parallel to data work and can stop the project before the census. Separate packer-correctness (bytes == accounting, bit-exact round-trip) from quality selection; separate scoring from rotation/fold-back. A step bundling build + selection hides which half failed.

### Converged criteria

Converged = one full iteration with no new finding across (a)..(e). Iterating on the plan is cheap; on the implementation, wasteful.

Watch trend, not count: findings shrinking → converging regardless of rounds. Same scale/structural finding recurring → wrong altitude; rescope or restart, don't grind.

## Successive reviewers

Brief every prior round: each verdict, what was fixed, current rev. A reviewer told the history hunts what prior rounds missed; without it, round 2 re-litigates round 1.

Brief carries: plan path + rev, prior verdicts (one line each on what changed), instruction to look for what prior rounds missed, same return contract (severity + file:line + concrete fix, FOUND vs INFERRED, APPROVE / APPROVE-WITH-CHANGES / REJECT). Parent verifies each round's load-bearing claims live before applying — a reviewer's probe output is a self-report until re-run.

**Brief shape puts location first:** repo path (read-only; no writes), plan path + rev, key files, the exact question, the verdict format. A reviewer that must hunt for the tree burns its run locating the plan instead of reviewing it. The same brief shape serves direct rounds below.

**Per-commit verdicts carry an on-plan line:** ON-PLAN, or OFF-PLAN naming the goal or step it fails to serve and whether the premise died (re-plan first) or the implementation deviated (fix the commit). The reviewer flags drift; choosing re-plan versus proceed stays with the plan owner.

**Scope re-review after a rewrite uses range-diff, not re-reading:** `git range-diff <base>..<old> <base>..<new>` — commits marked `=` keep their verdicts and are skipped; `!` commits get re-review; added and dropped commits are listed explicitly, never silently absorbed. A claimed message-only amend is proven by an empty old-tip vs new-tip tree diff (or identical per-commit patches modulo offsets) — exhibit the empty diff, do not assert it.

**First-round briefs present finalists, not just the winner — when the choice is genuinely unclear** (top scores within noise, disagreement on effectiveness/simplicity/generality, or an irreversible downstream step depends on the pick). Present 2–4 finalists, one block each: mechanism, predicted failure, cheapest deciding test, what evidence flips the choice. Ask the reviewer to rank, name any missing family, and state the deciding evidence. Alternatives solve the same goal/spec — a different-problem alternative is scope creep. Padded variants sharing one failure mode are not finalists. Later rounds converge: chosen path + the discarded-approaches list only; re-open an alternative only on new evidence invalidating a premise it rested on. Clear choice → winner + one-line discarded list, no forced balance.

Dispatch to a reviewer in a clean context (pin model + provider explicitly where your harness allows; keep the session alive for open-ended rounds) — verdicts must land in a durable record outside the reviewer session (task record where a board exists; otherwise the dispatcher's own notes or the brief file), so they survive across context windows. Parent self-review does NOT satisfy external approval: every commit in an unpushed stack needs a reviewer verdict pinned to its exact hash; any amend (even message-only) moves the hash — re-confirm by range-diff against the approved tip, then present amended hashes for owner review. Standing reviewer requirements live in the reviewer role's persistent instructions, not each brief (one write, every round inherits it) — but role-memory rules bind only dispatches through that role; other routes need the brief text. Generate each brief fresh from the live tree; never reuse a stored copy of reviewer instructions. Where reviewers load the live skill themselves, brief artifact + question + load instruction instead of checklist text.

**Verdict words are fixed:** a review verdict is APPROVE, APPROVE-WITH-CHANGES, or CHANGES — in every round, paper or code. GO / NO-GO is reserved for measurement gates (uplift, effect size), never for a review verdict.

Final-round brief sets the convergence bar: APPROVE iff the fold (= the applied fixes) is faithful and nothing remains that changes outcome or risk; APPROVE-WITH-CHANGES only for genuinely new findings. Lead with fold verification — quote each prior required change, confirm it landed as meant; a softened, misread, or dropped fold is itself a finding. Also hunt sibling holes: did the last fix create a new one? Look for a close-out relabelled under the original target name; a gate formula still hardcoding a nominal denominator; a worked example with unstated assumptions; a conditional claim now stated unconditionally. A fix-up that closes one hole and opens a sibling is CHANGES, not near-GO.

**Final round reproduces, not re-reads (code-changing plans):** the reviewer re-runs the headline measurement live and, where a deciding test exists, names one weakening mutation and its red output in the verdict. A headline number that cannot be re-derived, or a deciding test that passes either way, blocks APPROVE. Paper-only plans are exempt — the exemption is stated in the verdict; where reproduction needs resources the reviewer does not have, state that and name what was checked instead.

**Applying review fixes is full-text, not gates-only:** sweep every section — candidate bodies, sequencing, discarded list, gates — for claims the fix superseded. The commonest surviving APPROVE-WITH-CHANGES item is a folded gate contradicted by a body nobody fixed. Grep the new rev: every dropped or demoted name must appear only as rejected. Check scripted edits landed (assert the target text is present; count replacements) — a string replace over wrapped prose can silently do nothing and cost a full round. Any text change after a GO means the GO pins the old text only: close with a diff-only check (name the diff scope; confirm the GO points are unchanged). Don't let the old GO stand for new wording.

### Direct reviewer rounds (resume, not redispatch)

Fallback when no reviewer session can be spawned or the plan lives outside any task system — equivalent, and cheaper (session keeps prior verdicts):

1. Round 1: a one-shot reviewer invocation taking the brief as a file, backgrounded with completion notification; brief points at the plan file, asks full read + verdict.
2. Next rounds: resume that session, brief lists fold items by name, asks reviewer to verify each (quote new file:line), return APPROVE or only still-open items. Never a full re-review round 3+ — it re-litigates closed points.
3. After applying fixes, confirm folds landed with a terminal check (grep/sed). The file viewer may serve stale cached text after a rewrite; when viewer and terminal disagree, trust the terminal.

### Single lineage discipline

One plan has one live lineage: one chain of revisions, rev N+1 replacing rev N. Before queueing a fix-up, check what already exists for same-plan work (board listing, prior tasks, files). No parallel lane on a different rev base — a reviewer cannot GO a rev built on the wrong base, however good each lane's fixes are. One writer per rev. Name the base rev (or attachment) in the brief. The deliverable lives on the durable path (`attachments/<task>/plan.md`), attached before completion with the inputs needed to regenerate it; a completion claim with no surviving artifact is a false completion. Verify GO there, not on scratch. Comment dead lanes with reason + replacing rev — a silent dead lane gets rediscovered and re-queued.

Carry-backs: a follow-up-phase review can invalidate a premise the approved base shares. Fold it into the base as a gate prerequisite (a fix/check that must go green first), never a re-review of approved scope; name exactly which base legs it gates — base stays approved-but-blocked, not reopened.

## Chained plan → gated review chain

For detailed plans across several projects, iterated until writer and reviewer agree: create one paper-only plan task per project (state in the body: paper only — no code changes, no downloads, no long-running jobs). Add a reviewer task gated on the plan task, so it cannot start until the plan exists. GO only when every number traces to a banked design or a cited measurement. Default split: the writer surveys and plans (gap tables with file:line on both sides, ordered legs, week-scale estimate, cross-project dependencies stated). The reviewer sends required fixes; the reviewer never writes the plan. A plan that hides a cross-project dependency (a port that only helps if another project's placement is solved) is not GO until the ordering is stated.

### Self-sustaining iteration chain (parent drives outer loop only)

Outcome contract in the task body, so the loop perpetuates itself:

- APPROVE: complete the task with the verdict. Implementation is a separate task — create only if clearly the intended next step, else name it in the summary.
- CHANGES: findings as a comment, then next writer-revision task + next reviewer task (gated on the revision). Each revision a full replacement, not a patch note; each review marks every prior item closed/open/disputed-with-evidence.
- Unanswerable blocking objection: blocking the task pending input — the only outcome that wakes the parent.

Parent job = outer loop only: check what already exists before creating anything; completion notices are pointers (read the handoff, not the summary); intervene only on deadlock/escalation. Re-checking a round the chain already queued wastes context — the next task existing is the signal. Verify every round's load-bearing claims against the tree (live probes, counts, arithmetic), not the plan text — a reviewer who only reads converges on internal consistency, never truth.

**Salvage a dead worker's partial output into the next brief.** Restarting from zero discards banked work and re-pays for the same findings.

**No-progress guard:** a chain that produces a revision with no verdict change — same findings still open, no new evidence — is stuck, not iterating. Stop queueing rounds and escalate with the repeated finding named. Count rounds with no movement, not just total rounds; three movement-free rounds is a deadlock, not diligence.

## Parallel reviewers (blind first, reconcile after)

Successive reviewers get history; parallel reviewers must NOT — same brief, same return contract, no access to each other's verdicts. Independence is what makes agreement meaningful.

**Same brief, word for word, to every reviewer; the parent owns synthesis.** No reviewer gets a hint the others lack, and no verdict is averaged — reconcile per the rule below.

**Sequence cheapest first when reviewers differ in cost:** mechanical checks and numeric pins, then mid-tier text review, then the most expensive review last. Sequencing changes cost, not the bar: a cheap-tier pass never substitutes for a reviewer the guardrail requires — it only decides whether spending that review is worthwhile.

Reconcile by collapsing, not averaging. Restate any split as the single question that decides it. That includes splits on which approach to take: unanimous approval covers the pick, so a split on the pick is a split verdict. Resolve it with the deciding question, or the cheapest experiment that distinguishes the options and that the reviewers agree on. Never use majority vote, and never let the parent pick a side. A fact one reviewer verified (hash, measurement, config) settles another reviewer's flag-only finding outright. If one reviewer says NO-GO on the claim as stated and others say GO-with-changes, narrow the claim until all verdicts agree. Record what the narrowing gives up.

## Live amendments to a running plan

User adds a requirement while a plan task is queued/running → fold it into that task; don't spawn a duplicate plan or second review. Append a dated comment stating, in order: new signal/rule, the bound keeping it from becoming a new starvation, the metric proving it, interaction with every earlier rule (explicitly: what must NOT reset — accrued wait priority, a running proof, approved scope). The queued reviewer arbitrates the amended plan. One plan, accumulating amendments, one verdict.

## Plan format

```markdown
# <slug> plan
Goal: one sentence — what it IS and provides (positive, checkable), not what it isn't.
Non-goals: out of scope + why (link spec/provenance; don't define the goal by negation)
Deps discovered: CONTRIBUTING.md X, recent log Y, pinned version Z
Approaches considered: finalists (2–4 when unclear) mechanism / predicted failure / cheapest deciding test / flip evidence; discarded list (one line each: approach + why rejected); pick + rationale. Trivial/settled → one line why enumeration skipped.
Steps:
- [ ] 1. <step> — owner, inputs/outputs, observable (cmd/log/metric/artifact), its test (see split section), non-interference check, rollback
Risks + mitigations
Rollback: strategy per irreversible step
Verification: end-to-end cmd + expected
Ownership: who decides when ambiguous
Open Qs (0 if socratic done, else triggers)
```

**Goals positive-framed:** say what it provides (capability, checkable outcome), not a list of excluded origins ("kernel-free, not X" is bad; "installable skills + installer probing ~/.claude/, ~/.hermes/, AGENTS.md behind a confirmation gate" is good). Exclusion history belongs in CONTRIBUTING provenance or a references doc.

## Human escalation — when to ask

**Reviewers first:** send routing decisions to both reviewers first, as blind finalist briefs. Each ranks the finalists and names a pick. If main and both reviewers agree, proceed without the owner — unanimous agreement is what makes not waiting safe. Escalate only on: a split verdict; an irreversible or externally visible step; or an owner-taste call (push/landing, spend, product choices with no deciding evidence). Several reasonable options is not a reason to block: agreement of the three is the gate.

Ask only on these triggers (+ implicit from (c)/(d)/(e); keeps the role disjoint from socratic-spec, pre-plan divergent):

1. Spec ambiguity unresolvable from spec + discovery blocks step ordering.
2. Competing constraint tradeoff needs relaxation ("minimal fix" vs "extract helpers now"; perf target needs a bigger change than allowed).
3. Irreversible / externally visible / high-stakes step executes next and >1 path is still viable.
4. No convergence after 2 iterations at the same finding/scale → scope-change signal.
5. Implicit: a boundary only a human can settle (rollback downtime acceptable? canary %?) — convert to (1) or (2) with options.

How to ask: one sentence of blocked context; 2–4 concrete options with tradeoff (correctness/simplicity/cost); recommendation + what happens; what is blocked until answered.

## Boundary vs socratic-spec

- socratic-spec: divergent pre-plan → spec.md, closes blocking questions.
- This skill: convergent post-spec → plan.md. Re-opens a human question only when it cannot proceed without a tie-breaker.
- self-review-gate peer review repeats (a)..(d) — keep (b) wording in sync ("materially better way", not "better split"). (e) here is new; sync it there separately — distinct from self-review-gate's own (e) cut test.

## Related

- socratic-spec for pre-plan.
- self-review-gate self review per-ship; peer review same (a)..(d) (keep (b) wording in sync).
- project-discovery Stage 0 for upstream rules bounding the plan.
- factual-integrity for sourcing evidence claims in the plan.
- generic-principles "Positive framing" for phrasing the Goal.
