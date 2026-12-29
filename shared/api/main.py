
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, Any
from datetime import date

from shared.database.database import get_connection


app = FastAPI(
    title="Northstar Digital Bank API",
    description="Synthetic banking and product management API for the AI Product Lab",
    version="1.1.0"
)


# ============================================================
# UNIVERSAL QUERY REQUEST MODEL
# ============================================================

class QueryRequest(BaseModel):
    entity: str
    filters: dict[str, Any] = Field(default_factory=dict)
    include: list[str] = Field(default_factory=list)
    sort_by: Optional[str] = None
    sort_order: str = "asc"
    limit: int = Field(default=100, ge=1, le=500)
    offset: int = Field(default=0, ge=0)

QUERY_ENTITIES = {
    "tickets": {
        "table": "tickets",
        "filters": [
            "id", "status", "priority", "sprint_id",
            "assignee_id", "epic_id", "issue_type",
            "story_points", "due_date"
        ],
        "sort": [
            "id", "status", "priority", "due_date",
            "story_points", "created_at"
        ]
    },
    "sprints": {
        "table": "sprints",
        "filters": [
            "id", "name", "status", "start_date", "end_date"
        ],
        "sort": [
            "id", "name", "start_date", "end_date", "status"
        ]
    },
    "teams": {
        "table": "team_members",
        "filters": [
            "id", "name", "role", "team", "email"
        ],
        "sort": [
            "id", "name", "role", "team"
        ]
    },
    "epics": {
        "table": "epics",
        "filters": ["id", "name", "status"],
        "sort": ["id", "name", "status"]
    },
    "features": {
        "table": "product_features",
        "filters": ["id", "name", "module", "status"],
        "sort": ["id", "name", "module", "status"]
    }
}

QUERY_ALLOWED_INCLUDES = [
    "assignee",
    "epic",
    "dependency_count"
]


# ============================================================
# ROOT AND HEALTH
# ============================================================

@app.get("/metadata")
def get_metadata():
    return {
        "api": "Northstar Digital Bank API",
        "version": "1.1.0",
        "endpoint": "/query",
        "method": "POST",
        "entities": QUERY_ENTITIES,
        "includes": {
            "tickets": QUERY_ALLOWED_INCLUDES,
            "other_entities": []
        },
        "filter_operators": {
            "scalar": "Exact match",
            "list": "Match any supplied value (IN)",
            "null": "Match empty database values (IS NULL)"
        },
        "sorting": {
            "default_field": "id",
            "allowed_directions": ["asc", "desc"]
        },
        "pagination": {
            "default_limit": 100,
            "maximum_limit": 500,
            "offset_minimum": 0
        }
    }

@app.get("/")
def root():
    return {
        "message": "Northstar Digital Bank API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "northstar-api"
    }


# ============================================================
# TICKETS
# ============================================================

@app.get("/tickets")
def get_tickets(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    sprint_id: Optional[str] = None,
    limit: int = Query(default=100, ge=1, le=500)
):
    query = "SELECT * FROM tickets WHERE 1=1"
    params = []

    if status:
        query += " AND status = ?"
        params.append(status)

    if priority:
        query += " AND priority = ?"
        params.append(priority)

    if sprint_id:
        query += " AND sprint_id = ?"
        params.append(sprint_id)

    query += " ORDER BY id LIMIT ?"
    params.append(limit)

    with get_connection() as connection:
        rows = connection.execute(query, params).fetchall()

    return {
        "count": len(rows),
        "tickets": [dict(row) for row in rows]
    }


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return dict(row)


@app.get("/tickets/{ticket_id}/dependencies")
def get_ticket_dependencies(ticket_id: str):
    with get_connection() as connection:
        ticket = connection.execute(
            "SELECT id FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        if ticket is None:
            raise HTTPException(
                status_code=404,
                detail="Ticket not found"
            )

        rows = connection.execute(
            """
            SELECT
                td.ticket_id,
                td.depends_on_ticket_id,
                td.dependency_type,
                t.title AS dependency_title,
                t.status AS dependency_status
            FROM ticket_dependencies td
            JOIN tickets t
                ON t.id = td.depends_on_ticket_id
            WHERE td.ticket_id = ?
            """,
            (ticket_id,)
        ).fetchall()

    return {
        "ticket_id": ticket_id,
        "count": len(rows),
        "dependencies": [dict(row) for row in rows]
    }


# ============================================================
# SPRINTS
# ============================================================

@app.get("/sprints")
def get_sprints():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM sprints ORDER BY start_date"
        ).fetchall()

    return {
        "count": len(rows),
        "sprints": [dict(row) for row in rows]
    }


# ============================================================
# TEAMS
# ============================================================

@app.get("/teams")
def get_teams():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM team_members ORDER BY id"
        ).fetchall()

    return {
        "count": len(rows),
        "team_members": [dict(row) for row in rows]
    }


# ============================================================
# EPICS
# ============================================================

@app.get("/epics")
def get_epics():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM epics ORDER BY id"
        ).fetchall()

    return {
        "count": len(rows),
        "epics": [dict(row) for row in rows]
    }


# ============================================================
# PRODUCT FEATURES
# ============================================================

@app.get("/features")
def get_features():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM product_features ORDER BY id"
        ).fetchall()

    return {
        "count": len(rows),
        "features": [dict(row) for row in rows]
    }


# ============================================================
# DELIVERY RISK ANALYSIS
# ============================================================

