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

Planned capabilities:
- Analyse ticket quality and completeness.
- Identify missing requirements and acceptance criteria.
- Suggest improved acceptance criteria.
- Categorise and prioritise tickets.
- Identify potential duplicates and dependencies.
- Generate product backlog summaries.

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
│   └── documentation/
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

**Current focus:** Building the first AI Product Manager workflow.

This is an evolving practical portfolio project.



