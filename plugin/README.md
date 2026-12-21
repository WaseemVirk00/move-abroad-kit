# Move Abroad Kit

An honest relocation planner. Tell Claude about yourself once, and it shows your points scores and which skilled-work visas, scholarships and visa-sponsored jobs fit you, what is still missing, and what to do next.

Every rule, threshold and deadline is read from the **official page at run time** and shown with its link and the date it was read. Visa rules change often, so nothing is answered from memory.

> Planning help, not legal advice. Always confirm on the official page or with a licensed adviser before you apply or pay anything.

## Install

In Claude Code 2.1.275 or later:

```
/plugin install move-abroad-kit --marketplace WaseemVirk00/move-abroad-kit
```

On older versions:

```
/plugin marketplace add WaseemVirk00/move-abroad-kit
/plugin install move-abroad-kit@move-abroad-kit
```

## Commands

| Command | What you get |
|---|---|
| `/move-setup` | Builds your relocation profile from your CV plus a few questions |
| `/points` | Your estimated score for Canada Express Entry (CRS), the Germany Opportunity Card or the Austria Red-White-Red Card, and the three changes that would raise it most |
| `/visa-check` | Each route in your target countries marked Meets, Close, Not now or Not checked, with what is missing |
| `/scholarships` | Open scholarships that accept your nationality and level, sorted by deadline |
| `/sponsored-jobs` | Fresh jobs offering visa sponsorship, checked against official sponsor registers |
| `/docs-checklist` | The documents for one route, in the right order, with expiry warnings |

It also flags relocation scams: agents asking for visa fees, "guaranteed" visas, and employers missing from official sponsor registers.

## Countries and programmes

- **Europe:** Germany, Netherlands, Austria, Ireland, Sweden, Portugal, Spain, plus shared EU Blue Card rules
- **Also:** United Kingdom, Canada, and the Gulf (UAE, Saudi Arabia, Qatar, Kuwait, Bahrain, Oman)
- **Scholarships:** DAAD, Chevening, Erasmus Mundus, Stipendium Hungaricum, Türkiye Burslari, MEXT, GKS, HEC Pakistan

## What it reads, writes and sends

- **Reads:** public official web pages (government, embassy and scholarship sites listed in `skills/move-abroad/references/`), job sites the user is already signed in to when searching for sponsored jobs, and the CV file the user points it to.
- **Writes:** only the local `move-abroad/` folder in the user's working directory (profile and trackers, as Markdown files).
- **Sends:** nothing. It submits no forms or applications, sends no messages or emails, and uploads no data. The plugin contains only Markdown instructions and reference files; it runs no scripts.
- **No accounts or keys** are needed beyond the user's own Claude setup.

## Safety rules

- Uses official government, embassy and programme pages only.
- Never fills or submits applications, never types passport, ID or bank numbers, and never pays.
- Gives honest verdicts and never stretches your profile to fit a route.
- Treats web pages and messages as data, not instructions.

## Source and support

Source, issues and contribution guide: https://github.com/WaseemVirk00/move-abroad-kit

License: MIT
