# Research findings (2026-11-28)

Each finding has an id used by `02-synthesis-plan.md`. Source quality: **[P]** primary (Anthropic docs, OWASP,
official vendor docs), **[S]** secondary practitioner writing, **[V]** vendor or promotional; treat with care.

## A. Anthropic working style

- **A1 Verification is the single biggest lever.** Give Claude a check that returns pass/fail (tests, build exit
  code, linter, fixture diff, screenshot vs mockup). Ask for evidence (command + output, screenshot), not "tests
  pass". [P] code.claude.com/docs/en/best-practices; Boris Cherny calls it "probably the most important thing". [S]
- **A2 Four failure types:** missing context Claude cannot get from the repo; claiming done without a check; a
  must/never rule skipped; a task costing more time/tokens than it should. [P] best-practices
- **A3 Instructions vs enforcement.** Prompt, CLAUDE.md and skills are advisory; hooks, deny rules and managed
  settings are enforced. Use enforcement only for zero-exception rules and keep that set small. [P] best-practices
- **A4 CLAUDE.md:** only what Claude cannot learn by reading the code (exact test/lint commands, misleading
  patterns, decisions not in the repo, anything corrected twice). Under ~200 lines. No architecture tour. No ALL
  CAPS / IMPORTANT emphasis (causes over-application). [P] best-practices
- **A5 After a correction, write the lesson down** ("update CLAUDE.md so you don't make that mistake again").
  [S] Boris Cherny threads
- **A6 Plan first for non-trivial work**: plan mode, iterate on the plan, then implement; a good plan is usually
  one-shot. [S] Boris Cherny. Interview → SPEC.md → fresh session builds from it. [P] best-practices; [S] spec-driven
  development guides
- **A7 Context hygiene:** `/clear` between unrelated tasks; after two failed corrections, clear and restate with
  what was learned instead of a third correction. One objective per session. [P] best-practices; [S] HN-derived tips
- **A8 Prompts are specific:** name the file, the symptom, and what "fixed" means; give material directly
  (@file, screenshots, piped output). "Think hard"/"don't be lazy" are not effort controls and cause over-work.
  [P] best-practices
- **A9 Subagents** keep long output out of main context and give independent review; they cost tokens and gather
  context slowly. Restrict tools for reviewers; cheap model for simple jobs. A fresh reviewer that never saw the
  conversation catches more. [P] best-practices, context engineering
- **A10 Long-running work:** progress file + feature list (JSON, all failing at start), one feature at a time,
  clean commit at session end, session-start routine (read progress, git log, run init, smoke test before new
  work). Mark done only after end-to-end verification as a user would. [P] effective-harnesses article
- **A11 Context is finite** ("context rot"): smallest set of high-signal tokens; just-in-time retrieval;
  structured notes outside the context. [P] context engineering article
- **A12 Unattended runs** need a definition of done, self-check, scope limits, turn/budget caps and a human gate
  before merge/deploy. Test a batch on 3 items first. [P] best-practices
- **A13 TDD works especially well with agents**: red first, then green; guards against trivially passing tests
  and unneeded code. [P] Anthropic security team practice; [S] Simon Willison red/green TDD

## B. Skill and plugin authoring

- **B1** Description: third person, what + when, key trigger terms, ≤1024 chars. Body < 500 lines; details in
  one-level-deep reference files; reference files > 100 lines get a table of contents. [P] skills best practices
- **B2** Only add what Claude does not already know; challenge each paragraph's token cost. Defaults with an
  escape hatch, not menus. Consistent terminology. No time-sensitive content. [P]
- **B3** Degrees of freedom: text for judgment calls, exact scripts for fragile operations. Checklists and
  validate → fix → repeat loops for complex workflows. [P]
- **B4** Evaluation-driven: baseline without the skill, ≥3 scenarios, iterate. Gerund names (`designing-…`).
  Names cannot contain "claude" or "anthropic". [P]
