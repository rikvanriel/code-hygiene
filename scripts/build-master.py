#!/usr/bin/env python3
"""Build the reviewable-code master bundle from the individual skills.

The master skill (skills/reviewable-code/) is for agents that cannot load
skills by name one at a time: installing that single skill installs every
rule as a reference file under references/, loaded on demand by path.

Sources stay canonical. This script generates, deterministically:
  - skills/reviewable-code/references/<skill>.md   (body of each source skill)
  - for skills over SPLIT_OVER body lines: references/<skill>/<section>.md
    per heading, so a phase entry can load only the sections it needs
  - the index between markers in the master SKILL.md, grouped by project
    phase (load this set before starting that phase; cumulative)
  - the reviewable-code rows of skills/references.manifest

Usage:
  build-master.py            regenerate bundle + index + manifest rows
  build-master.py --check    fail if the committed bundle differs from sources

Excluded from the bundle: the master itself and `catalog` (an install-time
picker, not rules an agent applies mid-task).
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
MASTER = SKILLS / "reviewable-code"
EXCLUDE = {"reviewable-code", "catalog"}
BEGIN = "<!-- BEGIN GENERATED INDEX (scripts/build-master.py; do not edit by hand) -->"
END = "<!-- END GENERATED INDEX -->"

# Project phase -> ordered (skill, when-to-load-in-this-phase[, sections])
# entries. A skill may appear in several phases with a different reason
# each time. Load order within a phase is the order listed. Every bundled
# skill must appear in at least one phase (checked below, fail loudly
# otherwise). For split skills (>SPLIT_OVER body lines) an entry may name
# section slugs to load only those files; every section must be named by
# at least one entry.
SPLIT_OVER = 160

WRITER_SECTIONS = ["intro", "trigger", "loop-5-questions-per-iteration",
    "a-what-s-wrong-with-this-plan", "gate-audit-before-any-plan-ships",
    "b-is-there-a-materially-better-way",
    "split-the-work-into-small-separately-testable-changes",
    "c-is-something-missing-from-this-plan",
    "d-are-prerequisites-and-boundaries-explicit",
    "e-simple-words-unambiguous", "minimal-core-extraction",
    "quantitative-performance-plans-throughput-quantization-k",
    "converged-criteria", "plan-format", "boundary-vs-socratic-spec",
    "related"]
DISPATCH_SECTIONS = ["successive-reviewers",
    "direct-reviewer-rounds-resume-not-redispatch",
    "single-lineage-discipline", "chained-plan-gated-review-chain",
    "self-sustaining-iteration-chain-parent-drives-outer-loop",
    "parallel-reviewers-blind-first-reconcile-after",
    "live-amendments-to-a-running-plan", "human-escalation-when-to-ask"]
PHASES = [
    ("Discover / spec", [
        ("project-discovery", "starting in an unfamiliar repo or area"),
        ("systematic-debugging", "a bug fix: root cause before planning"),
        ("socratic-spec", "the goal is ambiguous; clarify it before planning"),
        ("language-style-sampling", "sampling the repo's local style once, before writing anything"),
    ]),
    ("Plan", [
        ("plan-iteration-gate", "drafting or refining a plan until writer and reviewer agree (core loop sections)", WRITER_SECTIONS),
        ("plan-iteration-gate", "sending the plan to reviewers and driving the rounds (dispatch sections): briefs, resume rounds, lineage, escalation", DISPATCH_SECTIONS),
        ("change-splitting", "drafting the plan as small separately-testable steps, agreed with reviewers before implementing"),
        ("evidence-discipline", "gate numbers and premises measured, not asserted"),
        ("factual-integrity", "every plan claim about existing code verified against the tree"),
    ]),
    ("Implement", [
        ("code-structure", "the shape is unclear: long or deep functions, unclear ownership"),
        ("comment-quality", "commenting new code as you write it, not only in the later write-up"),
        ("change-splitting", "splitting the work into small, separately testable changes"),
        ("systematic-debugging", "fixing a bug: root-cause before fixing"),
        ("repo-hygiene", "deciding where new files and data live in the tree"),
        ("evidence-discipline", "measuring anything while building"),
    ]),
    ("Write comments / draft commit message", [
        ("comment-quality", "writing or changing code comments and docstrings"),
        ("changelog-quality", "drafting the commit message, PR body, or cover letter"),
        ("language-style-sampling", "applying the sampled style to comments and the commit message"),
        ("upstream-hygiene", "the change goes to an external project"),
        ("factual-integrity", "numbers, hashes, and claims in the message verified against the tree"),
    ]),
    ("Measure / validate", [
        ("evidence-discipline", "benchmarking or validating against ground truth; setup stated with every number"),
        ("factual-integrity", "verifying every reported number, hash, and claim"),
    ]),
    ("Commit locally + review", [
        ("self-review-gate", "commit locally first, then judge the whole commit — message and diff together — pinned to its hash"),
        ("change-splitting", "judging whether the commit is the one agreed step: one mechanism, bisectable"),
        ("plan-iteration-gate", "the on-plan check: (c) missing/on-plan and (d) boundaries against the plan of record", ["c-is-something-missing-from-this-plan", "d-are-prerequisites-and-boundaries-explicit"]),
        ("factual-integrity", "verifying the commit's claims — numbers, hashes, quotes — against the tree"),
        ("upstream-hygiene", "judging external-readiness: no private paths, hostnames, or internal names in message, comments, or diff"),
        ("llm-tells", "final pass over the commit message text before the verdict"),
        ("code-structure", "judging whether the shape under review is the right shape"),
        ("changelog-quality", "reviewing the committed message (hash-pinned)"),
        ("comment-quality", "reviewing comments in the change under review"),
        ("language-style-sampling", "judging whether comments and the commit message match the repo's sampled style"),
    ]),
    ("Hand off", [
        ("pre-commit-check", "final gate before push or PR (the commit is already local and reviewed)"),
        ("upstream-hygiene", "submission gate: nothing leaves without a human"),
        ("llm-tells", "final pass over outbound text before sending"),
        ("artifact-handoff", "delivering the result to a person or the next agent"),
    ]),
    ("Edit a skill", [
        ("skill-authoring", "writing, editing, or reviewing a skill file"),
    ]),
]


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip().strip('"')
    return meta, text[end + 5:]


def source_skills():
    out = []
    for d in sorted(SKILLS.iterdir()):
        if d.is_dir() and d.name not in EXCLUDE and (d / "SKILL.md").is_file():
            out.append(d.name)
    return out


def entry_parts(entry):
    skill, when = entry[0], entry[1]
    sections = entry[2] if len(entry) > 2 else None
    return skill, when, sections


def slugify(heading):
    s = re.sub(r"^#{2,3}\s+", "", heading).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:56].strip("-")


def split_sections(body):
    """(slug, heading, chunk) per ##/### heading; preamble slug is intro."""
    parts, head, cur = [], None, []
    for line in body.splitlines(True):
        if re.match(r"^#{2,3} ", line):
            if head is not None or cur:
                parts.append((head, "".join(cur)))
            head, cur = line.strip(), [line]
        else:
            cur.append(line)
    if head is not None or cur:
        parts.append((head, "".join(cur)))
    out, seen = [], set()
    for head, chunk in parts:
        slug = "intro" if head is None else slugify(head)
        base, n = slug, 2
        while slug in seen:
            slug = f"{base}-{n}"
            n += 1
        seen.add(slug)
        out.append((slug, head or "(intro)", chunk.lstrip("\n")))
    return out


