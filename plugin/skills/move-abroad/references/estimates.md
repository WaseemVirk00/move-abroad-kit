Last verified: 2026-12-21

# Eligibility match and success estimates

How to turn a profile and an official page into numbers the user can trust. Every number must show its basis. No figure in this file is a rule from any country: the rules are always read from the official page at run time.

## 1. Eligibility match (computed, not guessed)

For one route, scholarship or university programme:

1. List every **hard requirement** stated on the official page (degree level, salary, language level, age limit, work experience, nationality, job offer, minimum grade, funds).
2. Mark each one against `profile.md`: **met**, **not met**, or **unknown** (fact missing from the profile, or page did not say).
3. **Eligibility match = met / total**, shown as a fraction and a percentage, for example "5 of 6 requirements met (83%)".
4. List the unmet and unknown items by name. Unknown never counts as met.

## 2. Success estimate (a labelled range, never a single exact number)

Success depends on things the profile cannot show (employer demand, number of applicants, interview, quota). So:

- Give a **range** in steps of 10 (for example "30-50%") and the word **"estimate"**.
- Always state the **basis**, using the strongest one available, in this order:
  1. **Published official data** for that route or programme: approval rates, number of awards versus applicants, recent cut-off scores (for example Express Entry draws). Quote the figure, link and date.
  2. **Points gap** for points systems: the user's score versus the pass mark or the recent cut-off range from the official page.
  3. **Requirement rules** (below) when no published data exists. Say "no published success data; rule-based estimate".
- Never show a success estimate for a route marked **Not checked**.

### Rule-based ranges (used only when no published data exists)

| Situation | Success estimate |
|---|---|
| Any hard requirement **not met** and not fixable before the deadline | 0-10% |
| Eligibility match below 70%, or 2+ unknown items | 10-30% |
| All requirements met except a **job offer** (employer-sponsored routes) | 30-50%, and say: "depends mainly on getting a job offer from a sponsoring employer" |
| All requirements met, a selection or ranking stage follows (scholarships, competitive admissions) | 20-40%, unless the programme publishes award numbers |
| All requirements met, no ranking stage, documents ready | 70-90% |

Adjustments, each shown as a line in the basis:
- Grades below a stated minimum: **not met** (0-10%). Grades within 10% above a stated minimum on a competitive programme: lower the range by one step.
- Points score below the recent cut-off: the estimate is 0-10% until the gap is closed; show the gap in points.
- A prior visa refusal the user reports: lower the range by one step and tell the user to declare it.
- Never go above 90%. Nothing is certain.

### Points systems
Show: user's points, pass mark or recent cut-off range (with draw dates), and the gap. Then the estimate from the table above. Example wording: "424 vs recent STEM cut-off 547 (draw of 2026-11-26): gap 123 points. Estimate 0-10% until the gap closes."

## 3. Ranking countries (recommendation score)

Score each country's best route from 0 to 100. Show the parts so the user can disagree with the weights.

| Part | Weight | How to score |
|---|---|---|
| Eligibility match | 35 | eligibility match % x 0.35 |
| Success estimate | 25 | midpoint of the range x 0.25 |
| Cost fit | 15 | 15 if total first-year cost (fees + proof of funds + tuition if studying) is within the user's budget; 7 if within 1.5x; 0 above that or unknown |
| Goal fit | 15 | 15 if the route serves the user's goal (work, study, both, permanent residence); 7 if partly; 0 if not |
| Preference | 10 | 10 for the user's first-choice country, 7 second, 5 third, 3 others, 0 for a country the user ruled out (and then do not recommend it) |

- Convert the budget and costs to one currency using a rate the user gives, or state the rate and its source and date. If costs are unknown, score cost fit 0 and say so.
- Ties: the route that can be ready sooner ranks higher.
- Show the top 3 with one line each on **why** and **what would change the ranking**.

## 4. Wording rules

- Label every number as "estimate" unless it is copied from an official page.
- Put the basis right next to the number, not in a footnote.
- Never say "guaranteed", "sure" or "high chance" without the range and basis.
- If the user asks for one exact percentage, explain that a range is the honest answer and give the range.
