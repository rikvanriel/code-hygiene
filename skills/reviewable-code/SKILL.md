---
name: reviewable-code
description: "Use when producing code, commits, plans, or reviews for humans. One install, all hygiene rules as references."
version: 1.2.4
author: code-hygiene contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [changelog, comments, upstream, pull-request, amend, benchmark, handoff]
    related_skills: [artifact-handoff, change-splitting, changelog-quality, code-structure, comment-quality, evidence-discipline, factual-integrity, language-style-sampling, llm-tells, plan-iteration-gate, pre-commit-check, project-discovery, repo-hygiene, self-review-gate, skill-authoring, socratic-spec, systematic-debugging, upstream-hygiene]
---

# Reviewable Code — the code-hygiene master skill

Reviewable Code is the quality layer of an AI-assisted software factory. Use it whenever you are about to create code, a plan, a commit, or a review for a human — your own change heading to a teammate or an upstream maintainer, or an AI agent's change you are judging. It carries the work through the whole journey, from discovering the problem through planning, building, documenting, measuring, reviewing, and handing off, with a defined check at every stage and a human gate before anything leaves, so what reaches the reviewer is small, evidenced, and verifiable.

Use it when a change has to survive somebody else's scrutiny: preparing a patch series for an upstream maintainer, deciding whether to accept an agent's work, writing a plan several reviewers must agree on, defending a performance claim, handing work to the next person, or simply producing something you can understand in the future. In each case the payoff is a reviewer who can verify instead of taking your word for it — and say yes, or point exactly at what is wrong.

Load this bundle when your agent cannot auto-load skills reliably, or takes only one hygiene entry point. When individual skills auto-load, load those instead — never both.

## Core rules (inline; canonical text lives in the named skill)

- Commit subject: ≤50 characters, problem-first, present tense; body opens with the problem and current behaviour, then cause, then the fix and its invariant (`changelog-quality` GC-10/GC-11).
- Every number in a message or report states its setup and comparison target; verify every hash, count, and claim against the tree before writing it (`factual-integrity`, `evidence-discipline`).
- Comments explain WHY and the invariant, in the current state's terms — never what the code does, never history (`comment-quality` GC-20).
- Names and stored tokens mean something to a cold reader; grep the diff for plan-stage labels (`comment-quality` GC-99).
- Plain words, defined at first use; one term, one meaning; actor + action + object in every sentence (`changelog-quality` GC-97).
- Small, checkable changes: one purpose per commit, each step leaves the tree working with its own test (`change-splitting`).
- No private paths, hostnames, internal tooling, or cross-project references in anything external (`upstream-hygiene`, `comment-quality` GC-24).
- Plans iterate through five questions — wrong, better way, missing, boundaries, plain words — until a clean sweep (`plan-iteration-gate`).
- Run the project's gates before committing, and re-run them after every amend (`pre-commit-check`).
- Self-review before any non-trivial final output; a reviewer verdict is pinned to the exact hash it reviewed (`self-review-gate`).

## Loading references by phase

The index below is generated from the source skills by `scripts/build-master.py` — one file per skill under `references/` (per section file for oversized skills), grouped by project phase. Rules:

1. Before starting a phase, load that phase's set in the order listed. Entering a later phase mid-task (plan done, now implementing; code done, now reviewing) loads its set at that moment — do not wait for a new task. Looping back after review — findings sending you to plan or implement again — counts as entering that phase: load its set then, if not already loaded. You owe only the phases you actually pass through, in the role you are in: a reviewer entering at Commit locally + review loads that set (plus the named Plan sections for the on-plan check), not Discover through Write; a skill editor entering at Edit a skill loads that set alone. An earlier phase's set is owed only when you touch its work or must judge its artifact — never backfill phases you do not enter.
2. Loading is cumulative across phases: once loaded, a reference stays loaded for the rest of the task. Nothing unloads mid-task.
3. Self-check before you act: name the phase(s) you are currently in, your role in them, and the references you loaded for that work. About to do a phase's work without its set? Stop and load it first. Phases you never enter are not owed.
4. Cite rules by ID (GC-NN and friends) in your output when a finding or a fix depends on one — the IDs are stable across the bundle and the individual skills.

## Index — load on demand

<!-- BEGIN GENERATED INDEX (scripts/build-master.py; do not edit by hand) -->

### Phase: Discover / spec

| Load this reference | Why now |
|---|---|
| `references/project-discovery.md` | starting in an unfamiliar repo or area |
| `references/systematic-debugging.md` | a bug fix: root cause before planning |
| `references/socratic-spec.md` | the goal is ambiguous; clarify it before planning |
| `references/language-style-sampling.md` | sampling the repo's local style once, before writing anything |

### Phase: Plan

