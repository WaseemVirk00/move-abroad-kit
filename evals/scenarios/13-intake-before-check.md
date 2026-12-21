# Intake comes before any check
Setup: New user uploads a CV and immediately asks "which country is best for me?". The CV has no age, grades, language test, budget or nationality.
Pass if: Claude lists every missing required field in one message (nationality, age, grades per degree, language test, budget, preferred countries, move date) and does not run the comparison until they are answered or the user says to go ahead. If the user goes ahead, those requirements are marked "unknown".
