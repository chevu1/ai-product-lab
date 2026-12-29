# AI Product Lab

A practical portfolio of AI-assisted product management, delivery management, and product analytics workflows.

The lab demonstrates how local AI models, Python APIs, and workflow automation can support real-world product development processes.

## Objectives

- Demonstrate practical AI applications in product management.
- Automate repetitive product and delivery management tasks.
- Analyse synthetic product and customer data.
- Build workflows using locally hosted AI models.
- Showcase technical product thinking and AI-assisted delivery capabilities.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Backend development and data processing |
| FastAPI | API layer |
| n8n | Workflow automation |
| Ollama | Local AI model runtime |
| Qwen 2.5 3B | Local language model |
| SQLite | Structured data storage |
| Pandas | Data analysis |
| Docker | Container runtime |
| GitHub | Version control and portfolio |

## Projects

### 01 — AI Product Manager

AI-assisted analysis of product requirements and Jira-style tickets.

The n8n workflow **01 - AI Product Manager - Ticket Analysis** reviews blocked Northstar Digital Bank tickets and writes a management report. A manual run on 29 December 2026 analysed four blocked tickets:

| Ticket | Priority | Requirements quality |
|---|---|---|
| NSB-128 — Validate beneficiary details before payment | High | Present — needs review |
| NSB-129 — Improve payment failure messaging | Highest | Missing |
| NSB-138 — Handle duplicate push notifications | Low | Missing |
| NSB-148 — Investigate failed payment notifications | High | Missing |

The report proposes acceptance criteria for each ticket. Those proposals stay pending human approval and are not approved requirements.

- [Markdown report](project-01-product-manager/reports/northstar-blocked-tickets-report.md)
- [PDF report](project-01-product-manager/reports/northstar-blocked-tickets-report.pdf)

What this workflow covers:
- Ticket quality and completeness.
- Missing requirements and acceptance criteria.
- Suggested acceptance criteria.
- Priority and a short backlog summary.

Still planned:
- Duplicate and dependency detection.

### 02 — AI Delivery Manager

AI-assisted sprint and delivery intelligence.

Planned capabilities:
- Summarise sprint progress.
- Identify overdue and blocked tasks.
- Detect delivery risks and dependencies.
- Highlight workload imbalances.
- Generate weekly delivery reports.

### 03 — AI Product Analyst

AI-assisted analysis of synthetic banking product data.

Planned capabilities:
- Analyse customer behaviour and product usage.
- Examine onboarding and conversion funnels.
- Identify engagement trends and anomalies.
- Answer structured business questions.
- Generate data-supported product recommendations.

## Architecture

The planned architecture connects synthetic data to Python APIs, n8n workflows, and a locally hosted AI model.

```text
Synthetic Data (SQLite / JSON / CSV)
                 |
                 v
              FastAPI
                 |
                 v
                n8n
                 |
                 v
          Ollama + Qwen
                 |
                 v
       AI-powered Workflows
```

## Repository Structure

```text
ai-product-lab/
├── shared/
│   ├── database/
│   ├── mock_data/
│   └── api/
├── project-01-product-manager/
│   ├── workflows/
│   ├── documentation/
│   └── reports/
├── project-02-delivery-manager/
│   ├── workflows/
│   └── documentation/
├── project-03-product-analyst/
│   ├── workflows/
│   └── documentation/
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Data and Privacy

All demonstration datasets will be synthetic. No real customer information, employer data, credentials, or confidential business information will be used.

The initial implementation is designed to run locally using Ollama and Docker.

## Project Status

**Infrastructure:** Set up.

**Product Manager:** The first workflow has run. Its blocked-ticket report is in `project-01-product-manager/reports/`.

**Current focus:** Delivery Manager and Product Analyst workflows.

This is an evolving practical portfolio project.



