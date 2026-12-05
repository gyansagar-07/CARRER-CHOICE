# CareerChoice QA report

**Date:** 2026-12-05  
**Tested source:** frontend commit `6605c148c4fcb6358de623a78e34776737a54e8e` with the automated test suite committed through `868e455ae22c9b70171c513838c144d25f38a0e8`.

## Result

- **11 automated tests passed**
- **0 test failures in the final run**
- JavaScript syntax check passed
- GitHub Pages deployment completed successfully
- Browser coverage ran in Chromium against a local static server

CI run: https://github.com/gyansagar-07/CARRER-CHOICE/actions/runs/47495409473  
Pages deployment: https://github.com/gyansagar-07/CARRER-CHOICE/actions/runs/47495237718

## Coverage

### Browser workflows
- Legacy workspace: add a personal opportunity, view it in Applications, reload, and confirm browser-local persistence.
- New workspace: open every primary and advanced destination.
- Job discovery: search sample roles and add a role to the workspace.
- Approval safety: submission simulation starts locked; explicit approval unlocks the current draft; editing revokes approval; a later simulation receipt clearly states that no employer was contacted.
- No-match behavior: an unrelated target role returns an empty-state message instead of unrelated sample listings.
- Mobile: open Advanced tools, access the tracker, add an opportunity, and switch settings tabs.

### HTML contracts
- Both frontend pages have unique IDs, language metadata, viewport metadata, and descriptions.
- Navigation targets resolve to existing page sections.

### API starter
- Root service endpoint
- Health endpoint
- OpenAPI document endpoint

## Issues found and fixed during testing

1. Workspace navigation used a single-element selector where a collection was required; page switching failed. Fixed and covered by destination smoke tests.
2. Settings tabs had the same single-element/collection selector mistake; only the first tab was wired. Fixed and covered by browser tests.
3. Advanced tools were not directly reachable from mobile navigation. Added an expandable mobile drawer.
4. A resume search with no match fell back to showing every sample job. It now shows an empty state.
5. Provider selection implied live sources even though connectors are offline. The selector is now disabled and labelled accordingly.
6. The resume test did not parse resume text or compute a personalized score. The screen now explicitly discloses that limitation.

## Warnings

The final test run passed with two dependency deprecation warnings:
- An OpenTelemetry logging import used by the installed FastAPI dependency stack is deprecated.
- Starlette warns that its TestClient integration with the installed `httpx` package is deprecated.

These did not fail the test run. The workflow also emits a Node.js `punycode` deprecation warning during action cleanup.

## Not production-tested / not implemented

The current GitHub Pages frontend remains a static preview. The following are not connected and therefore were not represented as passing end-to-end tests:

- User registration, secure login, Google OAuth, and account recovery
- Persistent PostgreSQL-backed user/profile/application data
- Secure resume upload, malware scanning, parsing, and deletion
- Live AI resume analysis, matching, coaching, and application drafting
- Authorized job-provider APIs or feeds
- Real employer application submission or submission receipts
- Email, browser push, WhatsApp, and payment integrations
- Cross-device synchronization and production security controls

The FastAPI service currently exposes starter and health endpoints only. The PostgreSQL Compose service is a local development scaffold, not a connected production data layer.

## First-time-user review

**What works well:** the five main destinations are easier to understand than a long sidebar; advanced tools are grouped separately; the mobile drawer makes those tools discoverable; and the approval/version gate communicates candidate control.

**What still feels incomplete:** the repository has two frontend entry points (`index.html` and `careerchoice.html`), so first-time visitors can land in the older workspace before opening the newer experience. There is no real sign-up/onboarding, no resume upload/analysis, and no live job feed. Several features are previews or local-only workflows.

## Recommended next implementation order

1. Make one canonical entry point and a guided first-run profile setup.
2. Add authentication and server-side profile persistence.
3. Implement private resume upload, parsing, and user verification of extracted facts.
4. Connect authorized job feeds and evidence-based matching with source, freshness, and eligibility explanations.
5. Build the real application review/submission integration with version-bound consent and audit history.
6. Add notification preferences and delivery only after the core data and account model are secure.
