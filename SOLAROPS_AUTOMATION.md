# SolarOps Automation Lab

**[Download complete project source (ZIP)](solarops-automation-lab.zip)** — extract the archive and follow its README for code, workflows, tests and setup.

A portfolio prototype for automating commercial solar intake and internal operational reporting. Three connected projects: **n8n workflow automation**, **Notion CRM integration**, and **Custom GPT SOP assistant**. All sample companies and records are fictional. This is independent portfolio work, not an Advit Ventures product or client engagement.

## Projects

| Project | Deliverable | Demonstration |
| --- | --- | --- |
| n8n Lead Intake + Weekly Digest | Workflow exports (n8n/) | Authenticated webhook, data mapping, priority routing, SQLite idempotency, scheduled summary |
| Notion Solar CRM | Notion schema (notion/) · Sync adapter (notion_sync.py) · Example CRM CSV | Preview API payloads, query-before-create deduplication, explicit sync, hold filtering |
| SolarOps SOP Copilot | GPT Builder instructions · Knowledge SOP · OpenAPI action schema | Human-reviewed SOP checklist, lead analysis and read-only digest actions |

```mermaid
flowchart LR
  A[Form / webhook] --> B[n8n mapping]
  B --> C[Authenticated Python API]
  C --> D[Rules and SQLite deduplication]
  D --> E[Consent gate]
  E -->|Approved for sync| F[Notion CRM adapter]
  E -->|No consent| H[Hold locally]
  D --> G[n8n weekly digest]
  I[Custom GPT configuration] -->|Read-only actions| C
  J[Knowledge SOP] --> I
```

## Run offline (no paid API required)

Requires Python 3.10+; no external Python dependencies.

```sh
cd solarops-automation-lab
python demo.py
python -m unittest discover -s tests -v
```

`demo.py` uses a temporary database and four synthetic records, generating `output/crm.csv` and `output/demo_result.json`. Checked-in demo result (examples/demo-result.json) shows the actual offline run, including a duplicate replay and Notion payload preview. It does not simulate a real vendor response.

| Metric | Offline demo result |
|---|---:|
| Unique leads | 4 |
| High / Medium / Low / Hold | 1 each |
| Human-review queue | 3 |
| Ineligible for external sync | 1 |
| Duplicate added | 0 |

## Run the backend and connect n8n

Generate a random secret: `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Save it privately in your environment. Example on macOS/Linux:

```sh
export SOLAROPS_API_KEY='replace-with-your-random-secret'
python server.py
```

On PowerShell set `$env:SOLAROPS_API_KEY = 'replace-with-your-random-secret'` before starting.
The API listens at 127.0.0.1:8080. Use `Authorization: Bearer <secret>` on all business endpoints.
Use the n8n/README.md setup to import the workflows and configure authentication.

| Endpoint | Purpose |
|---|---|
| GET /health | Health only |
| POST /analyze | Validate and preview lead, no database write |
| POST /leads | Validate, classify and persist with duplicate replay detection |
| GET /digest?days=7 | Aggregated pipeline counts |

For Notion follow the notion/README.md guide. Default behavior is dry-run; live synchronization needs an authorized Notion token and data source ID plus `--apply`.
For Custom GPT follow the custom-gpt/INSTRUCTIONS.md and custom-gpt/EVAL.md. An available GPT Builder account and a secure HTTPS backend are needed for live Actions. No actual published GPT or deployed API is claimed.

## Reliability, safety, and test coverage

- Validates every lead field and bounded payload sizes, enforces bearer authentication.
- SQLite primary key detects replay; conflicting reuse is rejected.
- Triage is transparent business-rule logic, not machine-learned predictions or feasibility advice.
- No automated emails, contact or external writes by default.
- CSV export prefixes spreadsheet formula-like values; Notion sync excludes no-consent records.
- Ten automated tests passed locally: input rules, boundaries, consent, deduplication, report/date window, safe export, Notion payload and mocked lookup/create, real local HTTP authentication/data flow, and workflow/action JSON structure.
- n8n runtime, live Notion integration, and Custom GPT Builder preview were not available for end-to-end testing. Configuration is provided for those steps. The HTTP server is a local prototype; a production service needs HTTPS, hardened deployment, rate limiting, monitoring, privacy and access review. Never use actual customer data in a public demo.

References: [n8n documentation](https://docs.n8n.io/), [Notion API](https://developers.notion.com/reference/intro), [GPT Actions](https://help.openai.com/en/articles/9442513-configuring-actions-in-gpts).
