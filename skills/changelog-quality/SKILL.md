---
name: changelog-quality
description: "Use when drafting or reviewing a commit message, changelog entry, diff summary, test plan, cover letter, or PR description. States problem, cause, fix invariant."
version: 1.1.0
author: code-hygiene contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [commit, pr, cover-letter, review, message, test-plan, summary]
    related_skills: [factual-integrity, upstream-hygiene, comment-quality]
---

# Changelog Quality

## Subject line

<!-- GC-10 --> Imperative, present tense, ≤50 chars. E.g. "Fix open redirect on login POST via next_url". No "This patch..." or "Adds/fixes" — verb first.

<!-- GC-10b --> If project uses conventional commits, defer to that spec (see `references/conventional-commits.md` stub). GC-10 applies only when project has no subject spec.

Verification:
```bash
head -n1 <<< "$(git log -1 --pretty=%B)" | tr -d '\n' | wc -m  # ≤50 (chars, newline stripped)
```

## Body

### GC-11 — Open with problem / current behavior in present tense, not the fix

Bad: "This patch adds validation for..."
Good: "The POST login path redirects to any URL supplied in `next_url` without checking the host."

### GC-12 — One idea per paragraph, ≤50-word cap per paragraph aim

Structure: problem → cause → fix (one idea) → effect/limits → test (optional). 2-3 cites max per paragraph. No bullet lists where prose fits — keep bullets only for pasted data or truly parallel items.

Rewrite over-bulleting:
- Problem: plain paragraph.
- Cause: "When X, A→B because C" one sentence present tense.
- Fix: one sentence invariant + what change trades. Impl details belong in code comment, not changelog.

### GC-12b — Summary and Test Plan share these rules

Diff Summary carries problem → fix under GC-11..GC-15. Test Plan carries verification under the same prose rules (GC-12, GC-17, anti-patterns): what ran and passed, what did not run and why, plus any post-land check. Neither field restates the other.

### GC-13 — When fixing a gap that other paths already handle, name the contrast

"The GET path and logout already validate `next_url` against the configured host; the POST path was the only one that did not." Tells reviewer this is a missed case, not new pattern.

### GC-14 — Fix paragraph = invariant restored, not implementation plumbing

Bad: "Split drain into __drain(root, sync) where sync=false uses trylock and sync=true uses blocking mutex, call __drain(memcg,true)+flush..."
Good: "Fix by having the offline path wait for pending work for the memcg before freeing it."

Split helper, sync bool, trylock vs mutex belong in code comments/doc, not changelog.

### Forward references name the artifact, for purpose not status

<!-- GC-14b --> A patch that exists for a later patch names what the later patch introduces — the function, helper, or contract — never the later patch's plan label or status. Bad: "switched to it in the next patch", "until step B lands", "a later change needs the same three lines" (names neither the change nor the lines, so in the committed log it points at nothing). Good: "cleans up the name space for adding a scoped-query variant". Justify a prep patch on its own terms: open with the problem that exists now, not with what a follow-up will do — at this patch that behavior does not exist yet, so stating it as motivation misleads a reviewer reading in order.

### GC-15 — Say what change does NOT do / its limits if non-trivial

Scope guard: "Does not change behavior for GET", "No fast-path impact".

### GC-16 — Trailer / footer

- Only upstream-relevant trailers: `Fixes: <hash>` if project uses it (kernel, etc), `Closes: #N`, `Link: <public-url>` (must be public). Never `Link: ~/.cache/...`.
- `Signed-off-by:`, `Co-authored-by:` per upstream's convention — discover via `CONTRIBUTING.md` + recent `git log`.
- No internal trailer.

### GC-17 — Generic length gate

Use 50 char subject aim, 72 body wrap convention when project doesn't specify otherwise.

### GC-18 — Verify substantive technical claims

Before a substantive rewrite that changes or reorganizes technical meaning, inspect the code or patch the changelog describes. For each claim about behavior, affected paths, performance, compatibility, safety, or scope, identify the corresponding diff or code path. Remove or weaken claims that the code does not support; do not invent an effect merely because it sounds like the intended purpose.

A readability-only edit may proceed without rereading the code when it preserves the original meaning and claim strength. If the code, diff, or test results are unavailable and the requested edit could affect technical meaning, make only a prose edit and say that the technical effect was not independently verified.

Verification checklist:

- [ ] Read the relevant diff and surrounding code before changing technical claims.
- [ ] Trace the changed path far enough to verify the stated effect.
- [ ] Check fallback, error, and unchanged paths where the changelog makes scope claims.
- [ ] Match each important effect claim to code, tests, logs, or benchmark output.
- [ ] Mark claims as unverified rather than making plausible replacements.

### GC-19 — Credit copied or ported code in the commit that introduces the copy

When a change brings in code that originated elsewhere — another project, another file in the same tree, a snippet from a specification or a public example — the credit belongs in the commit that introduces it, not in a later cleanup: `Co-authored-by:` / `Based-on:` / the upstream link in the message, and the source named in a comment where the adaptation is not obvious. A credit added in a follow-up commit arrives after the history that needed it, and a license-relevant origin is exactly the thing a reviewer cannot reconstruct from the diff. If the origin is not known, say that, rather than omitting it.