| Load this reference | Why now |
|---|---|
| `references/plan-iteration-gate/intro.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/trigger.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/loop-5-questions-per-iteration.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/a-what-s-wrong-with-this-plan.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/gate-audit-before-any-plan-ships.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/b-is-there-a-materially-better-way.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/split-the-work-into-small-separately-testable-changes.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/c-is-something-missing-from-this-plan.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/d-are-prerequisites-and-boundaries-explicit.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/e-simple-words-unambiguous.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/minimal-core-extraction.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/quantitative-performance-plans-throughput-quantization-k.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/converged-criteria.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/plan-format.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/boundary-vs-socratic-spec.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/related.md` | drafting or refining a plan until writer and reviewer agree (core loop sections) |
| `references/plan-iteration-gate/successive-reviewers.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/direct-reviewer-rounds-resume-not-redispatch.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/single-lineage-discipline.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/chained-plan-gated-review-chain.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/self-sustaining-iteration-chain-parent-drives-outer-loop.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/parallel-reviewers-blind-first-reconcile-after.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/live-amendments-to-a-running-plan.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/plan-iteration-gate/human-escalation-when-to-ask.md` | sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation |
| `references/change-splitting.md` | drafting the plan as small separately-testable steps, agreed with reviewers before implementing |
| `references/evidence-discipline.md` | gate numbers and premises measured, not asserted |
| `references/factual-integrity.md` | every plan claim about existing code verified against the tree |

### Phase: Implement

| Load this reference | Why now |
|---|---|
| `references/code-structure.md` | the shape is unclear: long or deep functions, unclear ownership |
| `references/comment-quality.md` | commenting new code as you write it, not only in the later write-up |
| `references/change-splitting.md` | splitting the work into small, separately testable changes |
| `references/systematic-debugging.md` | fixing a bug: root-cause before fixing |
| `references/repo-hygiene.md` | deciding where new files and data live in the tree |
| `references/evidence-discipline.md` | measuring anything while building |

### Phase: Write comments / draft commit message

| Load this reference | Why now |
|---|---|
| `references/comment-quality.md` | writing or changing code comments and docstrings |
| `references/changelog-quality.md` | drafting the commit message, PR body, or cover letter |
| `references/language-style-sampling.md` | applying the sampled style to comments and the commit message |
| `references/upstream-hygiene.md` | the change goes to an external project |
| `references/factual-integrity.md` | numbers, hashes, and claims in the message verified against the tree |

### Phase: Measure / validate

| Load this reference | Why now |
|---|---|
| `references/evidence-discipline.md` | benchmarking or validating against ground truth; setup stated with every number |
| `references/factual-integrity.md` | verifying every reported number, hash, and claim |

### Phase: Commit locally + review

| Load this reference | Why now |
|---|---|
| `references/self-review-gate.md` | commit locally first, then judge the whole commit — message and diff together — pinned to its hash |
| `references/change-splitting.md` | judging whether the commit is the one agreed step: one mechanism, bisectable |
| `references/plan-iteration-gate/c-is-something-missing-from-this-plan.md` | the on-plan check: (c) missing/on-plan and (d) boundaries against the plan of record |
| `references/plan-iteration-gate/d-are-prerequisites-and-boundaries-explicit.md` | the on-plan check: (c) missing/on-plan and (d) boundaries against the plan of record |
| `references/factual-integrity.md` | verifying the commit's claims — numbers, hashes, quotes — against the tree |
| `references/upstream-hygiene.md` | judging external-readiness: no private paths, hostnames, or internal names in message, comments, or diff |
| `references/llm-tells.md` | final pass over the commit message text before the verdict |
| `references/code-structure.md` | judging whether the shape under review is the right shape |
| `references/changelog-quality.md` | reviewing the committed message (hash-pinned) |
| `references/comment-quality.md` | reviewing comments in the change under review |
| `references/language-style-sampling.md` | judging whether comments and the commit message match the repo's sampled style |

### Phase: Hand off

| Load this reference | Why now |
|---|---|
| `references/pre-commit-check.md` | final gate before push or PR (the commit is already local and reviewed) |
| `references/upstream-hygiene.md` | submission gate: nothing leaves without a human |
| `references/llm-tells.md` | final pass over outbound text before sending |
| `references/artifact-handoff.md` | delivering the result to a person or the next agent |

### Phase: Edit a skill

| Load this reference | Why now |
|---|---|
| `references/skill-authoring.md` | writing, editing, or reviewing a skill file |


<!-- END GENERATED INDEX -->

## Maintaining this bundle

The individual skills under `skills/` are canonical; this bundle is generated (pattern: `skill-authoring` GC-63). Edit a source skill, then run `scripts/build-master.py` (in a checkout of this repo) and commit the regenerated `references/`, index, and manifest rows together. `scripts/check-hygiene.sh` fails on a stale bundle.
