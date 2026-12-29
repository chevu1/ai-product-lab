
from fastapi import FastAPI, HTTPException, Query
from typing import Optional
from datetime import date 

from database.database import get_connection

app = FastAPI(
    title="Northstar Digital Bank API",
    description="Synthetic banking and product management API for the AI Product Lab",
    version="1.0.0"
)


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
        raise HTTPException(status_code=404, detail="Ticket not found")

        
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

    return dict(row)

