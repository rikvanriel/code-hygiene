# plan-iteration-gate — Plan format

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

**Goals positive-framed:** say what it provides (capability, checkable outcome), not a list of excluded origins ("kernel-free, not X" is bad; "installable skills + installer probing agent config homes and AGENTS.md behind a confirmation gate" is good). Exclusion history belongs in CONTRIBUTING provenance or a references doc.
