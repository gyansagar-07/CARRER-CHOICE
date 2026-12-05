# Product roadmap and engineering guardrails

## Phase 1 — Foundation
- Establish frontend/backend workspace, design tokens, environment configuration, CI checks, and deployment workflow.
- Add Firebase authentication; verify ID tokens on the API.
- Create candidate profile, education, skills, projects, preferences, and consent records.

## Phase 2 — Resume intelligence
- Upload PDF/DOCX to private object storage using signed upload URLs.
- Parse extracted facts into a reviewable draft; user confirms every field.
- Keep original files private and expose only short-lived download links.
- Tailor resumes and cover letters using verified facts only.

## Phase 3 — Job discovery and matching
- Build connector adapters for authorized APIs, feeds, partner integrations, and employer career pages.
- Normalize, deduplicate, and expire listings; retain source URL and retrieval timestamps.
- Support Fresher, Internship, Graduate Trainee, Entry-level, Experienced, and Career Switcher.
- Explain match score with matched/missing skills and mandatory eligibility checks.
- A provisional score can combine skills, experience, role relevance, location/work mode, and compensation; tune weights using evaluation data rather than treating an arbitrary score as truth.

## Phase 4 — Application assistant and tracker
- Prepare application answers and role-specific documents from user-verified profile data.
- Show the exact job, documents, answers, and destination before approval.
- Approval is bound to a specific application version. Any edit invalidates the prior approval.
- Revalidate job availability and consent immediately before submission.
- If a supported integration is unavailable, direct the candidate to the employer's official application page.
- Record a durable audit event for every state transition; never claim a failed submission succeeded.

Suggested states:
`Discovered → Eligible → Preparing → PendingReview → Approved → Revalidating → Submitting → Applied`

Alternative outcomes include `Ineligible`, `Expired`, `Removed`, `Failed`, `Interview`, `Rejected`, `Offered`, and `Withdrawn`.

## Phase 5 — Career Journey
- Store confirmed employment and career events separately from goals and aspirations.
- Never infer a company, title, start/end date, promotion, salary, or resignation.
- Let the candidate confirm, edit, and export their timeline.
- Company-inspired visual themes must use permitted assets and must not imply endorsement.

## Phase 6 — Notifications and subscriptions
- In-app, email, browser push, and WhatsApp only with channel-specific opt-in.
- Respect quiet hours, unsubscribe, pause, and revocation controls.
- Disclose pricing and renewal terms before payment; use a trusted payment provider.

## Initial data model
`users`, `candidate_profiles`, `education`, `work_experience`, `skills`, `candidate_skills`, `projects`, `certifications`, `job_preferences`, `resumes`, `job_sources`, `jobs`, `job_skills`, `job_matches`, `applications`, `application_documents`, `application_approvals`, `application_events`, `career_events`, `employment_records`, `company_profiles`, `notifications`, `notification_preferences`, `subscriptions`, `payments`, and `audit_logs`.

## Security baseline
- HTTPS, server-side secrets, token verification, RBAC, rate limiting, input validation, and audit logs.
- Private resume storage, malware scanning, short-lived signed URLs, and deletion lifecycle.
- Per-application consent; revalidation before any supported submission.
- Never collect employer passwords, bypass CAPTCHA/MFA, or misrepresent candidate facts.
- Provide account export/deletion and a way to pause or revoke automation.
- Respect third-party terms, privacy requirements, and job-source licensing.

## Production acceptance criteria
- No sample listing is presented as a live job.
- No application can be submitted without a current, explicit approval for its exact version.
- Failed or ambiguous submission attempts are shown as failed/unknown, never as applied.
- Career history is user-confirmed; future goals are visually distinct.
- Keyboard navigation, mobile layout, reduced motion, and accessible labels are tested.
- Backend secrets and private files are never exposed in frontend code.
