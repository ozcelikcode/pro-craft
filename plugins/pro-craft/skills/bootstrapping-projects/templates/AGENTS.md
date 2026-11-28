# <Project>: rules for every agent

<One sentence: what this is and who uses it.>

## Commands

```bash
<install command>
<dev server command>
<format command>
<lint command>
<type check command>
<test command>            # single file: <command for one test file>
<build command>
```

A change is done only when format, lint, type check and tests pass.

## Rules not visible in the code

- <Decision or convention that the code does not make obvious, e.g. "money is stored as integer cents">
- <Misleading pattern to avoid, e.g. "legacy/ is frozen; new code goes in src/">
- Business rules live in <layer/path>; views and handlers call it.
- Every user-visible string goes in <i18n location>; languages: <list>.

## Quality bar

- Follow DESIGN.md for every UI change; screenshot and critique the running app before reporting.
- Contracts in <path> change only with an explicit task.
- Bug fix = failing test first. Never weaken a test to make it pass.
- No secrets in code, tests, logs or docs. New dependencies: verify they exist, pin them, justify them.

## Boundaries

- Do not modify: <paths>.
- Do not change git state (commit, branch, push) unless the task says so.
- Ask before: schema migrations on shared data, deleting files, adding a dependency.

## Report

For each acceptance criterion: PASS / FAIL / NOT VERIFIED with the evidence.