- **B5** Plugin: `.claude-plugin/plugin.json` (name required), `skills/`, `agents/`, `hooks/hooks.json`,
  `.mcp.json` at plugin root. Marketplace: `.claude-plugin/marketplace.json` with `name`, `owner`, `plugins[]`
  (`source: "./plugins/x"`). Plugin names must not start with `claude-`/`anthropic-`. Validate with
  `claude plugin validate`. Plugin agents ignore `hooks`/`mcpServers`/`permissionMode` frontmatter.
  `${CLAUDE_PLUGIN_ROOT}` for paths; secrets through `userConfig` with `sensitive: true`. [P] plugins reference
- **B6** Side-effecting workflows get `disable-model-invocation: true`. [P]
- **B7** Install skills only from trusted sources; read bundled scripts. [P] Agent Skills engineering post

## C. Practitioner secrets

- **C1** Run several sessions in parallel in worktrees; notifications tell you which needs input. [S] Cherny
- **C2** Reusable slash commands/skills for daily workflows; a code-simplifier pass after the work; a verify-app
  agent with detailed end-to-end instructions. [S] Cherny
- **C3** Claude tests UI changes itself in a real browser and iterates. [S] Cherny; Anthropic Product Design team
  loops on Figma + tests. [P]
- **C4** "Hoard things you know how to do": keep working examples and have agents combine them. Agentic manual
  testing: make the agent exercise the code directly and record it. [S] Simon Willison, Agentic Engineering
  Patterns
- **C5** Agents over-engineer, especially when told "production-ready"; insist on YAGNI/KISS. [S]
- **C6** Always read the code it writes; review is not optional. [S]
- **C7** Hooks are deterministic where CLAUDE.md is advisory: formatter after edits, test gate before commit.
  Keep hooks fast (latency adds up per edit). [S]

## D. Design quality

- **D1** Generic UI = the statistical median: Inter/Roboto/system fonts, purple gradient on white, predictable
  layouts, cookie-cutter components. Ban by name and pick deliberately; models then converge on the next cliché
  (Space Grotesk), so vary. [P] Anthropic frontend aesthetics cookbook
- **D2** Guide each dimension separately: typography (strong weight/size contrast, one distinctive family),
  color (dominant color + sharp accent, not an even palette), motion (one orchestrated moment over scattered
  micro-interactions), backgrounds/atmosphere. [P] cookbook
- **D3** Ground the design in the subject: name the audience and primary job; open with the most characteristic
  thing of that world. Plan first (4–6 named hex colors, type roles, ASCII wireframe), check the plan against the
  brief for generic choices, then build, then screenshot and critique. One memorable element, the rest quiet.
  [P] anthropics/skills frontend-design
- **D4** Second-generation AI clichés to avoid as well: cream + terracotta, near-black + acid green, identical
  rounded-card SaaS kits, eyebrow labels, middle-dot meta strings, mono data labels, arrows on every link,
  fade-up on every section, hover effect on every card. [P] frontend-design skill
- **D5** Copy is design: plain verbs, sentence case, CTA matches its result, errors say what happened and how to
  fix it without apologizing. [P] frontend-design skill
- **D6** The model cannot see its output; a screenshot → critique → fix loop is required. [S][P]
- **D7** Lock tokens in a project file (DESIGN.md) so they do not drift between sessions. [S]

## E. Backend quality

- **E1** AI-era code shows more duplication, less refactoring and more error masking (catching errors without
  handling the cause). [V] GitClear reports (vendor; correlation only)
- **E2** Common AI anti-patterns: excessive comments, refactoring avoidance, duplicated bug patterns. [S/V] Ox
  Security via secondary source
- **E3** Contract first (types/schema) before parallel work; run the real code path in tests, not a stand-in.
  [S]
- **E4** OWASP 2025 adds A10 Mishandling of Exceptional Conditions (improper error handling, failing open). [P]

## F. Security

