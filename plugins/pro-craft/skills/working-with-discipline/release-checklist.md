# Release checklist

Run before a release, a demo to real users, or merging a large feature. Mark each item done, not applicable
(with a reason), or open.

## Correctness
- [ ] Every acceptance criterion has evidence (test output, screenshot, recorded request).
- [ ] The main user flows were exercised end to end in the real app, not only through unit tests.
- [ ] Empty, loading, error, slow-network and very-long-content states behave.

## Security (details: `securing-code`)
- [ ] Every endpoint and screen checks authorization server-side, including object ownership.
- [ ] No secrets in the repo, logs, client bundles or error messages. `.env*` is gitignored.
- [ ] New dependencies were verified to exist, are maintained, pinned in a lockfile, and license-compatible.
- [ ] Inputs are validated at the boundary; queries are parameterized; output is encoded for its context.
- [ ] Failures fail closed (deny on error), and error responses leak no internals.

## Accessibility
- [ ] Keyboard (web) or VoiceOver/TalkBack (native) can complete every main flow.
- [ ] Visible focus, text contrast ≥ 4.5:1, touch targets ≥ 44 pt / 24 CSS px minimum.
- [ ] Text scales (browser zoom 200%, Dynamic Type large sizes) without clipping.
- [ ] Reduced motion is respected.

## Internationalization
- [ ] No user-visible strings in code; all in the string catalog / message files.
- [ ] Dates, numbers, currency and plurals use locale-aware formatting.
- [ ] Layouts survive long words (German, Turkish) and right-to-left if supported.

## Privacy (KVKK / GDPR)
- [ ] Only data the feature needs is collected; each field has a purpose.
- [ ] Retention is defined; users can export and delete their data where the law requires.
- [ ] Personal data is not sent to third parties (analytics, logs, AI APIs) without a basis and disclosure.

## Performance
- [ ] A budget exists for the main screen or endpoint (for example LCP < 2.5 s, p95 < 300 ms) and is measured.
- [ ] No N+1 queries on list endpoints; indexes exist for the queries used.
- [ ] Images and bundles are sized for their use.

## Operations
- [ ] Structured logs with a request or correlation id; no personal data or secrets in logs.
- [ ] Security-relevant events (login, permission change, failed auth) are logged and can alert.
- [ ] Health check, metrics for errors and latency, and an alert someone will actually see.
- [ ] Database migrations are reversible or have a tested roll-forward plan; backups are verified by restore.

## Delivery
- [ ] CI runs format, lint, type check, tests and a dependency/secret scan on every PR.
- [ ] Main is protected; deploys need a human approval.
- [ ] Changelog / release notes written; version bumped where the project versions releases.
- [ ] Rollback path is known.
