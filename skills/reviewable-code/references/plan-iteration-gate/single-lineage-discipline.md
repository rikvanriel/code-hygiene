# plan-iteration-gate — Single lineage discipline

### Single lineage discipline

One plan has one live lineage: one chain of revisions, rev N+1 replacing rev N. Before queueing a fix-up, check what already exists for same-plan work (board listing, prior tasks, files). No parallel lane on a different rev base — a reviewer cannot GO a rev built on the wrong base, however good each lane's fixes are. One writer per rev. Name the base rev (or attachment) in the brief. The deliverable lives on the durable path (`attachments/<task>/plan.md`), attached before completion with the inputs needed to regenerate it; a completion claim with no surviving artifact is a false completion. Verify GO there, not on scratch. Comment dead lanes with reason + replacing rev — a silent dead lane gets rediscovered and re-queued.

Carry-backs: a follow-up-phase review can invalidate a premise the approved base shares. Fold it into the base as a gate prerequisite (a fix/check that must go green first), never a re-review of approved scope; name exactly which base legs it gates — base stays approved-but-blocked, not reopened.
