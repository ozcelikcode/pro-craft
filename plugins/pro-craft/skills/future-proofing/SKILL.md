---
name: future-proofing
description: Keeps a codebase easy to change for years - architecture decision records, AGENTS.md as the tool-neutral rule file, dependency and versioning policy, refactor over duplicate, YAGNI guard, privacy by design, and docs that stay true. Use when choosing a framework, database, library or architecture, when starting or restructuring a project, when adding a dependency, or when the user asks for something "scalable", "maintainable", "future-proof" or "ileriye dönük".
---

# Future-proofing

Future-proof does not mean building for imagined requirements. It means decisions are written down, the
code is simple enough to change, and nothing important lives only in someone's head or one tool's config.

## Write decisions down (ADRs)

Any decision that is expensive to reverse or not obvious from the code gets an ADR in `docs/adr/NNNN-title.md`
(template: `../bootstrapping-projects/templates/ADR.md`): context, options considered, decision, consequences.
Examples: framework, database, auth provider, sync strategy, multi-tenancy model, API versioning.
Never edit an accepted ADR's decision; supersede it with a new one.

## One rule file for every agent

- `AGENTS.md` at the repo root holds the always-true project rules (build/test commands, code rules,
  boundaries, quality bar). It is an open standard read by most coding agents.
- `CLAUDE.md` imports it (`@AGENTS.md`) and adds only Claude-specific notes.
- Keep both short: only what cannot be learned by reading the code. Remove rules that are no longer true.

## Simplicity as a long-term strategy

- Build what the current requirement needs. Add an abstraction when the second or third real use appears, not
  before. Delete speculative options and unused code.
- Prefer refactoring existing code over adding a near-copy. Duplication is the fastest-growing kind of debt in
  AI-assisted codebases.
- Keep modules small with explicit interfaces; dependencies point inward (UI → application → domain), never
  the reverse.
- Pure core, thin edges: business rules without IO are easy to test, port and keep.

## Choosing technology

Pick boring, well-supported options unless the requirement needs something else. For each candidate check:
maintenance activity, release history, documentation quality, community size, license, migration cost
away from it, and whether the team (and the agents) know it. Record the choice in an ADR.

## Dependency and versioning policy

- Every dependency is a liability: prefer the standard library and existing dependencies.
- Pin versions, commit lockfiles, update on a schedule (for example monthly) with tests, not ad hoc.
- Semantic versioning for anything others consume; a changelog for every release.
- Public APIs and data formats carry a version; plan migrations before breaking them.

## Data outlives code

- Schemas are designed deliberately (names, types, constraints), migrated forward, and documented.
- Export formats are documented and versioned so users and future systems can read them.
- Privacy by design (KVKK/GDPR): collect the minimum, define retention, support export and deletion,
  keep personal data out of logs and third-party tools unless there is a basis for it.

## Docs that stay true

- README: what it is, how to run it, how to test it, where decisions live. Nothing that duplicates the code.
- Prefer executable truth over prose: scripts for setup, tests for behaviour, schemas for contracts.
- When you change behaviour, update the doc in the same commit, or delete the stale doc.

## Portability across tools and models

Keep project knowledge in plain files in the repo (AGENTS.md, ADRs, SPEC.md, DESIGN.md), not in one
assistant's memory or settings. Any agent, model or new team member then starts with the same context.