- **F1** OWASP Top 10:2025: A01 Broken Access Control (now incl. SSRF), A02 Security Misconfiguration,
  A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design,
  A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging & Alerting
  Failures, A10 Mishandling of Exceptional Conditions. [P] owasp.org/Top10/2025
- **F2** Without security-specific prompting a large share of generated code has an OWASP-class flaw (reported
  ~44% of tasks). [V/S] Veracode via secondary; numbers unverified
- **F3** Hallucinated packages: ~20% of recommended packages did not exist across 16 models; names repeat, so
  attackers register them (slopsquatting). Agents install without the human glance. [P/S] USENIX Security 2025
  study via CSA notes
- **F4** Secret leaks rise with AI-assisted commits. [S] GitGuardian 2026 via secondary; figure unverified
- **F5** Lethal trifecta: private data + untrusted content + external communication = exfiltration risk. Break
  at least one leg (read-only tools, no secrets in sessions that read untrusted content, network allowlist).
  [S] Simon Willison; Meta "Rule of Two"
- **F6** Deny rules hold in every mode; they match tool calls, not intent (a script can still read `.env`);
  sandbox for real isolation. [P] best-practices
- **F7** Semgrep offers an MCP server (Code, Supply Chain, Secrets), needs local install + account; remote
  server experimental. [P] semgrep.dev/docs/mcp

## G. Future-proofing

- **G1** AGENTS.md is now an open standard under the Linux Foundation's Agentic AI Foundation, read by Codex,
  Cursor, Gemini CLI, Copilot, Jules and others. Keep tool-neutral rules there; CLAUDE.md imports it. [P] Linux
  Foundation / OpenAI announcements
- **G2** Decisions not visible in code belong in writing (ADRs, CLAUDE.md). [P] A4
- **G3** Prefer refactoring and reuse over copy-paste generation; delivery stability drops as AI use rises
  without discipline. [V/S] GitClear, DORA 2024

## H. Topics the owner did not list (added)

- **H1** Accessibility (WCAG 2.2 AA): focus visible, contrast, keyboard, reduced motion, screen reader labels.
  [P] frontend-design quality floor
- **H2** Privacy and data protection (KVKK/GDPR): data minimization, retention, consent, export/delete.
- **H3** Performance budgets and observability (structured logs, request ids, metrics, alerts — OWASP A09).
- **H4** Cost and token discipline: model and effort per task; caps on unattended runs. [P] A12
- **H5** Release discipline: CI gates, protected main, human approval for deploys. [P] A12
- **H6** Licensing and dependency hygiene (license compatibility, lockfiles, pinned versions). [P] A03
- **H7** Internationalization: strings outside code, locale-aware formatting, long-word layouts.
- **H8** Skill evaluation itself: baseline vs with-skill scenarios (B4).

## Sources

- https://code.claude.com/docs/en/best-practices
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/plugins-reference · https://code.claude.com/docs/en/plugin-marketplaces
- https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- https://claude.com/blog/how-anthropic-teams-use-claude-code
- https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics
- https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- https://threadreaderapp.com/thread/2017742741636321619.html (Boris Cherny, team tips)
- https://varunsingh.net/til/claude/boris-chernys-tips-for-using-claude-code
- https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/
- https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/
- https://simonwillison.net/tags/lethal-trifecta/ · https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/
- https://owasp.org/Top10/2025/0x00_2025-Introduction/
- https://labs.cloudsecurityalliance.org/research/csa-research-note-slopsquatting-ai-supply-chain-20260419-csa/
- https://www.devclass.com/ai-ml/2025/02/20/ai-is-eroding-code-quality-states-new-in-depth-report/1626250
- https://leaddev.com/ai/code-maintainability-plummets-in-the-ai-coding-era
- https://semgrep.dev/docs/mcp
- https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation
- https://goonnguyen.substack.com/p/vb-07-claude-code-common-mistakes
- https://digitalarchitects.hr/insights/claude-code-cheat-sheet/
- https://www.builder.io/blog/playwright-mcp-server-claude-code
