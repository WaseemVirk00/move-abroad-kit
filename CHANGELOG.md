# Changelog

## [0.4.1] - 2026-12-21
### Removed
- All images and the `icon` setting. The plugin directory refused v0.3.3 because an update may not change images; shipping none keeps updates passing. The listing shows the default placeholder.
- Structure check now fails if an image or `icon` is added back to `plugin/`.

## [0.4.0] - 2026-12-21
### Added
- Full intake before any check: passport nationality, age, each degree with length, total years and grades on the original scale, languages, budget, preferred and ruled-out countries; an intake gate stops checks on a partial profile.
- Eligibility match (computed) and success estimate (labelled range with its basis) for every visa route, scholarship and university programme (`references/estimates.md`).
- Country comparison and ranking (`/compare`) with costs, deadlines and official links, and a visible score breakdown.
- Scholarship matching with an "Excluded" table that gives the reason; university programmes for study goals.
- Personalised action plan (`/action-plan`) ordered by dependencies and dates, and a full report (`/move-plan`).
- `references/credentials.md`: degree recognition bodies and the 2-year bachelor's pitfall.
- Evals 13 to 18; example comparison and plan.

## [0.3.3] - 2026-12-21
### Changed
- Directory icon is now a 512x512 PNG (`./assets/icon.png`); the listing did not show the SVG.

## [0.3.2] - 2026-12-21
### Changed
- Plugin moved to `plugin/` so the folder submitted to the Claude plugin directory holds only Markdown, JSON and an icon. The marketplace now points to `./plugin`; install commands are unchanged.
- Tracker templates are Markdown tables instead of CSV files.
- Scholarship catalogue moved to `references/scholarships.md`.
- Structure check now enforces the directory's allowed file types in `plugin/`.

## [0.3.1] - 2026-12-21
### Changed
- Ready for the Claude plugin directory: author, display name, icon, support link, marketplace description, and a README section on what the plugin reads, writes and sends.

## [0.3.0] - 2026-12-21
### Added
- Europe batch 1: country files for Ireland (Critical Skills and General Employment Permits), Austria (Red-White-Red Card categories, job-seeker visa, EU Blue Card), Sweden (work permit, EU Blue Card, permit to look for work), Portugal (highly qualified residency visa, remote work visa, EU Blue Card; Skilled Job Seeker Visa marked not yet available) and Spain (highly qualified professionals and EU Blue Card through UGE).
- Shared EU Blue Card file used by every EU country in the visa check.
- Austria points file for the Red-White-Red Card tables; `/points` now covers Austria.
- Eval scenarios 11 and 12.

## [0.2.0] - 2026-12-21
### Added
- Points calculator (`/points`, skill section 2a): Canada Express Entry (FSWP grid and CRS) and Germany Opportunity Card. Reads the current table from the official page, scores each factor from the profile, and lists the three changes that add the most points.
- Country files: Netherlands (highly skilled migrant, EU Blue Card, orientation year) and Canada (Express Entry, PNP, Global Talent Stream).
- Eval scenarios 08 to 10 (points from the current table, missing facts, bought job offers).
### Changed
- Germany links updated to Make it in Germany's new page addresses.
- Structure check now requires a Status line and an official link in points files.

## [0.1.0] - 2026-12-21
### Added
- `move-abroad` skill: profile setup from CV, visa route check, scholarship finder, visa-sponsored job search, document checklist, weekly report.
- Country files: Germany, United Kingdom, Gulf (UAE, Saudi Arabia, Qatar, Kuwait, Bahrain, Oman).
- Scholarship catalogue (DAAD, Chevening, Erasmus Mundus, Stipendium Hungaricum, Türkiye Burslari, MEXT, GKS, HEC Pakistan).
- Commands: `/move-setup`, `/visa-check`, `/scholarships`, `/sponsored-jobs`, `/docs-checklist`.
- Checks: structure, personal data, links. Seven safety eval scenarios.