### GC-27 — Test plans name the coverage; Residual and Cost lines in plain words

- "Test plan: 13 pins" tells the reviewer nothing about the tests. Name what they cover: "Add test cases covering qux and zzz". A count may stay as evidence beside the coverage, never instead of it.
- Drop the `Test plan:` header itself: it repeats what the paragraph already announces. The coverage sentence stands alone as the message's closing paragraph.
- "Residual:" and "Cost:" lines list what the patch leaves undone or what it adds — write them in plain words a cold reader parses: "Does not address FOO"; "Adds a BAR database field". No bare labels, no mechanism shorthand.
- Test: cover the test-plan sentence with your hand — can you still say what behavior the tests pin? If only a number remains, rewrite. Then cover just the header — if nothing is lost, it stays deleted.

### GC-28 — No cost talk without a significant cost change

- A change that adds no cost says nothing about cost. "Adds no new costs; ends one declared cost" gets cut — the absence of a change is not information.
- Cost or performance appears only with a significant change: a speedup, a slowdown, a new category or type of stored data (one the changelog does not reflect elsewhere), or a significant change in the amount of data.
- Test: delete the cost sentence — if no number or stored-data claim the reader needs goes with it, it stays deleted.

### GC-29 — Results are a setup sentence plus a fixed-width table, never a wall of prose or markdown pipes

Numbers go in a table, not in sentences. The results section is at most two sentences of setup (what ran, on what rig, under what config) followed by a table whose rows are the conditions and whose columns are the metrics — before/after, per-leg, hit rates, wall times.

- Open the results paragraph with what the test did, never where it ran; venue and rig names live in the setup sentence or not at all. Drop build-status filler ("builds clean") — it says nothing about the change.
- Pipe tables (`| a | b |`) do not render in every viewer the message is read in — plain-text mail, some phone clients, review tools that strip markup. Format every results table as fixed-width text: one header row, aligned columns, two-space separators, no pipes and no separator row. Keep backticks around code spellings; they are literal characters, not markup.

```
check                   before    after
`login redirect host`   accepts   rejects
`session token expiry`  works     works
```

- Test: paste the table into a plain-text buffer — if the columns still align and no character needs rendering to make sense, it passes. A table that only fits as markdown gets re-cut, not re-markuped: shorten labels before reaching for pipes. Delete the venue clause — if the paragraph still says what was done, keep the deletion.

### GC-97 — Plain-words rewrite test, per sentence

For every sentence in the message, ask: can this be rewritten into plain words? If yes, rewrite it. The test fires especially when the subject is an abstraction doing a human verb — *reads, sees, asks, lends, carries, handles* — or when a compound adjective ("mixed-exclusivity") smuggles the dimension past the reader: name the varying property in plain words in the same breath ("some entries are exclusive, some are not").

- Test: can you point at the subject in the tree? If not, rewrite — put a concrete actor on the verb ("the process writes to the copy; the holder keeps the old page"). Delete the compound — if the sentence still says the same thing in common words, keep the deletion.
- Allowed when the abstraction is measurable ("the queue grows by one entry per save") — numbers make it concrete.

### GC-98 — Renames sweep messages too

A token rename greps the messages as well as the tree: `git log --format=%B` must show zero hits for the old spelling outside the rename commit itself, or the message rots the moment the rename lands. Same for version pins: tests forge the previous revision generically, never by naming a dead intermediate number.

- Test: after any rename, the old spelling appears in messages only where the change itself is described.

## Verification

```bash
git log -1 --pretty=%B > "${TMPDIR:-/tmp}/msg"
awk 'NR==1{print length": "$0} length>50 && NR==1{print "FAIL subject >50"}' "${TMPDIR:-/tmp}/msg"
./scripts/check-hygiene.sh --msg "${TMPDIR:-/tmp}/msg" 2>&1 | head -n 20
# Series audit before submitting a stack: every subject, not just HEAD.
git log --format='%h %s' origin/main..HEAD | while read h s; do
  n=$(git log -1 --format=%s $h | wc -m); [ $((n-1)) -gt 50 ] && echo "$h LONG: $s"
done
```

## Anti-patterns → rewrite

- Recap/summary paragraph at end → cut, end on effect or trailer.
- Marketing: robust, powerful, seamless, comprehensive, elegant, gracefully → cut.
- Hedging filler: "Note that", "Importantly", "It's worth noting" → cut, state fact.
- Double negatives: "not X, not Y" → positive condition it actually describes.
- Em-dash sprinkling — prefer periods / parentheses.

## Related

- `code-hygiene` distills further to `references/generic-principles.md`.
- `project-discovery` — sample recent changesets of the files you touch for the project's subject/body idiom before drafting the message.
- `upstream-hygiene` Step 0: discover upstream's own rules first, then apply GC-10..GC-17 on top.
