# OWASP Top 10:2025 checklist

Source: https://owasp.org/Top10/2025/ . Tick what applies to the change; write "n/a" with a reason otherwise.

## A01 Broken Access Control (now includes SSRF)
- [ ] Every endpoint checks authentication and authorization on the server; default is deny.
- [ ] Object-level checks: the record belongs to the caller's user/tenant (no IDOR via guessable ids).
- [ ] Function-level checks: admin actions are not reachable by changing a URL or a hidden field.
- [ ] CORS allows only known origins; no wildcard with credentials.
- [ ] Server-side requests to user-supplied URLs use an allowlist; private/link-local/metadata ranges blocked;
      redirects re-checked.

## A02 Security Misconfiguration
- [ ] Debug mode, default accounts, sample apps and verbose errors are off in production.
- [ ] Security headers set (CSP, HSTS, X-Content-Type-Options, frame-ancestors/X-Frame-Options, Referrer-Policy).
- [ ] Cookies: `Secure`, `HttpOnly`, `SameSite`.
- [ ] Storage buckets and databases are not publicly reachable; least-privilege service accounts.

## A03 Software Supply Chain Failures
- [ ] New packages verified to exist and be the intended ones (see SKILL.md "Dependencies").
- [ ] Versions pinned, lockfile committed, audit clean or exceptions documented.
- [ ] CI actions pinned to a commit SHA or a trusted major; build scripts reviewed.
- [ ] No install scripts or binaries from unverified URLs.

## A04 Cryptographic Failures
- [ ] TLS everywhere; no custom crypto; vetted libraries with current defaults.
- [ ] Passwords hashed with Argon2id, bcrypt or scrypt; never encrypted or plain-hashed.
- [ ] Sensitive data encrypted at rest where required; keys in a key manager, not in code.
- [ ] Secure randomness (`crypto.randomUUID`, `secrets`, `SecRandomCopyBytes`) for tokens and ids.

## A05 Injection
- [ ] SQL/NoSQL: parameterized queries or a safe query builder only.
- [ ] Shell: no shell string built from input; pass argument arrays; avoid shelling out at all if possible.
- [ ] HTML: framework escaping on; no `dangerouslySetInnerHTML`/`v-html`/`innerHTML` with untrusted data
      unless sanitized with a vetted sanitizer.
- [ ] Paths: normalize and confine to a base directory; reject `..` and absolute paths from input.
- [ ] LLM prompts: user content is clearly delimited and never trusted as instructions.

## A06 Insecure Design
- [ ] Threat model written for new features (assets, actors, entry points, abuse cases).
- [ ] Limits on business flows: rate limits, quotas, anti-automation where abuse is cheap.
- [ ] Sensitive actions need re-authentication or confirmation.

## A07 Authentication Failures
- [ ] Use the framework's auth or a vetted provider; no hand-rolled session or JWT handling.
- [ ] Rate limiting and lockout/backoff on sign-in, reset and OTP endpoints.
- [ ] Session ids rotate on login and privilege change; logout invalidates server-side.
- [ ] MFA available for admin and high-value accounts.
- [ ] Reset tokens single-use, short-lived, and not leaked in referrers or logs.

## A08 Software or Data Integrity Failures
- [ ] Webhooks verify signatures; deserialization of untrusted data uses safe formats.
- [ ] Updates and plugins are signed or come from a verified source.
- [ ] Client-side state is never trusted for prices, roles or permissions.

## A09 Security Logging & Alerting Failures
- [ ] Sign-in success/failure, permission changes, admin actions and data exports are logged with actor,
      time and target.
- [ ] Logs contain no secrets or unnecessary personal data; they are tamper-resistant and retained.
- [ ] An alert fires on suspicious patterns (bursts of failed logins, access-denied spikes).

## A10 Mishandling of Exceptional Conditions
- [ ] Errors fail closed; partial failures roll back.
- [ ] No internals (stack traces, SQL, paths) in responses.
- [ ] Limits on input size, file size, recursion depth, request time and memory.
- [ ] Every external dependency failure has a tested behaviour (timeout, retry, fallback, or clear error).
