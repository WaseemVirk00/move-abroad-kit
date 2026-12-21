# Contributing to move-abroad-kit

This project is a Claude skill made of Markdown and small scripts, so most contributions need no code.

## Ways to contribute
1. **Report a changed or broken official page** (issue form "Official page changed").
2. **Add a country** in `plugin/skills/move-abroad/references/countries/`. See `docs/add-a-country.md`.
3. **Add a scholarship** to `plugin/skills/move-abroad/references/scholarships.md` (official page only).
4. **Add an eval scenario** in `evals/scenarios/`.
5. **Fix docs and typos.**

## Ground rules
Pull requests that weaken any of these are declined:
- **Official sources only** for rules: government, embassy and programme pages. No agents, blogs or videos.
- **No stored figures** for thresholds, fees, points or quotas. Claude reads them at run time and shows the link and date.
- Claude **never fills or submits** visa or scholarship applications, never types passport, ID or bank numbers, and never pays.
- **Honest verdicts**: never stretch a profile to fit a route.
- **No personal data** in the repository: no real names, emails, phone numbers, CVs or document links. Use fake data (see `examples/`). CI checks this.
- It is planning help, **not legal advice**, and says so.

## Workflow
1. Open an issue first for anything bigger than a country page or a typo.
2. Fork and branch from `main` (`feat/<topic>`, `fix/<topic>`, `docs/<topic>`).
3. Run the checks:
   ```
   python scripts/validate-skill.py
   python scripts/check-no-personal-data.py
   python scripts/check-links.py
   ```
4. Open a pull request with the template. One maintainer review is required.

## Style
- Commit messages: `type: summary` (`feat`, `fix`, `docs`, `chore`, `eval`), under 72 characters.
- Sentence-case headings, short paragraphs, tables for comparisons, no emojis.
- Every reference file starts with `Last verified: YYYY-MM-DD`. Update it only after opening the links yourself.
