# plan-iteration-gate — Self-sustaining iteration chain (parent drives outer loop only)

### Self-sustaining iteration chain (parent drives outer loop only)

Outcome contract in the task body, so the loop perpetuates itself:

- APPROVE: complete the task with the verdict. Implementation is a separate task — create only if clearly the intended next step, else name it in the summary.
- CHANGES: findings as a comment, then next writer-revision task + next reviewer task (gated on the revision). Each revision a full replacement, not a patch note; each review marks every prior item closed/open/disputed-with-evidence.
- Unanswerable blocking objection: blocking the task pending input — the only outcome that wakes the parent.

Parent job = outer loop only: check what already exists before creating anything; completion notices are pointers (read the handoff, not the summary); intervene only on deadlock/escalation. Re-checking a round the chain already queued wastes context — the next task existing is the signal. Verify every round's load-bearing claims against the tree (live probes, counts, arithmetic), not the plan text — a reviewer who only reads converges on internal consistency, never truth.

**Salvage a dead worker's partial output into the next brief.** Restarting from zero discards banked work and re-pays for the same findings.

**No-progress guard:** a chain that produces a revision with no verdict change — same findings still open, no new evidence — is stuck, not iterating. Stop queueing rounds and escalate with the repeated finding named. Count rounds with no movement, not just total rounds; three movement-free rounds is a deadlock, not diligence.
