---
name: delegating-work
description: Writes self-contained briefs for other agents (subagents, Codex, Gemini/Antigravity, a second Claude session) and accepts their work by evidence. Use when splitting work across agents, writing a task brief, running agents in parallel, or reviewing a delegated agent's report. Includes ready-to-paste quality blocks for UI, backend and security, because external agents never see your skills or memory.
---

# Delegating work

The receiving agent sees only the brief and the repository. Quality rules that live in your skills, memory
or conversation do not reach it unless they are written into the brief or into the repo's `AGENTS.md`.

## When not to delegate

If writing the brief takes longer than doing the work (one file, a clear small fix), do it yourself and verify
it. Hand-offs cost context gathering, waiting and review.

## Brief template

```markdown
# NNN: <task name>

## Goal
One or two sentences: what and why.

## Context
- Read first (at most 3 files): <paths>. Project rules: AGENTS.md.
- Contract to use (do not change): <types / schema / API, with signatures>.
- Decision records: <ADR paths>.

## Steps
1. <concrete step with file path>

## Files you own / do not touch
- Own: <paths>
- Do not touch: <paths>. No git state changes unless stated.

## Acceptance criteria
- [ ] <checkable statement>
- [ ] Checks green: <exact commands>

## Quality blocks
<paste the blocks from quality-blocks.md that apply>

## Report
Write <report path>: changed files, decisions with reasons, open issues, and PASS / FAIL / NOT VERIFIED with
evidence for every acceptance criterion.
```

Briefs for weaker or faster models need more detail (signatures, example input/output, edge cases). Briefs
for stronger models can be firm on goal and constraints and loose on steps.

## Parallel work

- Only genuinely independent tasks run in parallel, each with its own files (and worktree when writing code).
- At most 2-3 concurrent writers. Fix shared contracts in one task before the parallel ones start.
- Check each worker's log or exit for quota and rate-limit errors; some tools exit successfully on them.

## Acceptance

1. Read the diff, not only the report.
2. Run the acceptance commands yourself.
3. For UI work, open the screenshots and critique them (`designing-interfaces/critique-rubric.md`); green unit
   tests do not accept UI.
4. For security-relevant changes, run the `security-reviewer` agent.
5. Missing or failing items → a short fix brief that quotes the exact failure. A task that fails twice moves to
   a stronger model or back to you.
