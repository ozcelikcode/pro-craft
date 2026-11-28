---
name: bootstrapping-projects
description: Sets up a repository so every agent works to the same standard - creates AGENTS.md, CLAUDE.md, DESIGN.md, SPEC.md, docs/adr with a first ADR, and .claude/settings.json deny rules for secrets. Run it on a new project or an existing one that lacks these files.
disable-model-invocation: true
argument-hint: "[project description]"
---

# Bootstrapping a project

Creates the files that carry the project's standards. Never overwrite an existing file: read it, then propose
additions and show them to the user before writing.

## Steps

1. Look at the repo: language, framework, package manager, test/lint/build commands that actually exist
   (check `package.json` scripts, `Makefile`, `pyproject.toml`, Xcode schemes, CI config). Run each command
   once to confirm it works; note the ones that fail.
2. Ask the user only what the repo cannot tell you: product purpose and audience, design direction (or
   permission to propose two), data sensitivity, deployment target.
3. Create from `templates/`, filling every `<…>` with real values and deleting sections that do not apply:
   - `AGENTS.md` (tool-neutral rules) and `CLAUDE.md` (`@AGENTS.md` plus Claude-specific notes)
   - `DESIGN.md` for anything with a UI
   - `docs/adr/0001-<first-decision>.md` for the stack choice
   - `SPEC.md` only if a feature is being started now
   - `.claude/settings.json` with the deny rules from `templates/settings.json` (merge if the file exists)
4. Make sure `.gitignore` covers `.env*` (except `.env.example`), build output, and local agent settings
   (`.claude/settings.local.json`, `CLAUDE.local.md`).
5. Show the user the created files and the commands that failed in step 1. Commit only if they ask.

Keep AGENTS.md and CLAUDE.md short: commands, rules that are not visible in code, boundaries. No architecture
tour; agents read the code.
