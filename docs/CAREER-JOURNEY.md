# Career Journey — product and interaction specification

## Product direction

Career Journey is a company-first, verified professional-history experience. It is not an education timeline or a fictional career progression simulator.

## User experience

- Show a rear-view character at a workstation in a cinematic, layered office scene.
- Character appearance can be selected (male/female in this prototype); keep the character consistent across chapters.
- Career chapters can animate through distinct poses: working at a desk, walking between workspaces, standing, and presenting.
- Scrolling inside the journey moves between verified company chapters in chronological order. The chapter selector and slider provide accessible alternatives.
- Each chapter displays company, actual role, experience type, dates, current/previous status, location, team and user-confirmed responsibilities/achievements.
- Daily motivational copy is original CareerChoice writing to avoid uncertain quote attribution.
- Education remains in the profile's Education section. It does not appear as an employment milestone.
- Future aspirations must be displayed separately from confirmed employment.

## Data integrity

- A chapter is saved only after the user explicitly confirms that its details are accurate.
- The user can mark one company as current; marking a new company current clears the previous current flag.
- No company, role, date, achievement, promotion or employment status is inferred or invented.
- Multiple roles at the same employer should eventually be grouped under one employer chapter, with role changes nested inside it.
- Resume extraction should create proposed records only. The user must verify extracted work-history facts before they enter the journey.

## Current implementation

The GitHub Pages prototype uses browser localStorage under `careerchoice.v3.local`. The character is a CSS/SVG-like layered illustration rather than a production 3D model. Scene pose changes and company details are client-side. The preview has no authenticated backend, secure cloud storage, resume parser or automatic resume-to-career extraction. Do not use shared devices for sensitive information.

## Production follow-up

1. Parse resume work-history entries into unverified suggestions.
2. Add a review screen to confirm employer, role, employment type, start/end dates, location and achievements.
3. Group multiple roles by employer while retaining role-level dates and details.
4. Persist verified career history in an authenticated API and database with audit history.
5. Add real 3D character assets, animation rigging and scroll-controlled camera transitions; preserve reduced-motion and mobile alternatives.
6. Keep future career aspirations visually distinct from current and previous employment.
