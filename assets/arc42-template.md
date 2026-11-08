<!--
Authoritative arc42 architecture document template. skills/software-architecture/SKILL.md
points here as the source of truth; skills/software-architecture/scripts/validate_arc42.py
checks written files against this exact shape.
Filename: docs/architecture/arc42.md (single file, unless the user specifies otherwise).
-->

# Architecture Overview

## Introduction and Goals

What the system does, who its stakeholders are, and the top 2-3 quality goals driving the
architecture. Quality goals here should be scenario-shaped (see the primer's quality
scenario format), not vague adjectives.

## Constraints

Technical, organizational, or political constraints imposed from outside the design itself
(compliance, existing stack, team skill, budget/timeline).

## Context and Scope

The system boundary: what's inside vs. outside, and the external interfaces/systems it talks
to (business context and/or technical context).

## Solution Strategy

The fundamental decisions and approaches shaping the architecture — the "why this shape"
summary, one level above the individual ADRs.

## Building Block View

Static decomposition into components/modules and how they relate. Go only as deep as needed
to make the solution strategy concrete — this is not meant to mirror the full codebase.

## Runtime View

How the building blocks collaborate at runtime for the scenarios that matter most (the ones
tied to the quality goals in Introduction and Goals, or to a risk in Risks and Technical
Debt).

## Deployment View

The technical infrastructure the system runs on, and how building blocks map onto it.

## Crosscutting Concepts

Cross-component solutions that don't belong to one building block: security, persistence,
error handling, logging, concurrency, and similar concerns.

## Architecture Decisions

Link to the ADRs produced for this system, rather than duplicating their content:

- [NNNN-title](../adr/NNNN-title.md)

## Quality Requirements

The quality tree (quality goals broken down into sub-categories) and the concrete quality
scenarios backing each one.

## Risks and Technical Debt

Known risks and any technical debt taken on knowingly, with enough context that a future
reader understands what was traded off and why.

## Glossary

Domain and technical terms used consistently across this document, with a one-line
definition each.

<!--
Optional OKF frontmatter variant — use only if sibling files in the project's docs (ADR log
or elsewhere under docs/) already carry `---` YAML frontmatter with a `type:` field. When
adopted, prepend the block below before the `# Architecture Overview` line; otherwise omit
it entirely (no frontmatter, no behavior change).

---
type: Architecture
title: "Architecture Overview"
description: "one-line summary of the system's architecture"
tags: [architecture, arc42]
timestamp: <today's date, YYYY-MM-DD>
---
-->
