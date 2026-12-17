# Contributing to code-hygiene

## License

MIT — matches the origin of some integrated content.

## Single source principle

- factual-integrity owns GC-01..GC-09 (never invent, TODO if unknown, verify vs diff, failure is not a value, content not status code, no absolute-safety claims).
- changelog-quality owns GC-10..GC-19 (subject/body rules, credit for ported code) and GC-97..GC-98 (per-sentence plain-words test, renames sweep).
- comment-quality owns GC-20..GC-25 (WHY, density, source-at-definition, retraction drift) and GC-99..GC-100 (cold-reader names and stored tokens, imperative comments).
- change-splitting owns GC-30..GC-36 (logical change boundaries, rename/removal/bulk-edit completion).
- code-structure owns GC-40..GC-48 (length signal, predicate naming, ownership clarity, one literal one home).
- skill-authoring owns GC-50..GC-59 (trigger-first descriptions, tag vocabulary, new-skill checklist, rule reachability, scoped knowledge, one home per guidance, load-frequency splits).
- evidence-discipline owns GC-60..GC-72 (instrument validation, discriminating metrics, sample and spread, configuration-identical comparison, controls, artifact verification, model-produced evidence).
- artifact-handoff owns GC-80..GC-84 (self-identifying artifacts, retained inputs, cache provenance, read-back, local vs remote state).
- repo-hygiene owns GC-90..GC-96 and GC-101 (paths, runtime config, generic-module constants, machine-derived data, throwaway scripts, one canonical copy, least privilege, tree-clean close).
- upstream-hygiene owns the class-based leak ban, Step 0 discovery, and the human submission gate.
- self-review-gate owns self review / peer review, review hygiene, and the human-escalation triggers.

Others cross-reference, never restate normative text. A rule ID is *declared* by exactly one skill; cross-references elsewhere are expected and allowed.

## Generic core wording

Core `skills/` and `docs/generic-principles.md` state rules in project-generic terms that apply to any codebase. Where a rule needs a concrete example, `docs/references/kernel-style-as-example.md` shows one strict project's wrapper so the rule stays checkable without making that project's gates normative here. Rule text describes what to do; project-specific enforcement detail belongs in the reference entry for that project.

## IDs and rationale (lightweight)

- Rule IDs use `<!-- GC-NN -->` anchors or `GC-NN —` headings; declare each in one owning skill.
- Rationale lives in the owning skill's "Why" text or in a matching reference entry; grep the ID to find it on demand.
- IDs are stable once declared. To reuse a number for a different rule, renumber the old rule instead — the uniqueness check in `check-hygiene.sh` fails on a collision.

## Checks

- `./scripts/check-hygiene.sh` — must PASS before commit. It runs the same class of checks the skills teach: frontmatter present, private paths in placeholder form only, core wording project-generic, rule IDs declared once, root AGENTS canonical / root CLAUDE shim, manifest sources and destinations valid, no hardcoded load budgets in entry docs, commit message free of private paths.
- `./scripts/check-hygiene.sh --selftest` — proves every gate can fail. It copies the repo to a temp tree, plants one violation per gate (private path, duplicate rule ID, hardcoded load budget, broken CLAUDE shim, broken reference manifest), and asserts the real script exits non-zero for each and still passes a clean tree. Run it after touching any scan: an earlier leak scan used an unsupported regex, errored on every run, and reported PASS indefinitely.
- `./scripts/phases.py --phase N` — the source of truth for load budgets. Entry docs cite the script rather than restating a number, so adding a skill cannot leave the docs stale.

## Commit style

- Subject ≤50, imperative, problem-first.
- Body one idea per paragraph, first sentence checkable, state what the change does not do when non-trivial.
- Per upstream-hygiene: commits and comments contain only what an external maintainer can act on — no private infrastructure names, no local absolute paths, no cross-repo lore, no internal tooling names. Examples use `.invalid` / `example-user` placeholders.

## Adding a new skill or reference

- New skill: `skills/<name>/SKILL.md` with frontmatter name/description/version/author/license/tags, generic and checkable, with its own free GC- block.
- New reference: copy `docs/references/template.md`, fill TL;DR / Provides 2-3 checkable rules / License / Use with / Install / When not to use / Link, and add a row to `docs/references/index.md`. Link upstream rather than vendoring.

## Workflow

1. `./scripts/phases.py --phase 0` for discovery.
2. Ambiguous or ≥3-step work: `socratic-spec` → spec, then `plan-iteration-gate` → plan with an observable signal per step.
3. Draft with `factual-integrity` + `code-structure` + `comment-quality`.
4. `self-review-gate` self review + `llm-tells` before commit.
5. `changelog-quality` + `upstream-hygiene` when writing the message.
6. `./scripts/check-hygiene.sh` must PASS.