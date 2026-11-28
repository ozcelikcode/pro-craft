# Long and multi-session tasks

Agents lose memory between sessions. Two failures follow: trying to build everything at once and leaving
half-finished, undocumented work, or a later session seeing some progress and declaring the job done.

## Set up once

1. `features.json`: every end-to-end feature with `"passes": false`. JSON is harder to corrupt by accident than
   Markdown. Agents may only flip `passes`; they never delete or reword entries or tests.

   ```json
   [
     { "id": "auth-login", "description": "User signs in with email + password and lands on the dashboard", "passes": false },
     { "id": "orders-create", "description": "User creates an order; duplicate submit does not create a second one", "passes": false }
   ]
   ```

2. `PROGRESS.md`: a dated log, newest first: what was done, what was verified and how, what is next, open
   problems.
3. `scripts/dev.sh` (or the project's equivalent): one command that starts everything needed to test.
4. An initial commit, so every later state can be compared and reverted.

## Every session

1. Start: read `PROGRESS.md`, `git log --oneline -20` and `features.json`; run the dev script; do a quick
   end-to-end smoke test before new work, to catch what the last session broke.
2. Pick the single highest-priority feature that does not pass. Work on one feature at a time.
3. Mark it passing only after verifying it end to end as a user would (browser, simulator, real request),
   not only with unit tests.
4. End: leave the tree clean and buildable, commit with a descriptive message, update `PROGRESS.md`.

## Batch work (same change across many files)

1. Write the procedure and the per-item check.
2. Run it on three items. Inspect the results by hand.
3. Fix the procedure, then run the rest with a turn/budget cap per item and a report of OK/FAIL per item.
