---
name: reviewable-code
description: "Use when producing code, commits, plans, or reviews for humans. One install, all hygiene rules as references."
version: 1.0.0
author: code-hygiene contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [code-review, commit, changelog, comments, plan, hygiene, upstream]
    related_skills: [changelog-quality, comment-quality, factual-integrity, evidence-discipline, upstream-hygiene, plan-iteration-gate, self-review-gate, pre-commit-check]
---

# Reviewable Code — the code-hygiene master skill

You are reading this because only one hygiene entry point can be loaded, or loading skills by name is unreliable in your agent. This skill is the whole code-hygiene rule set in one install: the core rules inline below, and every individual skill bundled under `references/`, loaded on demand by path.

If your agent loads individual skills by name reliably, prefer those skills directly and skip this bundle — same rules, less duplication. Load this bundle *instead of* the individual hygiene skills, never in addition to them.

## Core rules (inline; canonical text lives in the named skill)

- Commit subject: ≤50 characters, problem-first, present tense; body opens with the problem and current behaviour, then cause, then the fix and its invariant (`changelog-quality` GC-10/GC-11).
- Every number in a message or report states its setup and comparison target; verify every hash, count, and claim against the tree before writing it (`factual-integrity`, `evidence-discipline`).
- Comments explain WHY and the invariant, in the current state's terms — never what the code does, never history (`comment-quality` GC-20).
- Names and stored tokens mean something to a cold reader; grep the diff for plan-stage labels (`comment-quality` GC-99).
- Plain words, defined at first use; one term, one meaning; actor + action + object in every sentence (`changelog-quality` GC-97, `comment-quality` GC-99).
- Small, checkable changes: one purpose per commit, each step leaves the tree working with its own test (`change-splitting`).
- No private paths, hostnames, internal tooling, or cross-project references in anything external (`upstream-hygiene`, `comment-quality` GC-24).
- Plans iterate through five questions — wrong, better way, missing, boundaries, plain words — until a clean sweep (`plan-iteration-gate`).
- Run the project's gates before committing, and re-run them after every amend (`pre-commit-check`).
- Self-review before any non-trivial final output; a reviewer verdict is pinned to the exact hash it reviewed (`self-review-gate`).

## Loading references on demand

The index below is generated from the source skills by `scripts/build-master.py` — one row per skill, one file per skill under `references/`. Rules:

1. Before starting a task, find every index row whose "when" matches the task and load those reference files (by path, from this skill's directory) *before* acting. When in doubt between two rows, load both.
2. Loading is cumulative: once loaded, a reference stays loaded for the rest of the task. Nothing unloads mid-task.
3. Self-check before you act: name the rows your task matched and the files you loaded. A matched-but-unloaded row means stop and load it now.
4. Cite rules by ID (GC-NN and friends) in your output when a finding or a fix depends on one — the IDs are stable across the bundle and the individual skills.

## Index — load on demand

<!-- BEGIN GENERATED INDEX (scripts/build-master.py; do not edit by hand) -->

| Load this reference | When (load before you start the task) | Source skill |
|---|---|---|
| `references/artifact-handoff.md` | handing a deliverable to a person or the next agent | `artifact-handoff` |
| `references/change-splitting.md` | splitting work into small, separately testable changes or commits | `change-splitting` |
| `references/changelog-quality.md` | writing a commit message, changelog, PR body, or cover letter | `changelog-quality` |
| `references/code-structure.md` | a function is too long, nests too deep, or a module needs restructuring | `code-structure` |
| `references/comment-quality.md` | writing or reviewing code comments and docstrings | `comment-quality` |
| `references/evidence-discipline.md` | measuring, benchmarking, or validating anything against ground truth | `evidence-discipline` |
| `references/factual-integrity.md` | writing or verifying any factual claim, number, or hash | `factual-integrity` |
| `references/language-style-sampling.md` | matching an unfamiliar codebase's local style and idiom | `language-style-sampling` |
| `references/llm-tells.md` | final pass over outbound text before commit, PR, or send | `llm-tells` |
| `references/plan-iteration-gate.md` | refining a draft plan until writer and reviewer agree | `plan-iteration-gate` |
| `references/pre-commit-check.md` | before any commit or push; is the work actually ready | `pre-commit-check` |
| `references/project-discovery.md` | starting work in an unfamiliar repo or setting up a new project area | `project-discovery` |
| `references/repo-hygiene.md` | deciding what must not live in a maintained source tree | `repo-hygiene` |
| `references/self-review-gate.md` | before any non-trivial final response or irreversible step | `self-review-gate` |
| `references/skill-authoring.md` | writing, editing, or reviewing a skill file | `skill-authoring` |
| `references/socratic-spec.md` | the goal is ambiguous and needs clarifying questions first | `socratic-spec` |
| `references/systematic-debugging.md` | root-causing a bug before fixing it | `systematic-debugging` |
| `references/upstream-hygiene.md` | before commit, amend, push, or PR to an external project | `upstream-hygiene` |

<!-- END GENERATED INDEX -->

## Maintaining this bundle

The individual skills under `skills/` are canonical; this bundle is generated. Edit a source skill, then run `scripts/build-master.py` and commit the regenerated `references/`, index, and manifest rows together. `scripts/check-hygiene.sh` fails on a stale bundle.