def body_of(name):
    text = (SKILLS / name / "SKILL.md").read_text()
    meta, body = parse_frontmatter(text)
    return meta.get("version", "unknown"), body


def split_map(names):
    """skill -> [slugs] for skills over SPLIT_OVER body lines, else absent."""
    out = {}
    for n in names:
        _, body = body_of(n)
        if len(body.splitlines()) > SPLIT_OVER:
            out[n] = [s for s, _, _ in split_sections(body)]
    return out


def validate_phase_map(names, splits):
    covered = set()
    section_covered = {}
    errors = []
    for _, entries in PHASES:
        for entry in entries:
            skill, _, sections = entry_parts(entry)
            covered.add(skill)
            if sections is None:
                if skill in splits:
                    section_covered.setdefault(skill, set()).update(splits[skill])
                continue
            if skill not in splits:
                errors.append(f"phase entry names sections of unsplit skill: {skill}")
                continue
            unknown = [s for s in sections if s not in splits[skill]]
            for s in unknown:
                errors.append(f"phase entry names unknown section {s} of {skill}")
            section_covered.setdefault(skill, set()).update(
                s for s in sections if s in splits[skill])
    for skill in sorted(covered - set(names)):
        errors.append(f"phase map names unknown skill: {skill}")
    for name in names:
        if name not in covered:
            errors.append(f"skill in no phase: {name}")
    for name, slugs in splits.items():
        missing = [s for s in slugs if s not in section_covered.get(name, set())]
        for s in missing:
            errors.append(f"section in no phase: {name}/{s}")
    return errors


