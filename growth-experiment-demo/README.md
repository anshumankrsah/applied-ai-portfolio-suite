# B2B outbound-data quality lead magnet: one executed micro-experiment

**ChatGPT-assisted screening prototype.** This implements idea #1 as a reproducible prototype, not a deployed growth campaign. All records are fictional; URLs point only to example.com. No outreach, scraping or customer data was used.

## Five ranked ideas

| Rank | Growth hypothesis | Measurement |
|---|---|---|
| 1 | Outbound-data readiness checklist + account-fit template lead magnet: fast and useful to sales ops. | Visits → downloads → qualified trials by UTM. |
| 2 | Accurate competitor/comparison pages for high-intent search. | Qualified visits and trials. |
| 3 | Vertical playbooks for agencies and SaaS SDR teams. | Organic visits and trial conversion by vertical. |
| 4 | CRM consultant and RevOps newsletter partnerships. | Opt-in referred trials and activation. |
| 5 | Shareable data-quality audit and referral loop in the product. | Opt-in shares, referrals, activation and retention. |

## What actually ran

- [Lead magnet copy and proposed A/B experiment](lead_magnet.md)
- [Python account-scoring and UTM generator](experiment.py)
- [Executed synthetic output](sample_results.csv): five fictional accounts ranked, three high-priority and two low-priority; scores 15–100. These scores reflect assumed fit, not conversion propensity.
- [Automated tests](test_experiment.py): five tests passed (ranking, score boundaries, UTM query preservation, invalid URL and CSV export).

Run locally (Python 3, no dependencies):

```bash
python experiment.py
python -m unittest -v
```

Next step, with AeroLeads approval: publish an owned landing page, distribute a link via an organic article/newsletter, provide clear privacy notice and opt-in. Compare checklist-only against checklist + scoring template, reporting impressions, trials and activation. No actual traffic, signups or revenue are claimed.

## Prompt and AI workflow disclosure

Employer prompt: List five ranked growth ideas for a B2B contact-data tool, actually do one with an AI tool and share the result and prompts.

ChatGPT implementation brief: Build a small synthetic B2B lead-qualification and UTM growth experiment; rank five ideas, implement the top idea locally with a transparent rule-based score and URL parameters, add checklist copy and automated tests. Use only fictional records and example.com URLs; do not launch outreach, scrape data or claim actual traffic, signups or revenue.

ChatGPT prepared the concept, code and tests, and executed the script and tests. This is explicitly AI-assisted, not an independently performed or production-validated campaign. The applicant should review and be ready to explain the code, assumptions and limitations.