@app.get("/delivery/risks")
def get_delivery_risks():

    today = date.today().isoformat()

    query = """
        SELECT
            t.id,
            t.title,
            t.status,
            t.priority,
            t.story_points,
            t.due_date,
            t.acceptance_criteria,
            t.sprint_id,
            tm.name AS assignee,
            s.name AS sprint_name,

            (
                SELECT COUNT(*)
                FROM ticket_dependencies td
                WHERE td.ticket_id = t.id
                   OR td.depends_on_ticket_id = t.id
            ) AS dependency_count

        FROM tickets t

        LEFT JOIN team_members tm
            ON t.assignee_id = tm.id

        LEFT JOIN sprints s
            ON t.sprint_id = s.id

        WHERE t.status != 'Done'

        ORDER BY t.due_date
    """

    with get_connection() as connection:
        rows = connection.execute(query).fetchall()

    risk_tickets = []

    for row in rows:
        ticket = dict(row)

        missing_acceptance_criteria = (
            not ticket["acceptance_criteria"]
            or not ticket["acceptance_criteria"].strip()
        )

        overdue = (
            ticket["due_date"] is not None
            and ticket["due_date"] < today
        )

        score = 0

        if ticket["status"] == "Blocked":
            score += 3

        if ticket["priority"] == "Highest":
            score += 3
        elif ticket["priority"] == "High":
            score += 2

        if missing_acceptance_criteria:
            score += 2

        if overdue:
            score += 2

        if score >= 5:
            risk_level = "High"
        elif score >= 3:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        ticket["missing_acceptance_criteria"] = (
            missing_acceptance_criteria
        )
        ticket["overdue"] = overdue
        ticket["risk_score"] = score
        ticket["risk_level"] = risk_level

        risk_tickets.append(ticket)

    return {
        "analysis_date": today,
        "total_open_tickets": len(risk_tickets),
        "high_risk": sum(
            1 for t in risk_tickets
            if t["risk_level"] == "High"
        ),
        "medium_risk": sum(
            1 for t in risk_tickets
            if t["risk_level"] == "Medium"
        ),
        "low_risk": sum(
            1 for t in risk_tickets
            if t["risk_level"] == "Low"
        ),
        "tickets": risk_tickets
    }


# ============================================================
# UNIVERSAL QUERY
# ============================================================


@app.post("/query")
def universal_query(request: QueryRequest):

    entity = request.entity.lower()

    if entity not in QUERY_ENTITIES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported entity. Use tickets, sprints, teams, epics or features."
        )

    config = QUERY_ENTITIES[entity]
    
    # Validate sorting
    sort_by = request.sort_by or "id"

    if sort_by not in config["sort"]:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported sort field: {sort_by}"
        )

    sort_order = request.sort_order.lower()

    if sort_order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="sort_order must be asc or desc"
        )

    # Validate includes
    allowed_includes = {"assignee", "epic", "dependency_count"}

    if entity != "tickets" and request.include:
        raise HTTPException(
            status_code=400,
            detail="Includes are currently supported only for tickets."
        )

    invalid_includes = set(request.include) - allowed_includes

    if invalid_includes:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported includes: {sorted(invalid_includes)}"
        )

    # Build SELECT fields
    select_fields = ["x.*"]
    joins = []

    if "assignee" in request.include:
        select_fields.extend([
            "tm.name AS assignee_name",
            "tm.role AS assignee_role"
        ])
        joins.append(
            "LEFT JOIN team_members tm ON x.assignee_id = tm.id"
        )

    if "epic" in request.include:
        select_fields.extend([
            "e.name AS epic_name",
            "e.status AS epic_status"
        ])
        joins.append(
            "LEFT JOIN epics e ON x.epic_id = e.id"
        )

    if "dependency_count" in request.include:
        select_fields.append("""
            (
                SELECT COUNT(*)
                FROM ticket_dependencies td
                WHERE td.ticket_id = x.id
                   OR td.depends_on_ticket_id = x.id
            ) AS dependency_count
        """)

    # Build query in correct SQL order
    query = (
        f"SELECT {', '.join(select_fields)} "
        f"FROM {config['table']} x"
    )

    if joins:
        query += " " + " ".join(joins)

    params = []
    conditions = []

    # Apply filters
    for field, value in request.filters.items():

        if field not in config["filters"]:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported filter for {entity}: {field}"
            )

        if isinstance(value, list):

            if not value:
                conditions.append("1 = 0")
                continue

            if len(value) > 100:
                raise HTTPException(
                    status_code=400,
                    detail=f"Too many values supplied for filter: {field}"
                )

            placeholders = ", ".join(["?"] * len(value))
            conditions.append(f"x.{field} IN ({placeholders})")
            params.extend(value)

        elif value is None:
            conditions.append(f"x.{field} IS NULL")

        elif isinstance(value, (dict, tuple, set)):
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported filter value for: {field}"
            )

        else:
            conditions.append(f"x.{field} = ?")
            params.append(value)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    # Sorting and pagination
    query += f" ORDER BY x.{sort_by} {sort_order.upper()}"
    query += " LIMIT ? OFFSET ?"

    params.extend([
        request.limit,
        request.offset
    ])

    # Execute query
    with get_connection() as connection:
        rows = connection.execute(
            query,
            params
        ).fetchall()

    results = [dict(row) for row in rows]

    return {
        "entity": entity,
        "count": len(results),
        "limit": request.limit,
        "offset": request.offset,
        "results": results
    }