def reference_files(name, splits):
    """path -> content for one skill: whole file, or section files if split."""
    version, body = body_of(name)
    src = f"skills/{name}/SKILL.md (version {version})"
    if name not in splits:
        header = (
            f"<!-- Generated by scripts/build-master.py from {src}. "
            "Do not edit here; edit the source skill and regenerate. -->\n\n"
            f"# {name} — bundled reference\n\n"
            f"Source: `skills/{name}/SKILL.md` (version {version}). "
            "Loaded on demand by the reviewable-code master skill.\n\n"
        )
        return {MASTER / "references" / f"{name}.md":
                (header + body.lstrip("\n")).rstrip("\n") + "\n"}
    files = {}
    for slug, heading, chunk in split_sections(body):
        header = (
            f"<!-- Generated by scripts/build-master.py from {src}, section "
            f"{heading!r}. Do not edit; edit source and regenerate. -->\n\n"
            f"# {name} — {heading.lstrip('# ').strip()}\n\n"
        )
        files[MASTER / "references" / name / f"{slug}.md"] = \
            (header + chunk).rstrip("\n") + "\n"
    return files


def index_section(names, splits):
    lines = []
    for phase, entries in PHASES:
        lines += [f"### Phase: {phase}", "",
                  "| Load this reference | Why now |", "|---|---|"]
        for entry in entries:
            skill, when, sections = entry_parts(entry)
            if sections:
                for s in sections:
                    lines.append(f"| `references/{skill}/{s}.md` | {when} |")
            elif skill in splits:
                for s in splits[skill]:
                    lines.append(f"| `references/{skill}/{s}.md` | {when} |")
            else:
                lines.append(f"| `references/{skill}.md` | {when} |")
        lines.append("")
    return "\n".join(lines) + "\n"


def master_with_index(names, splits):
    path = MASTER / "SKILL.md"
    text = path.read_text()
    if BEGIN not in text or END not in text:
        raise SystemExit(f"master SKILL.md lacks index markers:\n{BEGIN}\n{END}")
    pre, rest = text.split(BEGIN, 1)
    _, post = rest.split(END, 1)
    return pre + BEGIN + "\n\n" + index_section(names, splits) + "\n" + END + post


def manifest_with_rows(names, splits):
    path = SKILLS / "references.manifest"
    rows = [l for l in path.read_text().splitlines()
            if not l.startswith("reviewable-code\t")]
    rels = []
    for n in names:
        if n in splits:
            rels += [f"references/{n}/{s}.md" for s in splits[n]]
        else:
            rels.append(f"references/{n}.md")
    rows += [f"reviewable-code\t{r}\tskills/reviewable-code/{r}" for r in rels]
    # Docs the bundle cites by installed path; individuals carry these
    # through their own manifest rows, the bundle needs its own copies.
    for rel, src in [
        ("references/conventional-commits.md",
         "docs/references/conventional-commits.md"),
        ("references/generic-principles.md", "docs/generic-principles.md"),
        ("references/kernel-style-as-example.md",
         "docs/references/kernel-style-as-example.md"),
        ("references/changeset-idiom-example.md",
         "docs/references/changeset-idiom-example.md"),
    ]:
        rows.append(f"reviewable-code\t{rel}\t{src}")
    return "\n".join(rows) + "\n"


def bump_master_version(text):
    m = re.search(r"^version: (\d+)\.(\d+)\.(\d+)$", text, re.M)
    if not m:
        return text
    bumped = f"version: {m.group(1)}.{m.group(2)}.{int(m.group(3)) + 1}"
    return text[:m.start()] + bumped + text[m.end():]


def planned(names, splits):
    """path -> content for every file the builder owns."""
    files = {}
    for n in names:
        files.update(reference_files(n, splits))
    files[MASTER / "SKILL.md"] = master_with_index(names, splits)
    files[SKILLS / "references.manifest"] = manifest_with_rows(names, splits)
    differs = any(not p.is_file() or p.read_text() != c
                  for p, c in files.items())
    if differs:
        key = MASTER / "SKILL.md"
        files[key] = bump_master_version(files[key])
    return files


def main():
    check = "--check" in sys.argv[1:]
    names = source_skills()
    splits = split_map(names)
    errors = validate_phase_map(names, splits)
    if errors:
        for e in errors:
            print(f"build-master: {e}", file=sys.stderr)
        return 1
    files = planned(names, splits)
    refdir = MASTER / "references"
    planned_refs = {p for p in files if p.is_relative_to(refdir)}
    actual_refs = set(refdir.rglob("*.md")) if refdir.is_dir() else set()
    if check:
        stale = [str(p.relative_to(REPO)) for p, content in sorted(files.items())
                 if not p.is_file() or p.read_text() != content]
        extra = [str(p.relative_to(REPO)) for p in sorted(actual_refs - planned_refs)]
        if stale or extra:
            for p in stale + extra:
                print(f"build-master: stale or unexpected: {p}")
            print("build-master: run scripts/build-master.py to regenerate")
            return 1
        print(f"build-master: bundle current ({len(names)} references, "
              f"{len(planned_refs)} files)")
        return 0
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    for p in sorted(actual_refs - planned_refs):
        p.unlink()
        try:
            p.parent.rmdir()
        except OSError:
            pass
    print(f"build-master: wrote {len(files)} files ({len(names)} references, "
          f"{len(planned_refs)} reference files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
