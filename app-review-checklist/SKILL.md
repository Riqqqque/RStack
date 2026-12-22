---
name: app-review-checklist
description: Apply Rique's 50-point checklist when planning, designing, building, changing, auditing, testing, or reviewing his apps, websites, APIs, and services. Includes security checks, UI redesigns, and release readiness.
---

# App design and review checklist

Use all 50 checks at the start of the task to shape decisions and again before finishing to catch gaps. Respect the requested scope. Use the project's existing review and release instructions alongside this checklist.

## How to apply it

- Identify the app, platforms, affected flows, data, roles, trust boundaries and deployment model. For a feature change, include the boundaries it touches. Consider local storage, OS permissions, IPC, embedded web content, update channels and cloud integrations where present.
- Track one status for every numbered item. **Verified** needs evidence for the stated scope. **Gap** needs an observed issue or missing requirement. **Planned** needs a design decision and acceptance check. **Unverified** covers unknowns or work outside the requested scope, with a reason. **N/A** needs a concrete reason the capability or risk is absent. An external provider still needs its integration checked.
- For designs and prototypes, translate applicable items into architecture, user flows, failure states, and testable acceptance criteria. Keep future decisions distinct from implemented behavior. Avoid adding features solely to satisfy a row.
- For implementation, use the checks to guide changes and focused tests. Verify the affected paths and their failure cases. For review-only requests, inspect and report without modifying the app. Use permitted local checks, synthetic data and test environments. The checklist grants no permission for live transactions, disruptive tests, production changes, or publication.
- For full app reviews, account for all 50 in the response or a linked local report. Lead with prioritized findings and impact. Include evidence, locations, recommended fixes, checks run, results and remaining uncertainty. Summarize status totals that add to 50 and group related items by number where useful. For narrower requests, keep the complete working checklist and report the relevant findings and gaps concisely. Never claim a full audit from a scoped check.

## Checklist

### Identity and access

01. **HTTPS configuration** — Check transport, certificate validation, redirects and secure handling of mixed content for every network entry point.
02. **Authentication** — Trace sign-in, recovery, identity verification, reauthentication for sensitive actions and failure handling.
03. **Password hashing** — Identify who stores credentials. For local passwords, verify a maintained adaptive password hash, per-password salts, cost settings and upgrade path.
04. **Session management** — Check token storage, cookie flags where used, rotation, expiration, logout and revocation.
05. **Authorization** — Enforce access on the trusted side for each operation, object and tenant. Include ownership changes and denied actions.
06. **Role-based access control** — Map roles to permissions, check defaults and verify privilege changes take effect.

### Inputs, APIs and secrets

07. **Input validation** — Validate type, size, range, structure, files and paths at every trust boundary.
08. **Form validation** — Check required and dependent fields, accessible feedback, preservation of valid entries and duplicate submissions.
09. **SQL injection protection** — Verify parameter binding and allowlists for dynamic identifiers across queries and migrations.
10. **XSS protection** — Review context-aware output encoding, rich content sanitization and unsafe rendering paths, including webviews.
11. **CSRF protection** — Check state changes that rely on automatically sent credentials for appropriate anti-forgery controls.
12. **API security** — Review endpoint exposure, credentials, request and response schemas, sensitive fields, size limits and repeat requests.
13. **CORS configuration** — Compare allowed origins, credentials, methods, headers and preflight behavior with intended browser clients.
14. **Rate limiting** — Check limits for authentication, expensive operations and abuse-prone actions, including user feedback and recovery.
15. **Secret management** — Verify credential storage, minimum scope, rotation and redaction. Keep secrets out of clients, repositories, artifacts and logs.
16. **Environment variables** — Check required names, safe defaults, environment separation, startup validation and client exposure without reading secret values.
17. **Dependency scanning** — Inspect resolved direct and transitive versions, lockfiles, available audit results and remediation. Record scan coverage and failures.

### Data and transactions

18. **Database permissions** — Separate runtime, administrative, migration and backup access. Check tenant boundaries and least privilege.
19. **Data encryption** — Identify sensitive data and verify protection in transit, at rest and in backups, including key access and recovery.
20. **Database indexing** — Match indexes to high-use queries and verify plans, realistic data sizes and write costs.
21. **Database backups** — Check scope, cadence, retention, isolation, encryption and evidence of a successful restore.
22. **Webhook security** — Verify provider authenticity, signed payload handling, freshness, duplicate delivery, retries and safe failure.
23. **Payment verification** — Confirm trusted provider state, order, amount, currency and account before fulfillment. Check idempotency, refunds and reversals.

### Reliability and testing

24. **Error handling** — Trace timeouts, cancellation, partial failure, safe retries, consistency and actionable recovery messages.
25. **Error logging** — Ensure useful context, correlation, redaction, access controls, retention and alerting.
26. **Uptime monitoring** — Check health signals, critical user journeys, dependency failures, alert ownership and response.
27. **Performance monitoring** — Define relevant latency, frame time, memory, resource and error signals. Check thresholds and regression visibility.
28. **Security testing** — Map controls to permitted defensive tests, including denied access, invalid inputs and safe failures.
29. **Unit testing** — Cover core rules, boundaries, invalid states and regressions.
30. **Integration testing** — Verify real component contracts, persistence, migrations and external service failure behavior in isolation.
31. **End-to-end testing** — Exercise critical journeys and recovery paths on supported platforms, including packaged builds when relevant.
32. **Load testing** — Define representative concurrency, duration, success thresholds and stop conditions. Distinguish planned, simulated and measured results.

### Delivery, recovery and user rights

33. **CI/CD pipeline** — Check repeatable builds, required tests, permissions, artifact integrity, approval boundaries and deployment verification.
34. **Staging environment** — Compare configuration and migrations with production while separating data, credentials and side effects.
35. **Rollback strategy** — Identify the previous build, rollback trigger, data compatibility and verification steps after rollback.
36. **Disaster recovery** — Define acceptable downtime and data loss, restore order, ownership and recovery drill evidence.
37. **Privacy policy** — Compare actual collection, sharing, retention and user controls with disclosures. Flag unresolved legal questions.
38. **Terms of service** — Compare terms, availability, acceptance and versioning with the product and billing flows. Flag gaps for qualified review.
39. **Account deletion** — Trace identity confirmation, deletion scope, linked services, sessions, backups, retention exceptions and user confirmation.

### Performance and experience

40. **Caching** — Check freshness, invalidation, user isolation, storage limits and offline behavior.
41. **Pagination** — Bound large results and verify stable ordering, changing data, duplicates and last-page behavior.
42. **Lazy loading** — Defer noncritical work and verify first use, cancellation, failure and navigation.
43. **Image optimization** — Check dimensions, formats, compression, responsive delivery, decoding cost and visual quality.
44. **Code optimization** — Locate costly paths with evidence and verify correctness and representative before-and-after results for speed claims.
45. **Loading states** — Cover startup, background operations, slow responses, progress, cancellation and repeated actions.
46. **Empty states** — Distinguish first use, no matches, missing access, offline and errors. Offer an appropriate next action.
47. **Mobile responsiveness** — Exercise small viewports, rotation, touch targets, on-screen keyboards, zoom and overflow where supported.
48. **Cross-browser compatibility** — Verify supported browsers, engines and embedded webviews. Record which were actually exercised.
49. **Accessibility** — Check keyboard navigation, focus, semantic names, screen readers, contrast, scaling, reduced motion and error announcements.
50. **SEO optimization** — For public pages check crawlability, titles, metadata, canonical URLs, discoverability and index controls. Protect private content through access controls.
