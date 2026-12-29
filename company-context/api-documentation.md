# Northstar Digital Bank — API Documentation
## Backend Services and API Reference

**Document type:** Technical Product Specification  
**Version:** 1.0  
**Status:** Initial specification  
**API Style:** REST / JSON  
**Environment:** Fictional demonstration environment

---

## 1. Overview

Northstar Digital Bank uses backend APIs to support its mobile and web banking applications.

The backend is organised around separate business domains. Each domain provides functionality through defined API endpoints.

For this simulation, the backend will be represented by a Python FastAPI application.

The API will initially use synthetic data stored in SQLite.

## 2. API Conventions

### Base URL

Local development:

`http://localhost:8000`

### Data Format

Requests and responses use JSON.

### HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Create resources or initiate operations |
| PUT | Replace or update resources |
| PATCH | Partially update resources |
| DELETE | Remove resources |

### Response Codes

| Status | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Access denied |
| 404 | Resource not found |
| 422 | Request validation failed |
| 500 | Internal server error |

## 3. Authentication Service

Responsible for customer authentication and session management.

Example endpoints:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/login` | Authenticate customer |
| POST | `/auth/logout` | End customer session |
| POST | `/auth/refresh` | Refresh an eligible session |
| GET | `/auth/session` | Retrieve session information |
| POST | `/auth/biometric/enable` | Activate biometric login |
| POST | `/auth/biometric/disable` | Deactivate biometric login |

Biometric endpoints represent planned functionality in the fictional environment, not necessarily implemented capabilities.

## 4. Customer Service

Responsible for customer profile information.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/customers/{customer_id}` | Retrieve customer profile |
| PATCH | `/customers/{customer_id}` | Update customer information |
| GET | `/customers/{customer_id}/accounts` | Retrieve customer accounts |

## 5. Account Service

Responsible for customer banking accounts.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/accounts` | Retrieve accounts |
| GET | `/accounts/{account_id}` | Retrieve account details |
| GET | `/accounts/{account_id}/transactions` | Retrieve transaction history |

## 6. Payment Service

Responsible for payment initiation and transaction information.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/payments` | Retrieve payments |
| GET | `/payments/{payment_id}` | Retrieve payment details |
| POST | `/payments` | Initiate a payment |
| GET | `/payments/{payment_id}/status` | Retrieve payment status |

Payment processing rules, limits and authorisation requirements are outside the scope of this initial API reference.

## 7. Card Service

Responsible for debit card information and management.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/cards` | Retrieve customer cards |
| GET | `/cards/{card_id}` | Retrieve card details |
| PATCH | `/cards/{card_id}/status` | Update card status |

## 8. Product Management Simulation API

The AI Product Lab requires additional endpoints to simulate a product development environment.

These endpoints are intended for the internal demonstration environment rather than the fictional customer-facing banking application.

### Jira Ticket Simulation

| Method | Endpoint | Description |
|---|---|---|
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{ticket_id}` | Retrieve a specific ticket |
| POST | `/tickets` | Create a ticket |
| PATCH | `/tickets/{ticket_id}` | Update a ticket |
| GET | `/tickets/{ticket_id}/dependencies` | Retrieve ticket dependencies |

### Product Context

| Method | Endpoint | Description |
|---|---|---|
| GET | `/products` | Retrieve product information |
| GET | `/features` | Retrieve application features |
| GET | `/features/{feature_id}` | Retrieve feature details |
| GET | `/documentation` | Retrieve available documentation metadata |

### Delivery Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/sprints` | Retrieve sprints |
| GET | `/sprints/{sprint_id}` | Retrieve sprint details |
| GET | `/teams` | Retrieve team information |
| GET | `/epics` | Retrieve product epics |

## 9. Example Jira Ticket Response

Request:

`GET /tickets/NSB-101`

Example response:

```json
{
  "id": "NSB-101",
  "title": "Add biometric authentication to mobile banking login",
  "description": "Customers should be able to use biometric authentication to log into the mobile banking application.",
  "status": "To Do",
  "priority": "High",
  "story_points": 5,
  "assignee": "Alex Morgan",
  "sprint": "Sprint 04",
  "epic": "Authentication Improvements"
}
```

## 10. Error Handling

API responses should provide consistent error information.

Example:

```json
{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "The requested ticket could not be found."
  }
}
```

Sensitive internal information must not be exposed through error responses.

## 11. Integration Architecture

The intended AI Product Lab integration is:

1. n8n initiates a workflow.
2. n8n sends an HTTP request to the FastAPI backend.
3. FastAPI retrieves relevant information from SQLite.
4. FastAPI returns structured JSON.
5. n8n combines the retrieved information with relevant product documentation.
6. n8n sends the context to Ollama.
7. Ollama generates the requested analysis.
8. n8n returns the result.

## 12. Implementation Scope

The initial implementation will focus on the product management simulation API.

Customer-facing banking endpoints are included as architectural examples and are not part of the initial backend implementation.

All records and responses will use synthetic demonstration data.

No real financial transactions, customer accounts or authentication credentials will be processed.

