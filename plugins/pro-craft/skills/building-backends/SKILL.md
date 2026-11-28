---
name: building-backends
description: Standards for solid server-side and data code - contracts first, clear boundaries, typed errors that fail closed, safe migrations, red/green tests on the real code path, observability and performance. Use when designing or changing an API, service, database schema, background job, data layer or integration, or when reviewing backend code for maintainability and AI-generated anti-patterns.
---

# Building backends

AI-assisted code tends to drift toward duplication, error masking and speculative layers. These rules keep
the backend boring, correct and easy to change.

## 1. Contract first

- Before implementation, write the contract: request/response types, the error model and status codes, and
  the schema (OpenAPI, GraphQL SDL, Zod/Pydantic models, protocol types). Parallel work binds to it.
- Version public contracts; additive changes only within a version. Breaking change = new version plus a
  migration path.
- Every write endpoint that a client may retry takes an idempotency key or is naturally idempotent.

## 2. Boundaries

- Validate and normalize input at the edge (handler/DTO). Inside, types are trusted.
- Business rules live in one place (domain/service layer), not in handlers, views or SQL scattered around.
- IO (database, HTTP, queues, files, clock, randomness) sits behind small adapters so rules are testable
  without the network. Inject the clock and IDs where time or uniqueness matters.
- One definition per rule. Before writing a helper, search for an existing one and reuse it.

## 3. Errors

- Typed, named errors for expected failures (`OrderNotFound`, `InsufficientStock`); map them to status codes
  in one place.
- Never swallow an error: no empty `catch`, no `catch` that only logs and continues as if nothing happened,
  no default value that hides a failure. Handle it, convert it, or let it propagate.
- Fail closed: if an authorization, validation or integrity check errors, deny.
- External calls have timeouts, bounded retries with backoff for idempotent operations, and a clear failure
  result. No retry loops on non-idempotent writes.
- Messages to users are safe and actionable; details (stack, query, ids) go to logs only.

## 4. Data

- Schema changes are migrations in version control, applied forward in every environment the same way.
  Destructive steps (drop, rename, type change) go in two phases: expand (add, backfill, dual-write), then
  contract after the code no longer uses the old shape.
- Constraints in the database (NOT NULL, foreign keys, unique, check) back up the application rules.
- Transactions around multi-step writes; know the isolation level you rely on.
- Indexes for the queries you actually run; check list endpoints for N+1 queries; paginate every list.
- Money as integer minor units or decimal, never float. Times stored in UTC with the zone kept where it
  matters to the user.

## 5. Tests

- Red/green: write the failing test, see it fail for the right reason, then implement.
- Test behaviour through the public interface, on the real code path. Use a real database in a container or an
  in-memory equivalent of the same engine for data tests; mock only the true outside world.
- Cover: empty input, boundaries, duplicates/retries, concurrent updates, time zones and DST, permission
  denied, and the failure of each external dependency.
- A test that never failed proves nothing. Never edit a test only to make it pass.

## 6. Observability

- Structured logs (JSON or key=value) with a request/correlation id carried across services and jobs.
- Log security-relevant events (sign-in, permission change, failed authorization, data export) so they can
  alert. Never log secrets, tokens, passwords or unnecessary personal data.
- Metrics for rate, errors and latency per endpoint and job; one alert that a person will see.

## 7. Performance

- Set a budget for the hot paths (for example p95 < 300 ms) and measure before optimizing.
- Bound everything: request size, page size, query time, queue length, concurrency.
- Cache only with a clear invalidation rule.

## 8. AI-era anti-patterns to remove in review

- New abstraction layers, factories or config options with one caller and no requirement.
- Copy-pasted blocks that differ slightly instead of one shared function.
- `try/catch` around everything with a log line and no handling.
- Comments that restate the code; commented-out code; TODOs without an owner.
- Hand-rolled crypto, auth, date math or parsing where the platform has a vetted library.
- Library APIs written from memory: check current docs (Context7 MCP or the official site) for the version in
  the lockfile.

Security rules for backends are in `securing-code`; run its checklist on every endpoint change.
