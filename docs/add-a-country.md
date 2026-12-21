# Add a country

1. Copy `plugin/skills/move-abroad/references/countries/_template.md` to `<country>.md` (lowercase, hyphens).
2. Use only official sources: government immigration sites, embassies and official programme pages. No blogs, agents or videos.
3. Do not copy figures (salary thresholds, fees, points, quotas) into the file. Name what to read from the page instead; Claude reads the figure at run time and shows the link and date.
4. Fill all required sections: Routes, Documents from your home country, Scams and gotchas, Official sources.
5. Run `python scripts/check-links.py` and open any failing link yourself. Set `Last verified:` to today and keep `Status: starter` unless someone living in or working with that country's system has reviewed it.
6. Run the checks in CONTRIBUTING.md and open a pull request.
