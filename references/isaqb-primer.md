# ISAQB / arc42 primer

Compact working knowledge for the Socratic dialogue in `SKILL.md`. This is not a copy of the
ISAQB curriculum — just enough structure to ask sharper questions and to have a concrete
alternative ready when challenging a proposal. Don't recite this to the user; use it.

## arc42's 12 sections (loose mental map, not a checklist)

1. **Introduction & Goals** — what the system does, top quality goals, stakeholders.
2. **Constraints** — technical, organizational, political constraints imposed from outside.
3. **Context & Scope** — system boundary, external interfaces, business and technical context.
4. **Solution Strategy** — the fundamental decisions and approaches shaping the architecture.
5. **Building Block View** — static decomposition into components/modules and their relations.
6. **Runtime View** — how building blocks collaborate at runtime for key scenarios.
7. **Deployment View** — technical infrastructure the system runs on and the mapping to it.
8. **Crosscutting Concepts** — cross-component solutions: security, persistence, error
   handling, logging, concurrency, etc.
9. **Architecture Decisions** — the ADRs; this section links to them rather than repeating them.
10. **Quality Requirements** — the quality tree and concrete quality scenarios.
11. **Risks & Technical Debt** — known risks and debt taken on knowingly.
12. **Glossary** — domain and technical terms used consistently across the document.

Use this order as the dialogue's backbone (§Socratic dialogue steps 1-5 map onto sections
1-3, 4, 5-7, and 10-11), but only go as deep into 5-7 as needed to stress-test the chosen
strategy — most conversations don't need a full pass through every section.

## ISO 25010 quality attribute categories

Functional suitability, performance efficiency, compatibility, usability, reliability,
security, maintainability, portability. When a stakeholder names a quality goal, place it in
one of these categories — it sharpens what's actually being asked for and surfaces goals
nobody mentioned (e.g. "modifiability" and "testability" are maintainability sub-categories
that are easy to forget).

## Quality scenario format

A quality goal is only real once it can be written as a scenario:

- **Stimulus** — the triggering event (a request, a failure, a change request).
- **Source** — who or what triggers it.
- **Artifact** — the part of the system affected.
- **Environment** — the conditions under which it occurs (normal load, peak load, degraded mode).
- **Response** — what the system does in response.
- **Response measure** — how it's measured/tested (a number, a threshold, a pass/fail check).

Example: "Under peak load (env), a user request (stimulus, source: end user) to the search
API (artifact) must return results (response) within 300ms at p95 (response measure)."

"Make it fast" has no artifact, environment, or response measure — it isn't a scenario yet.
Push until it becomes one.

## Pattern & trade-off catalog

Use these as the concrete alternatives to challenge a proposal with — not to force one onto
a decision that doesn't need it.

- **Layered** — clear separation, easy to reason about; risk of becoming a thin pass-through
  layer stack with no real isolation, and cross-layer shortcuts creeping in over time.
- **Hexagonal / ports & adapters** — isolates domain logic from infrastructure, good
  testability; more upfront structure and indirection than a straightforward layered design.
- **Event-driven** — decouples producers/consumers, scales independently; harder to reason
  about end-to-end flow, eventual consistency and ordering become real concerns.
- **Pipes & filters** — good for streaming/transform pipelines; awkward for anything needing
  shared state or random access across stages.
- **Client-server** — simple mental model, centralizes logic; server becomes a scaling and
  availability bottleneck if not designed for it.
- **Microservices** — independent deployability and scaling per service; adds distributed
  systems complexity (network calls, partial failure, data consistency) that a monolith
  doesn't have — only worth it when the independent-scaling/deployability need is real.

Trade-off checklist to run any candidate against: coupling and cohesion of the resulting
components, known failure modes (what happens when a dependency is slow or down), and
operational risk (what does this cost to run, monitor, and debug at 3am).

## Design principles for critique

- **Separation of concerns** — does a single component own more than one reason to change?
- **Information hiding** — is internal structure leaking through a public interface?
- **Coupling & cohesion** — are related things grouped together, and unrelated things
  independent enough to change without a ripple effect?
- **Explicit vs. implicit dependencies** — can you tell what a component depends on by
  reading its interface, or only by reading its implementation?

## Risk-based ADR triggers

An outcome of the dialogue deserves its own ADR when it involved: a choice between
competing libraries/patterns/architectures, a reversal of a previous approach, or something
a future engineer would plausibly ask "why was it done this way?" about. Routine
implementation detail with only one reasonable approach does not need one — writing it down
anyway erodes the log's value.
