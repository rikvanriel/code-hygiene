---
name: comment-quality
description: "Use when writing or reviewing comments and docstrings — new, stale, or lacking WHY."
version: 1.1.2
author: code-hygiene contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [stale, why, writing, useless, misleading, retracted, docstring, removed]
    related_skills: [code-structure, changelog-quality, upstream-hygiene]
---

# Comment Quality

<!-- GC-20 --> Comments explain WHY code does this, not WHAT the next line does.

## Rules

### GC-20 — WHY not WHAT, density

- "/* increment counter */" → delete (code says WHAT, comment must say WHY).
- Multi-paragraph essay / numbered plan comment → compress to 2-8 line WHY block. Link to issue/pr for long history, not in comment.
- Doc scaffolding `/** @param` on private/internal helper → downgrade to plain `/*` WHY block or delete. Reserve full doc for exported public APIs. Grep for `name - summary` + `@param:` to catch — scaffolding appears under both markers.
- 50-word para cap aim (see changelog GC-12) applies to comments too.

### GC-21 — Placement, one source of truth at definition

- Doc comment lives at definition, not prototype/header when they differ. Header can have brief one-liner or none — deep WHY at def.
- Helper inserted? Doc left describing wrong function after insert still compiles — read for it.

### GC-22 — Subtle logic MUST have WHY

Genuinely subtle logic with no WHY comment is a bug. Check:

- Locking / ordering / lifetime / invariant / barriering / ownership transfer.
- Security / validation decision: why safe here but not elsewhere.
- Concurrency: who serializes, what can race, what barrier pairs where.

If you can answer "why not simpler?" you need a comment.

### GC-23 — Comment contradicted by a code change → rewrite in the same diff

Stale comment is worse than none, and a stale DOCSTRING is worse than a stale
comment: a comment narrates, a docstring makes a contract — one naming a
parameter, return key or field the code no longer has reads as an invitation to
call something that is not there. Rank the drift by what the text claims, not by
how close it sits to the edit.

- **Radius is the identifier, not the neighbourhood.** Removing a key, field,
  flag, function or config name is a rename in reverse: grep the WHOLE tree for
  that name — code, tests, docs, docstrings, comments — and settle every hit in
  the same commit (`change-splitting` GC-36 owns the completion evidence). The
  survivors are the ones no compiler reports: a docstring in the file you edited,
  or a comment in ANOTHER module that justified its own field by the removed thing.
- **Write what is true now, not what was true.** The replacement says why the code
  does what it does today; the retraction is history and belongs in the changelog,
  where a reader looking for it goes. GC-24 already bans provenance in shipped
  comments — a retraction note is provenance. A comment whose only justification
  was the removed thing is rewritten to that thing's own contract, or deleted.

### GC-24 — Public-only context

Per `upstream-hygiene`: no private infra, no internal mount paths, no "this is like our fix in X" cross-project lore. If comment needs external pairing, name only upstream public symbols, e.g. "Pair with update_cache() — must hold lock per contract in cache.c".

### GC-25 — Comment removal is cleanup, not fix — separate drive-by

Removing a long-wrong comment mixed with logic change inflates diff. Do: separate commit "Remove stale comment — no behavior change" or fold only when that stale comment explains logic you are changing now.

### GC-26 — Answer the reader's question in the caller's words

A comment on selection/fallback logic opens with the decision as the caller would ask it ("which overload does this call join?"), answered in concrete verbs — *match, guess, fall back* — not the machinery's nouns (*preference, narrowing, count answer*). Test: hide the code; if the comment only parses once you know the implementation's terms, rewrite it in the call site's terms. The fallback branch names what is unknown and what is used instead — never "keep the X answer" without saying what X is and why it is kept.

### GC-99 — Names and stored tokens mean something to a cold reader

New identifiers, test names, and comments carry behavior words, never plan-stage labels (`S1a`, `R5d-2`), mutant IDs (`M43`, `M-s1-skip`), or letter-number fixtures (`C1`, `D`). A name the reader cannot decode without the author's session notes is a wrong name: `file_scope_import_target`, not `s5_import_target`; `Widget`, not `C1`.

- Persisted strings are names with longer lives: row markers, edge kinds, and version tags outlive their authors — a cryptic prefix (`s5:`) ships a riddle to every database, while a word (`file:`) explains itself. Test and comment mentions of the token follow the same rule. Read the literal aloud — if it needs a decoder ring, spell it out.
- Exempt only the code's own documented taxonomy: a rule or algorithm name used identically in code and prose (`R1`–`R5` vetoes with the enum beside them, C3, MRO terms). Everything else is renamed or justified in the message.
- Catch it mechanically, every round — reviewers included. Grep the diff for the label shapes and clear each hit:
  `grep -nE '\bS-?[0-9]|R[0-9][a-z0-9-]*\b|\bM(-[a-z0-9-]+|[0-9]+)|Killer|\b[A-Z][0-9]+\b|_[a-z][0-9]+_'`.
  A hit that is not the documented taxonomy gets a behavior name before approve. Test: read each new name aloud cold — if it needs a glossary, rewrite.

### GC-100 — Function comments are imperative sentences, not noun-phrase chains

Write what it does, what it returns, and what the caller must do ("Return false if it did not block within 2s. The caller must still join it."). No noun phrases joined by semicolons ("Pin the calling thread on @cpu; 0 or an errno"). One or two short sentences; a derivation belongs in the changelog. Design comments that explain ordering may run long — only their sentences must stay short.

## Anti-patterns

| Bad | What to do |
|-----|-----------|
| `i++; // increment i` | delete |
| 20-line plan comment explaining iteration history | compress to invariant + Link to pr/issue |
| `/** This helper does X @param y */` on static private | `/* X because Y */` or delete if obvious |
| Comment says "see jira IN-123" | public link or gist: "See #123" |
| Comment describes other project's fix | rewrite for this project's invariants |

## Positive framing for comments too

Applies from generic-principles "Positive framing". Comment that says "This is not kernel code" or "This is not X" is defining by negation — rewrite to what it IS and its contract. Provenance ("was previously ...") belongs in the commit message or a provenance/reference doc, not in a code comment that ships.

## Verification

Use placeholder tokens for verification examples (self-dogfoods upstream-hygiene).

```bash
# Stale pattern: probe nearby file for contradictory TODO
git diff --unified=0 | grep -A2 -B2 "TODO\|XXX\|HACK"
# Private leakage — real scanner lives in private overlay; skeleton here uses placeholder marker
git diff HEAD 2>/dev/null | grep -E "^\+\s*(//|#|/\*|\*)" | grep -i "example\.invalid" && echo "REVIEW: placeholder marker still present — strip or rewrite" || echo OK
```

## Related

- `code-structure` owns helper extraction — this skill owns what comment moves with it.
- `upstream-hygiene` owns banned classes — this skill references it for examples.
- `references/generic-principles.md` Positive framing — where the tagline rule is encoded.
- `project-discovery` — sample the changesets of the files you touch for the project's comment style, terminology, and length.
