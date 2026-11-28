---
name: working-with-discipline
description: Core working loop for any non-trivial software task - understand, spec, plan, small verified steps, evidence, commit, lesson. Use when starting a feature, bug fix, refactor or multi-file change, when a task keeps failing or drifting, when planning parallel or unattended agent work, or before calling work done. Also covers context hygiene, subagent use and the pre-release checklist.
---

# Working with discipline

Quality comes from the loop, not from effort words. Most bad agent output has one of four causes:
missing context, "done" without a check, a rule silently skipped, or a task that costs far more than it should.
Each step below removes one of them.

## The loop

Copy this checklist into your task list for any task larger than a one-line fix.

```
- [ ] 1. Understand: read the code paths involved; state the goal and what "done" means in one sentence each
- [ ] 2. Spec (features): write or update SPEC.md / the brief with acceptance criteria a check can prove
- [ ] 3. Plan: smallest sequence of steps; name the files; note the contract that must stay stable
- [ ] 4. Build one step at a time; after each step run its check (test, build, lint, screenshot)
- [ ] 5. Evidence: show the command and its output, or the screenshot, for every acceptance criterion
- [ ] 6. Review: re-read the diff as a reviewer; cut what the task did not need
- [ ] 7. Commit: one logical change per commit, message says why
- [ ] 8. Lesson: if the user corrected you, write the rule where the next session will read it
```

### 1. Understand before writing

- Read the actual code paths, callers and tests before changing them. Do not infer behaviour from names.
- If the request is ambiguous on a point that changes the design, ask one precise question. Otherwise choose
  the conventional option and say so.
- State "done" as something checkable: "`POST /orders` returns 409 on a duplicate idempotency key, covered by
  a test", not "handle duplicates".

### 2. Spec for features

For anything beyond a small fix, interview the user (purpose, users, edge cases, trade-offs, non-goals),
then write `SPEC.md` (template: `../bootstrapping-projects/templates/SPEC.md`). Large features: build from
the spec in a fresh session so the build context is clean.

### 3. Plan

- Plan in steps that each end in a passing check. A step that cannot be checked is too vague.
- Fix shared contracts (types, schemas, API shapes) first and in one place before parallel work.
- Prefer the smallest change that meets the spec. Do not add configuration, layers or options the spec does
  not ask for. "Production-ready" means correct, tested and observable, not more abstraction.

### 4. Build in small verified steps

- Bug fix: write the failing test first, watch it fail for the right reason, then fix (red → green).
- Feature: test the real code path, not a stand-in. For UI, run the app and look at it
  (see `designing-interfaces`).
- Run formatter, linter, type checker and tests after each step, not only at the end.
- When a check fails, read the actual error. Fix the cause; never weaken or delete a test to make it pass,
  never catch-and-ignore an error to make it quiet.

### 5. Evidence, not claims

Report each acceptance criterion as PASS / FAIL / NOT VERIFIED with the command and the decisive output line,
or the screenshot path. "Tests pass" without output is not evidence. Say plainly what you did not verify.

### 6. Review your own diff

Read the full diff before reporting. Remove debug output, dead code, commented-out code, comments that restate
the code, duplicated logic you could have reused, and changes unrelated to the task. For a larger change, ask
a fresh reviewer (the `spec-reviewer` and `security-reviewer` agents) that has not seen the conversation.

### 7. Commit

Small commits, each one buildable. Message: imperative summary line, then why. Never commit secrets,
generated build output or the user's unrelated edits. Push or merge only as the user has authorized.

### 8. Turn corrections into rules

When the user corrects the same kind of mistake, add a one-line rule to the project's `AGENTS.md`/`CLAUDE.md`
(or the relevant skill). Keep those files short: only what cannot be learned by reading the code.

## Context hygiene

- One objective per session. Clear the context between unrelated tasks.
- After two failed corrections on the same problem, stop. Summarize what you learned, start clean and restate
  the task with that knowledge, instead of a third patch on top.
- Load material just in time: open the files you need, do not paste whole directories.
- Keep long-lived notes outside the context: `PROGRESS.md` for multi-session work (see `long-tasks.md`).

## Using subagents and parallel work

- Use subagents for wide searches, independent review and genuinely independent work. Do not use them to "get
  a better answer" on the main task; they start cold.
- Give each parallel worker its own files (and its own worktree when it writes code). At most 2-3 writers at
  once; more costs coordination, quota and machine resources.
- Read-only reviewers get read-only tools and a cheaper model.

## Unattended or long runs

Before leaving an agent alone: a written definition of done, a check it can run itself, a limited set of
files and tools, a turn or budget cap, and a human approval step before merge or deploy. Try the procedure on
three items before running it on all of them. Details: `long-tasks.md`.

## Before calling something releasable

Run `release-checklist.md`. It covers what is easy to forget: accessibility, i18n, privacy, performance,
observability, dependency and license hygiene, CI gates.
