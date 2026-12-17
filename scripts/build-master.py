#!/usr/bin/env python3
"""Build the reviewable-code master bundle from the individual skills.

The master skill (skills/reviewable-code/) is for agents that cannot load
skills by name one at a time: installing that single skill installs every
rule as a reference file under references/, loaded on demand by path.

Sources stay canonical. This script generates, deterministically:
  - skills/reviewable-code/references/<skill>.md   (body of each source skill)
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

# Project phase -> ordered (skill, when-to-load-in-this-phase) entries.
# A skill may appear in several phases with a different reason each time.
# Load order within a phase is the order listed. Every bundled skill must
# appear in at least one phase (checked below, fail loudly otherwise).
PHASES = [
    ("Discover / spec", [
        ("project-discovery", "starting in an unfamiliar repo or area"),
        ("systematic-debugging", "a bug fix: root cause before planning"),
        ("socratic-spec", "the goal is ambiguous; clarify it before planning"),
        ("language-style-sampling", "sampling the repo's local style once, before writing anything"),
    ]),
    ("Plan", [
        ("plan-iteration-gate", "drafting or refining a plan until writer and reviewer agree"),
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
        ("factual-integrity", "verifying the commit's claims — numbers, hashes, quotes — against the tree"),
        ("llm-tells", "final pass over the commit message text before the verdict"),
        ("code-structure", "judging whether the shape under review is the right shape"),
        ("changelog-quality", "reviewing the committed message (hash-pinned)"),
        ("comment-quality", "reviewing comments and docstrings in the change"),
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


def validate_phase_map(names):
    covered = {skill for _, entries in PHASES for skill, _ in entries}
    errors = []
    for skill in sorted(covered - set(names)):
        errors.append(f"phase map names unknown skill: {skill}")
    for name in names:
        if name not in covered:
            errors.append(f"skill in no phase: {name}")
    return errors


def reference_content(name):
    text = (SKILLS / name / "SKILL.md").read_text()
    meta, body = parse_frontmatter(text)
    version = meta.get("version", "unknown")
    header = (
        f"<!-- Generated by scripts/build-master.py from skills/{name}/SKILL.md "
        f"(version {version}). Do not edit here; edit the source skill and regenerate. -->\n\n"
        f"# {name} — bundled reference\n\n"
        f"Source: `skills/{name}/SKILL.md` (version {version}). "
        "Loaded on demand by the reviewable-code master skill.\n\n"
    )
    return header + body.lstrip("\n")


def index_section(names):
    lines = []
    for phase, entries in PHASES:
        lines += [f"### Phase: {phase}", "",
                  "| Load this reference | Why now |", "|---|---|"]
        for skill, when in entries:
            lines.append(f"| `references/{skill}.md` | {when} |")
        lines.append("")
    return "\n".join(lines) + "\n"


def master_with_index(names):
    path = MASTER / "SKILL.md"
    text = path.read_text()
    if BEGIN not in text or END not in text:
        raise SystemExit(f"master SKILL.md lacks index markers:\n{BEGIN}\n{END}")
    pre, rest = text.split(BEGIN, 1)
    _, post = rest.split(END, 1)
    return pre + BEGIN + "\n\n" + index_section(names) + "\n" + END + post


def manifest_with_rows(names):
    path = SKILLS / "references.manifest"
    rows = [l for l in path.read_text().splitlines()
            if not l.startswith("reviewable-code\t")]
    rows += [f"reviewable-code\treferences/{n}.md\tskills/reviewable-code/references/{n}.md"
             for n in names]
    return "\n".join(rows) + "\n"


def planned(names):
    """path -> content for every file the builder owns."""
    files = {MASTER / "references" / f"{n}.md": reference_content(n) for n in names}
    files[MASTER / "SKILL.md"] = master_with_index(names)
    files[SKILLS / "references.manifest"] = manifest_with_rows(names)
    return files


def main():
    check = "--check" in sys.argv[1:]
    names = source_skills()
    errors = validate_phase_map(names)
    if errors:
        for e in errors:
            print(f"build-master: {e}", file=sys.stderr)
        return 1
    files = planned(names)
    if check:
        stale = [str(p.relative_to(REPO)) for p, content in sorted(files.items())
                 if not p.is_file() or p.read_text() != content]
        extra = [str(p.relative_to(REPO)) for p in
                 sorted((MASTER / "references").glob("*.md"))
                 if p.name.removesuffix(".md") not in names] \
            if (MASTER / "references").is_dir() else []
        if stale or extra:
            for p in stale + extra:
                print(f"build-master: stale or unexpected: {p}")
            print("build-master: run scripts/build-master.py to regenerate")
            return 1
        print(f"build-master: bundle current ({len(names)} references)")
        return 0
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    print(f"build-master: wrote {len(files)} files ({len(names)} references)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
