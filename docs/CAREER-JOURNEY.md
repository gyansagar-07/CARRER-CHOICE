# Career Journey — product and interaction specification

## Visual direction

Career Journey is a premium, stock-chart-inspired company timeline. It uses a clean rising path as a visual metaphor for career progression, with one selectable point for each verified company or internship. The line is not a salary, performance or employability metric; no numerical axis or invented career score is shown.

## Interaction

- A horizontal, scrollable chart contains clickable company milestone dots.
- Selecting a dot highlights it and updates the separate details panel.
- Horizontal scrolling, trackpad/shift-wheel, keyboard selection and Previous/Next controls move between milestones.
- The details panel is split into a company identity panel and a role / employment details panel.
- Each milestone shows company, actual role, employment type, dates, current/previous status, location, team and user-confirmed responsibilities/achievements.
- The chart is responsive and supports reduced-motion preferences.
- Original motivational copy appears below the timeline; no unverified movie quotation attribution is used.

## Data integrity

- The journey contains only confirmed company and internship history. School and college remain in Education.
- A milestone is saved only after the user explicitly confirms its accuracy.
- One company may be marked current; marking another company current clears the previous current flag.
- No company, role, date, achievement, promotion or employment status is inferred or invented.
- Resume extraction should create unverified suggestions only; users must confirm the facts before they appear on the chart.
- The rising line is a visual timeline motif, not a representation of salary growth or career performance.

## Current implementation

The GitHub Pages prototype uses browser localStorage under `careerchoice.v3.local`. The chart and detail panel are client-side SVG/CSS/JavaScript. The preview has no authenticated backend, secure cloud storage, resume parser or automatic resume-to-career extraction. Do not use shared devices for sensitive information.

## Production follow-up

1. Parse resume work-history entries into unverified suggestions.
2. Add a review screen to confirm employer, role, employment type, start/end dates, location and achievements.
3. Group multiple roles by employer while retaining role-level dates and details.
4. Persist verified career history in an authenticated API and database with audit history.
5. Consider optional real company logos only when users or trusted integrations provide verified brand assets.
6. Keep future career aspirations visually distinct from current and previous employment.
