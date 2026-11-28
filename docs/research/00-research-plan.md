# Research plan (written before research)

Date: 2026-11-28

## Goal

Build a reusable Claude Code skill set (distributed as a plugin, so it can also ship MCP servers, agents and
hooks) that makes Claude produce work that is disciplined, organized, professional, well designed, with a solid
backend, future-proof and security-focused. Findings must come from Anthropic's own guidance and from people
who ship real projects with AI agents, not from generic advice.

## Questions

| # | Area | Questions | Primary sources |
|---|---|---|---|
| A | Anthropic working style | How do Anthropic engineers use Claude Code? Explore → plan → code → commit, TDD, context management, subagents, CLAUDE.md content, verification. | anthropic.com/engineering (Claude Code best practices, context engineering, building effective agents, writing tools for agents), "How Anthropic teams use Claude Code", Claude Code docs |
| B | Skill and plugin authoring | How should a skill be written (description, progressive disclosure, size, references)? How does a plugin bundle skills, agents, hooks and MCP servers? Marketplace format. | Claude docs: agent skills best practices, plugins reference, marketplaces, hooks, subagents, MCP |
| C | Practitioner secrets | What do heavy users on X, Reddit and HN say works and fails? (Boris Cherny, Simon Willison, Karpathy, r/ClaudeAI, HN threads) | Posts, blogs, threads |
| D | Design quality | Why AI UI looks generic, how to give direction, design tokens, typography, accessibility, visual verification loop. | Anthropic frontend aesthetics cookbook, frontend-design skill, practitioner posts, WCAG 2.2 |
| E | Backend quality | Architecture boundaries, contracts first, error handling, data and migrations, testing strategy, observability, performance. | Practitioner guides, 12-factor, Google SRE, OpenAPI |
| F | Security | OWASP Top 10 (2025), OWASP LLM Top 10, agent-specific risks (prompt injection, secret leaks, slopsquatting / hallucinated packages, supply chain), secure defaults, threat modeling. | OWASP, Anthropic security docs, research on AI-generated code vulnerabilities |
| G | Future-proofing | ADRs, versioning, dependency policy, maintainability, docs that agents and humans both read (AGENTS.md). | ADR literature, AGENTS.md spec, practitioner posts |
| H | Missed topics | Anything the owner did not list: accessibility, i18n, privacy/KVKK/GDPR, performance budgets, cost, CI/release, licensing, git hygiene, evaluation of the skills themselves. | Same sources |

## Method

1. Run searches per area (extended mode for practitioner and niche topics).
2. Fetch and read the key primary pages instead of trusting search summaries.
3. Record each finding in `01-findings.md` with its source link, and mark vendor/promotional sources.
4. Write `02-synthesis-plan.md`: which finding goes into which skill, agent, hook or MCP entry, and what is
   dropped and why.
5. Build the plugin, validate its structure, commit and push.

## Done when

- Every rule in the skills traces to at least one finding.
- The plugin installs with `/plugin marketplace add` + `/plugin install`.
- Skill descriptions trigger on the right requests; bodies stay short with details in reference files.
