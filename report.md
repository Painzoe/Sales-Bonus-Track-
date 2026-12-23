# Sales Bonus Tracker

## Introduction

Sales Bonus Tracker helps sales consultants check how returns affect their monthly performance and pay. The Turkish-language interface shows net sales, target achievement, the commission rate and both parts of the bonus before the user saves a record.

## Related work

A spreadsheet can calculate commissions with formulas and store one row per consultant per month. This project uses the same monthly structure but keeps the calculation rules in one Python module. The server applies the same rules to every entry and checks for duplicates before saving.

## Requirements and scope

The user enters a name, month, positive target, gross sales and returns. Sales and returns must be non-negative, and returns cannot exceed sales. The system allows one record per consultant name and month, ignoring case and surrounding spaces.

The current version supports calculation, saving and record retrieval through the API. A history screen and personalized motivation messages remain future work. Local JSON storage suits a single-user demonstration.

## Design

The browser sends JSON to Flask. The server validates the inputs, subtracts returns from gross sales and divides net sales by the target to calculate achievement.

| Target achievement | Commission on all net sales |
|---|---:|
| Below 80% | 0% |
| 80% to below 100% | 1% |
| 100% to below 120% | 1.5% |
| 120% and above | 2% |

Only the amount above the target earns an additional 2.5%. The server recalculates both components when saving, so a client cannot override the bonus by submitting a different total.

## Team contributions

The breakdown follows the team's task assignments. Git lists İrem as the author of the first validation and JavaScript commits, assigned to Zozan and Hilal respectively.

| Member | Implementation |
|---|---|
| İrem (Painzoe) | Set up Flask, dependencies and the README API contract. In `app.py`, connected validation and calculation to `POST /api/calculate`, implemented saving and listing through `/api/records`, and mapped errors to HTTP responses. |
| Nisa (Nisahamis) | Built the five labeled inputs in `templates/index.html` and connected the template to Flask. Added result cards, a progress bar and a responsive layout in `static/style.css`. |
| Yeliz (ylznrdgntmr) | Implemented net sales and target achievement in `calculator.py`. Added the four commission tiers, the above-target bonus and rounding of the two components before summing them. |
| Zozan (zozanucar) | Implemented name, month and amount checks in `validation.py`. Added JSON reading and writing in `storage.py`, including Turkish case handling and duplicate checks by name and month. |
| Hilal (hilal-5) | Used `static/script.js` to read numeric inputs, prevent page reloads and send requests with Fetch. Displayed results and server errors, updated the progress bar and disabled saving when inputs changed. |

## Testing

Flask test-client checks passed at 0%, 79.99%, 80%, 99.99%, 100%, 119.99% and 120% achievement. With a TRY 500,000 target, TRY 650,000 in sales and TRY 25,000 in returns, the result was TRY 625,000 net sales and 125% achievement. The TRY 12,500 commission and TRY 3,125 extra bonus totaled **TRY 15,625**.

Other passing checks covered invalid inputs, malformed JSON, unsupported content types, server-side recalculation, duplicate rejection and saving the same name in another month. Storage checks used an in-memory file substitute. JavaScript passed a syntax check. The browser workflow was not tested end to end.

## AI usage

OpenAI Codex helped generate and simplify Python, HTML, CSS and JavaScript code, troubleshoot Git workflows, run checks and draft this report. The team supplied the bonus rules, assigned roles and requested short functions that members could explain during the presentation.

## Conclusion

The application calculates and saves monthly bonuses with a visible breakdown of the result. The next step is to display saved records in the browser so consultants can compare months.
