# CareerChoice

**Your next move, made clearer.** CareerChoice is an AI-assisted career discovery and application workspace designed to help candidates find relevant opportunities, prepare stronger applications, and remain in control of every submission.

> The current repository contains a dashboard-first interactive frontend. Discovery can extract text from PDF, DOCX and TXT resumes locally in the browser and lets users review extracted details and save job preferences. Resume text stays in browser local storage in this preview. Live job search, server-side AI, account sync, notification delivery and employer submission are not connected.

## Current frontend

The dashboard-first command centre is the default screen after opening CareerChoice. It brings the verified Career Journey graph, current employment context, tracked opportunity counts, pending review, application progress, recent discoveries and recent activity into one home screen. The main navigation has five destinations: Home, Discovery, Applications, My Career, and Settings & Profile. The career graph supports selecting milestones and playing, pausing, resetting and changing playback speed. Dashboard metrics are derived from the candidate's locally entered data; empty states are shown instead of invented career history or outcomes.

The root `index.html` is a responsive, dependency-free frontend. `app.js` adds a browser-local opportunity workspace. Current functionality includes:
- Career dashboard and opportunity overview
- Resume-first Discovery with local PDF/DOCX/TXT text extraction, editable candidate review, skill detection, role suggestions and saved search preferences\n- Illustrative job catalogue clearly labelled as sample data; no live job-source connectors are active
- Application tracker with a review/approval interaction (demo state only)
- Resume Studio with local text comparison and import support
- Career Journey separating aspirations from confirmed history
- Guided career-coach preview
- Alert preferences and privacy/settings screens
- Mobile navigation and reduced-motion support

## Frontend entry points

- `index.html` redirects to the single canonical experience in `careerchoice.html`.
- `careerchoice.html` contains the dashboard-first experience and five primary destinations: Home, Discover jobs, Applications, My Career, and Settings & Profile. Resume Studio, Portfolio Builder and Career Advisor are grouped under My Career.
- `legacy.html` preserves the earlier workspace preview for reference.
- The current experiences are static previews and store data in browser local storage. There is no signed-in account or cross-device synchronization yet.

## Run locally

Open `index.html` or `careerchoice.html` in a modern browser. No frontend build step is required for this preview.

## Automated tests

The repository includes browser-level tests for both frontends, HTML/navigation contract checks, and FastAPI starter endpoint tests.

```bash
python -m pip install -r backend/requirements-dev.txt playwright
python -m playwright install chromium
PYTHONPATH=backend python -m pytest -q
node --check app.js
```

GitHub Actions runs the same checks on relevant pushes and pull requests. Browser tests use a local static server and a clean Chromium context; they do not submit applications or contact employers.

## Product principles

1. **Candidate control:** never submit an application without explicit, per-application approval.
2. **Truthful profiles:** AI may organize and tailor user-provided facts, but must not invent qualifications, employment, dates, or achievements.
3. **Fresher-inclusive matching:** support internships, graduate trainee, fresher, entry-level, experienced, and career-switcher paths.
4. **Explainable matching:** show matched skills, missing skills, eligibility, and why a role is recommended.
5. **Privacy by design:** private resume storage, short-lived file links, least-privilege access, consent records, and auditable actions.
6. **Authorized job data:** use permitted APIs, feeds, partnerships, and employer career pages; do not rely on unauthorized scraping or bypass access controls.

## Planned architecture

- **Frontend:** Next.js, React, TypeScript, Tailwind CSS, accessible component system; Three.js / React Three Fiber for optional 3D experiences.
- **Backend:** Python FastAPI, versioned REST API, PostgreSQL, SQLAlchemy, Alembic.
- **Identity:** Firebase Authentication; backend verifies ID tokens. Never store account passwords in the application database.
- **AI services:** resume parsing, job analysis, explainable matching, application drafting, interview preparation, and career coaching.
- **Background work:** Celery + Redis for scheduled discovery and notifications.
- **Storage:** private object storage with short-lived signed URLs.
- **Hosting:** static frontend hosting through GitHub Pages for the preview; backend and database hosted separately. GitHub Pages alone cannot run the AI/backend services.

See [docs/PRODUCT-ROADMAP.md](docs/PRODUCT-ROADMAP.md) for the implementation sequence and safety requirements.

## GitHub Pages

A workflow is included at `.github/workflows/pages.yml`. In repository **Settings → Pages**, choose **GitHub Actions** as the build and deployment source. After that setting is enabled, pushes to `main` can publish the static preview. The workflow does not deploy a backend.

## Status

- [x] Initial interactive frontend committed
- [x] Browser-local opportunity tracker, shortlist, status updates, and JSON export
- [x] Dashboard-first Career Command Center with data-derived career, opportunity and application summaries
- [x] Five primary destinations and grouped My Career tools
- [x] Career Journey playback controls and optional compensation details
- [x] Remove unverified dashboard match/profile metrics
- [x] FastAPI backend starter and PostgreSQL local compose scaffold added
- [x] GitHub Pages workflow added
- [x] Enable GitHub Pages source in repository settings
- [x] Publish static preview through GitHub Pages
- [ ] Connect authentication and profile persistence
- [ ] Build backend API and database migrations
- [ ] Add authorized job-source connectors
- [x] Add local PDF/DOCX/TXT resume extraction and editable profile review in the preview\n- [ ] Implement authenticated server-side resume parsing and explainable live-job matching
- [ ] Implement approval-bound application preparation/submission
- [ ] Add notification consent and delivery integrations
- [ ] Security, accessibility, and production QA

## Current limitations

- Resume text, profile review and job preferences are stored in the current browser only; clearing site data removes them. Do not use a shared device for private resume data. Export a JSON backup if needed.
- Sample listings and sample application rows are illustrative, not live opportunities or real application activity.
- Authentication, cross-device sync, private resume upload/parsing, live job connectors, real AI, notifications, and employer submission are not implemented.
- No application is submitted by this preview. External job links are opened for the candidate to apply directly.

## Important

This is an evolving product. Do not treat the sample jobs, match percentages, application counts, or coach responses as real opportunities or real outcomes.