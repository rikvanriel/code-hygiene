# plan-iteration-gate — Direct reviewer rounds (resume, not redispatch)

### Direct reviewer rounds (resume, not redispatch)

Fallback when no reviewer session can be spawned or the plan lives outside any task system — equivalent, and cheaper (session keeps prior verdicts):

1. Round 1: a one-shot reviewer invocation taking the brief as a file, backgrounded with completion notification; brief points at the plan file, asks full read + verdict.
2. Next rounds: resume that session, brief lists fold items by name, asks reviewer to verify each (quote new file:line), return APPROVE or only still-open items. Never a full re-review round 3+ — it re-litigates closed points.
3. After applying fixes, confirm folds landed with a terminal check (grep/sed). The file viewer may serve stale cached text after a rewrite; when viewer and terminal disagree, trust the terminal.
