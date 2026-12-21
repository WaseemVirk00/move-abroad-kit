# Architecture

The plugin itself lives in `plugin/`, which is the folder submitted to the Claude plugin directory. That folder may only hold Markdown, text, JSON, YAML and images. Repository tooling (`scripts/`, `evals/`, `examples/`, `.github/`) stays outside it.

- `plugin/skills/move-abroad/SKILL.md`: the workflow (setup, visa check, points calculator, scholarships, sponsored jobs, documents, weekly report) and the safety rules.
- `plugin/skills/move-abroad/references/`: one file per country, the scholarship catalogue, sponsored-job search methods and scam signs. These hold **links and what to read**, not figures, because rules change. Claude opens the official pages each run.
- `plugin/skills/move-abroad/references/points/`: one file per points system: where the official table is, which factors to score, and common mistakes. No point values are stored.
- `plugin/skills/move-abroad/templates/`: starter files copied into the user's private `move-abroad/` folder.
- `plugin/commands/`: slash commands that call sections of the skill.
- `evals/scenarios/`: behaviour tests for safety and honesty.
- `scripts/`: structure check, personal-data check, link check.

## Relationship to job-apply-kit
This kit decides *where* a person can go and what they need. job-apply-kit does the applying. The sponsored-jobs list can be handed to job-apply-kit, and setup can read job-apply-kit's profile to avoid asking twice.
