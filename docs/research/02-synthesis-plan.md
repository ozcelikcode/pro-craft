# Synthesis plan: findings → plugin parts

## Shape

A marketplace repo with two plugins, so MCP servers stay optional:

| Plugin | Contents | Why separate |
|---|---|---|
| `pro-craft` | skills, review agents, one secret-guard hook, templates | Safe to install everywhere; no network, no installs |
| `pro-craft-mcp` | Playwright (browser verification) and Context7 (current docs) MCP servers | Starts `npx` servers; users who already have them configured skip it |

Semgrep MCP needs a local install and an account (F7), so it is documented in the README, not bundled.

## Skills (pro-craft)

| Skill | Purpose | Findings |
|---|---|---|
| `working-with-discipline` | Core loop for every non-trivial task: understand → spec → plan → small verified steps → evidence → commit → lesson. Context hygiene, subagent use, unattended-run rules, long-task progress files | A1–A13, C1–C7, H4, H5 |
| `designing-interfaces` | Direction before code, tokens, ban lists (first- and second-generation clichés), copy, accessibility floor, screenshot critique loop. References: web, native, critique rubric | D1–D7, H1, H7 |
| `building-backends` | Contract first, boundaries, errors (no masking, fail closed), data and migrations, testing (red/green, real code path), observability, performance. Anti-patterns from AI-era code | E1–E4, A13, H3 |
| `securing-code` | OWASP 2025 checklist mapped to code actions, agent-specific risks (hallucinated packages, secrets, lethal trifecta, untrusted content), dependency verification procedure, quick threat model | F1–F7, H6 |
| `future-proofing` | ADRs, AGENTS.md as the tool-neutral rule file, dependency and versioning policy, refactor-over-duplicate, YAGNI guard, docs that stay true | G1–G3, C5, H2, H6 |
| `delegating-work` | Briefs for other agents (Antigravity, Codex, subagents) with ready quality blocks; parallelism limits; acceptance by evidence | ported from craft-quality, A9, A12 |
| `bootstrapping-projects` | User-invoked only: create AGENTS.md, CLAUDE.md, DESIGN.md, docs/adr, SPEC template, `.claude/settings.json` deny rules | A3, A4, B6, F6, G1 |

Production-readiness topics the owner did not list (H1–H8) are folded into the skill that owns each area and
collected in one `release-checklist.md` inside `working-with-discipline`.

## Agents (pro-craft)

| Agent | Role | Findings |
|---|---|---|
| `design-critic` | Reads screenshots, scores them with the rubric, returns ≤5 concrete fixes | D3, D6 |
| `security-reviewer` | Reviews a diff against the OWASP 2025 + agent-risk checklist; read-only tools | F1–F5, A9 |
| `spec-reviewer` | Fresh-context review of a diff against SPEC.md / acceptance criteria; "skip style" | A1, A9 |

## Hook (pro-craft)

One enforced rule only (A3, keep the enforced set small): `secret-guard` blocks Write/Edit content that contains
high-confidence secret patterns (private keys, cloud and API tokens). Fast, no network, exits 0 if Python is
missing. Formatting and test gates stay per project because commands differ.

## Dropped and why

- Caveman-style output compression: a style choice, not a quality rule.
- Specific tool rankings from vendor blogs (DesignRevision etc.): promotional.
- Unverified statistics (Veracode %, GitGuardian %): used only as "measured risk exists", never as numbers in
  rules.
- Model-specific routing tables: change monthly (B2: no time-sensitive content); kept in the user's own
  agent-delegation skill instead.
