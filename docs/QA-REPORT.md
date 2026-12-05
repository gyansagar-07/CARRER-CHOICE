# CareerChoice product review & QA report

**Date:** 2026-12-05  
**Canonical frontend:** careerchoice.html  
**Final tested code:** 67a7c7336c0eb6bd30c2f2652b629b6a10940088  
**Automated tests:** 12 passed, 0 failed  
**JavaScript syntax:** passed  
**GitHub Pages deployment:** successful

- [Final quality-check run](https://github.com/gyansagar-07/CARRER-CHOICE/actions/runs/47509850144)
- [Final deployment run](https://github.com/gyansagar-07/CARRER-CHOICE/actions/runs/47509850189)
- [Open the live preview](https://gyansagar-07.github.io/CARRER-CHOICE/careerchoice.html)

## Product structure implemented

### Main navigation
The duplicate top-level "Explore & Match" and "My Workspace" switches have been removed. The sidebar and mobile navigation now have four primary destinations:

1. **Home** — animated career graph, recent discoveries, and pending application decisions.
2. **Discover jobs** — a dedicated search page with role, work-mode and match-threshold controls.
3. **Applications** — version-specific approval/rejection workflow plus application progress and status counts.
4. **Settings** — candidate details, contact information, education, profile URL, work eligibility, availability, expected compensation, application summary, email-alert preference, safety and connector status.

**Advanced tools** contains only:
- **Resume builder** — paste a resume or load a local .txt file, enter a target role and job description, and see possible missing keywords.
- **Optional portfolio** — build/edit a private portfolio draft or import a .txt file and preview it.

The root index.html now redirects to the canonical app. The previous workspace is retained as legacy.html.

## Automated coverage

The final GitHub Actions run passed all 12 tests. Coverage includes:

- Root redirect to the canonical app and preservation of the legacy preview.
- Initial Home state and removal of the duplicate top-level mode switch.
- Discover opening its own page rather than reopening Home.
- Primary and Advanced tools navigation on desktop and mobile.
- Resume/job-description keyword comparison and truthful disclosure that it is not semantic AI.
- Optional portfolio editing, local save and preview.
- Candidate contact/application settings and email-alert opt-in saved locally.
- Application approval gate, draft-version invalidation after edits and simulated submission receipt.
- Application status changes, including rejection counts.
- API starter endpoints and HTML/navigation contracts.
- JavaScript syntax validation.

During testing, browser automation exposed several real defects and they were fixed:
- Navigation and settings handlers used single-element selectors where collections were required.
- The default active view was the Discovery overview rather than Home.
- Mobile users could not reach the advanced tools.
- An invisible toast overlay intercepted taps on mobile even after its message faded; it now ignores pointer events.
- Application status changes were handled on click rather than the select's change event.
- Pipeline counts now include approved, applied and rejected states.

## Warnings

The final test run passed with two dependency deprecation warnings:
- An OpenTelemetry logging import used by the installed FastAPI dependency stack is deprecated.
- Starlette warns that its TestClient integration with the installed httpx package is deprecated.

These warnings did not fail the tests. GitHub Actions also emits a Node.js punycode deprecation warning during cleanup.

## Honest current limitations

This is still a **static frontend prototype**, not a live job-application service.

- Job results are sample roles. LinkedIn, Naukri, Wellfound and company career sources are displayed as planned integrations, not active connections.
- The keyword-gap tool is a simple local text comparison. It is not AI resume analysis, semantic matching or an automatic resume rewrite.
- Resume and portfolio imports currently read .txt files only. PDF/DOCX parsing requires the private upload/parser service.
- Profile, portfolio and tracker data are stored in this browser's local storage. Email, phone and resume content should not be entered on a shared device.
- The email-alert setting is a saved preference only; no email is sent.
- Authentication/Google sign-in is not configured.
- Application approval and rejection are local prototype states. No employer is contacted, no email is sent and no application is submitted.
- The optional portfolio is private in this preview. It has no public URL or employer-sharing controls.
- The FastAPI service exposes starter/health endpoints only; PostgreSQL, secure file storage, background jobs and production authentication are not connected.

## First-time-user review

**What is clearer now:** one homepage, one destination per main task, and only two advanced tools. Discovery no longer duplicates the homepage. Applications combines the review gate with a visible progress tracker. The home graph makes the career journey the central visual element.

**What still needs work:** the graph currently uses an illustrative path until the user enters verified milestones; it is not yet generated from a full structured profile. Job discovery is not live, and application submission is not connected. The prototype should not be marketed as automated applying until the authorized source integrations, server-side consent and delivery workflow exist.

## Recommended next build order

1. Create the structured candidate profile and persist career milestones securely.
2. Add secure account authentication and private profile/resume storage.
3. Build PDF/DOCX parsing with candidate verification of extracted facts.
4. Connect permitted job feeds/partner APIs and outbound employer job links; retain source, freshness, eligibility and match explanations.
5. Build a real per-application approval queue with immutable version snapshots, audit logs and post-approval employer submission.
6. Add email notifications only after consent, authentication and server-side delivery are implemented.
7. Make the optional portfolio shareable through a user-controlled public/private link.
