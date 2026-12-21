# Changelog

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
