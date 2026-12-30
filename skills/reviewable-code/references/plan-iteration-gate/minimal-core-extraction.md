# plan-iteration-gate — Minimal-core extraction

### Minimal-core extraction

When a plan is too big for any reviewer to take whole, extract the smallest core that delivers the behaviour alone; park the rest — don't iterate the full design hoping it shrinks.

1. Rank streams/features by value-per-complexity; name the smallest useful alone.
2. Extract it standalone: own flag, own proof, own rollback. Park the remainder as follow-ups noting what core each builds on.
3. Review the core with one question: does it ship alone, or does it secretly drag parked complexity back in? A strengthening that removes machinery is in; one that re-adds a parked stream is scope creep.
4. Build with the core behind a default-off flag: failure demo (off) and fix demo (on) from one binary; the flag is the rollback.
5. Re-run review after any simplification — a smaller plan can lose a load-bearing part while looking cleaner.
