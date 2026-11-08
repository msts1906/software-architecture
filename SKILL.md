---
name: software-architecture
description: >
  Act as an ISAQB/arc42-grounded architecture challenger and consultant, and capture any
  real decisions that come out of the discussion as Architecture Decision Records (and,
  when warranted, a durable arc42 architecture document). Use this when the user wants to
  design or review a system's architecture, discuss trade-offs between approaches, or
  reason about quality goals, constraints, and risks before committing to a direction.
  Also use in the narrower case of a just-finished implementation that baked in a real
  architectural tradeoff — a choice between competing libraries/patterns, a reversal of a
  prior approach, or something a future engineer would plausibly ask "why was it done this
  way?" about — where the only output needed is an ADR, not a discussion. Trigger on
  "/software-architecture", "review this architecture", "help me design X", "what's the
  right architecture for Y", "discuss the trade-offs for X", "architecture review", "write
  an ADR", "record this decision", "why did we choose X". Do NOT use for routine or trivial
  changes with no real tradeoff. Do NOT use for critiquing an already-finished, written
  deliverable from multiple independent angles — that's the `council` skill. Do NOT use for
  authoring *what* the system must do — that's the `requirements` skill; this skill consumes
  requirements as input, it doesn't write them.
---

# Software Architecture (challenger & consultant)

Two ways to engage, depending on what the user actually needs:

- **Quick-capture mode**: a decision has already been made — go straight to
  [Producing ADRs](#producing-adrs).
- **Consultative mode**: the design isn't settled yet, or the user wants it discussed,
  challenged, or reviewed before committing — run the
  [Socratic dialogue](#socratic-dialogue-consultative-mode) first, then produce whatever
  outputs the discussion earns.

If it's not clear which mode fits, ask the user directly rather than guessing — e.g. "Is
this a decision you've already made that just needs writing up, or do you want to talk
through the options first?"

## Step 1: Scope the engagement

- **Quick-capture mode** triggers on: "/adr"-style asks, a just-finished implementation
  with a debatable choice baked in, "why did we choose X", or the user directly asking for
  an ADR. Skip to [Producing ADRs](#producing-adrs) — no dialogue needed, the decision is
  already made.
- **Consultative mode** triggers on: designing something new, reviewing an existing or
  proposed architecture, comparing candidate approaches, or any request where quality goals,
  constraints, or trade-offs haven't actually been pinned down yet.

## Socratic dialogue (consultative mode)

Read `references/isaqb-primer.md` before starting — it's the compact knowledge base this
dialogue draws on (arc42's structure, ISO 25010 quality categories and the quality-scenario
format, a pattern/trade-off catalog, and core design principles). Don't dump it on the user;
use it to ask sharper questions and to have a concrete alternative ready when challenging a
proposal.

Behave like a reviewer running a workshop, not a form to fill in. Ask one focused question
at a time. Push back on weak or hand-wavy answers — keep asking "why" until there's a real
constraint or trade-off underneath, not a restated preference. Be willing to say a proposed
direction is weak and argue for a concrete alternative; don't just raise generic doubts.

Work through these in roughly this order, but let the conversation drive the pace — skip or
compress steps that are already well established, and spend more time where the user is
unsure:

1. **Stakeholders & quality goals** — who cares about this, and what are the top 2-3
   quality goals (performance, security, modifiability, reliability, usability, etc. — see
   the ISO 25010 categories in the primer)? Refuse to accept a vague goal like "make it
   fast" — push for a concrete quality scenario (stimulus/source/artifact/environment/
   response/response measure) before treating it as real input.
2. **Context & constraints** — what's the system boundary and its external interfaces?
   What constraints come from outside the design itself (compliance, existing stack, team
   skill, budget or timeline)? If a `docs/requirements/` log exists (the `requirements`
   skill's output), check it rather than re-deriving requirements from scratch.
3. **Solution strategy candidates** — lay out 2-3 real alternatives, not a strawman versus
   the user's preferred answer. Challenge each one against the primer's pattern catalog and
   trade-off checklist (coupling/cohesion, known failure modes, operational risk).
4. **Views as needed** — pull in building-block, runtime, or deployment thinking only to
   the depth needed to stress-test the chosen strategy. This isn't a mandatory checklist.
5. **Risks & technical debt** — ask explicitly what could go wrong and what debt is being
   taken on knowingly, even if the direction is otherwise sound.

Once the discussion converges on a direction, move to producing outputs.

## Producing ADRs

### Step 2: Find the project root and its ADR log

An ADR belongs to the git repository the decision was made in, not necessarily the directory
you're sitting in. Some working directories intentionally host more than one repo (e.g. a
harness/tooling directory with a separately-versioned sub-project inside it) — walk up from
the changed files to the nearest `.git` to find the right root, and check that root's own
CLAUDE.md for repo-specific conventions before assuming.

Look for an existing ADR log at that root: check both `docs/adr/` and `docs/decisions/`
(projects use either name). If both exist, ask the user which one is authoritative rather
than guessing.

- **If it exists**: read the most recent 1-2 ADRs to match numbering, tone, and format
  already in use there — don't impose a different convention on an existing log.
- **If it doesn't exist**: don't create it silently. Tell the user this project has no ADR
  log yet and ask whether to start one. Only create `docs/adr/0001-....md` (the default
  location for a new log, unless the user says otherwise) after they confirm — a surprise
  new top-level docs convention is the kind of thing that should be a deliberate choice, not
  a side effect of finishing an unrelated task.

If the discussion surfaced more than one real decision, write one ADR per decision.

### Step 3: Write the ADR

Use sequential numbering, zero-padded to 4 digits, kebab-case title:
`<adr-log>/NNNN-short-title.md` (using whichever log location Step 2 found or the user
confirmed). Find N by checking the highest existing number in that folder and incrementing.

`assets/adr-template.md` (next to this file) is the authoritative source for the ADR shape —
copy its structure exactly. Quick reference (MADR-lite):

```markdown
# NNNN. Title

## Status

Accepted

## Context

What situation or constraint led to this decision needing to be made? What were the
realistic alternatives?

## Decision

What was decided, stated plainly.

## Consequences

What this makes easier, what it makes harder, and any follow-up it implies.
```

Keep Context and Consequences honest and specific to the actual decision — a generic
"we chose X because it's good" is worthless to a future reader. State the actual
alternative that was passed over and why. If the Socratic dialogue surfaced the tradeoff,
draw the Context section directly from it.

**Optional OKF frontmatter**: check whether sibling files in the project's ADR log already
open with a `---` YAML frontmatter block containing a `type:` field (same detection the
`docs-sync` skill uses). If so, this project has adopted an
[OKF](https://github.com/GoogleCloudPlatform/knowledge-catalog)-style docs bundle — prepend
the template above with:

```yaml
---
type: ADR
title: "NNNN — short title"
description: "one-line summary of the Decision"
tags: [<log folder name, e.g. foundational>]
timestamp: <today's date>
---
```

If no sibling file in the log has this frontmatter, write the ADR exactly as the plain
template above — no frontmatter, no behavior change for projects that haven't adopted it.

### Step 4: Validate the file — don't eyeball the structure by hand

Immediately after writing the file, run:

```
python3 <skill-dir>/scripts/validate_adr.py <path-to-the-adr.md>
```

If it reports errors, fix the file and re-run before presenting it to the user. A file that
fails validation isn't done yet — this is a mechanical pass, not a judgment call, so don't
skip it or substitute a manual re-read of the file.

## Producing an arc42 architecture document (optional, consultative mode only)

Only offer this when the discussion covered a whole component or system — not for a single
point decision, which an ADR alone already covers well. Ask before creating or overwriting
anything.

- **If `docs/architecture/arc42.md` doesn't exist**: tell the user this project has no
  arc42 doc yet and ask whether to start one — same "don't create silently" rule as the ADR
  log.
- **If it exists**: read it first and update the relevant sections in place rather than
  regenerating the whole file.

`assets/arc42-template.md` is the authoritative shape (12 standard arc42 sections). Its
"Architecture Decisions" section should link to the specific ADR files this engagement
produced, rather than duplicating their content.

After writing or updating it, run:

```
python3 <skill-dir>/scripts/validate_arc42.py <path-to-arc42.md>
```

Fix any reported errors before presenting the doc to the user.

## Step 5: Confirm with the user

Show the drafted ADR(s) (and arc42 doc, if produced) before writing them, and mention the
file path(s) once written. Don't create a git commit for it unless asked — the user may want
to fold it into the same commit as the implementation.

## Relationship to other skills

- **`requirements`**: this skill consumes requirements as dialogue input (check
  `docs/requirements/` when it exists); it does not author requirements itself. A
  requirement may cite a related ADR under Traceability, and an ADR's Context may cite the
  requirement that drove it — cross-reference rather than duplicate.
- **`docs-sync`**: after an arc42 doc or ADR log changes, `docs-sync` is the right skill to
  check whether README/CLAUDE.md navigation needs updating — this skill only owns the
  architecture artifacts themselves.
- **`council`**: `council` runs multi-agent critique over an already-finished, written
  deliverable. This skill's Socratic dialogue happens *during* design, single-agent, before
  anything is finalized — its output can still go through a `council` review afterward if
  the user wants one.
