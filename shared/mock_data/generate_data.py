
from pathlib import Path
import sys
import sqlite3

# Make the project root available for imports
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from shared.database.database import initialize_database, get_connection


TEAM = [
    ("Alex Morgan", "Product Owner", "alex@northstar.example", "Product"),
    ("Sarah Chen", "Scrum Master", "sarah@northstar.example", "Product"),
    ("David Miller", "Backend Developer", "david@northstar.example", "Engineering"),
    ("Emma Wilson", "Backend Developer", "emma@northstar.example", "Engineering"),
    ("Michael Brown", "Mobile Developer", "michael@northstar.example", "Engineering"),
    ("Sofia Garcia", "Mobile Developer", "sofia@northstar.example", "Engineering"),
    ("James Taylor", "QA Engineer", "james@northstar.example", "QA"),
    ("Olivia Martin", "QA Engineer", "olivia@northstar.example", "QA"),
    ("Daniel Lee", "DevOps Engineer", "daniel@northstar.example", "Platform"),
    ("Isabella Clark", "UX/UI Designer", "isabella@northstar.example", "Design"),
]

EPICS = [
    ("EPIC-01", "Authentication Improvements",
     "Improve mobile banking authentication and account access.", "In Progress"),
    ("EPIC-02", "Customer Onboarding",
     "Improve registration and identity verification.", "In Progress"),
    ("EPIC-03", "Payments Experience",
     "Improve domestic and international payment journeys.", "Open"),
    ("EPIC-04", "Mobile Dashboard",
     "Improve the mobile banking dashboard and account overview.", "Open"),
    ("EPIC-05", "Card Management",
     "Expand customer debit card management capabilities.", "Open"),
    ("EPIC-06", "Platform Reliability",
     "Improve backend reliability, monitoring and performance.", "In Progress"),
]

SPRINTS = [
    ("SPRINT-01", "Sprint 01", "2026-11-02", "2026-11-13",
     "Completed", "Improve authentication foundations."),
    ("SPRINT-02", "Sprint 02", "2026-11-16", "2026-11-27",
     "Completed", "Deliver onboarding and dashboard improvements."),
    ("SPRINT-03", "Sprint 03", "2026-11-30", "2026-12-11",
     "Completed", "Improve payments and card functionality."),
    ("SPRINT-04", "Sprint 04", "2026-12-14", "2027-01-08",
     "Active", "Complete authentication and platform improvements."),
]

FEATURES = [
    ("FEAT-01", "Password Login", "Customer login using registered credentials.", "Authentication", "Existing"),
    ("FEAT-02", "Customer Logout", "End an authenticated customer session.", "Authentication", "Existing"),
    ("FEAT-03", "Biometric Login", "Use supported device biometrics for login.", "Authentication", "Planned"),
    ("FEAT-04", "Account Dashboard", "Display customer accounts and balances.", "Dashboard", "Existing"),
    ("FEAT-05", "Transaction History", "Display account transaction history.", "Accounts", "Existing"),
    ("FEAT-06", "Domestic Transfers", "Allow customers to initiate domestic transfers.", "Payments", "Existing"),
    ("FEAT-07", "International Transfers", "Allow eligible international transfers.", "Payments", "Planned"),
    ("FEAT-08", "Beneficiary Management", "Manage saved payment recipients.", "Payments", "Existing"),
    ("FEAT-09", "Card Freeze", "Allow customers to freeze and unfreeze cards.", "Cards", "Existing"),
    ("FEAT-10", "Digital Onboarding", "Register customers through the mobile application.", "Onboarding", "Existing"),
    ("FEAT-11", "Identity Verification", "Verify customer identity during onboarding.", "Onboarding", "Existing"),
    ("FEAT-12", "Push Notifications", "Send relevant account and transaction notifications.", "Notifications", "In Progress"),
]

TICKET_TITLES = [
    "Add biometric authentication to mobile banking login",
    "Allow customers to disable biometric login",
    "Handle biometric authentication failures",
    "Define supported biometric device requirements",
    "Improve password reset experience",
    "Display clearer login error messages",
    "Implement session expiration handling",
    "Add additional authentication for sensitive actions",
    "Review authentication API response times",
    "Add authentication event logging",
    "Improve identity document upload experience",
    "Display onboarding progress to customers",
    "Handle failed identity verification attempts",
    "Allow customers to resume incomplete onboarding",
    "Improve customer address validation",
    "Add onboarding completion notifications",
    "Review identity verification API integration",
    "Improve onboarding error handling",
    "Add customer profile review screen",
    "Track onboarding conversion events",
    "Improve dashboard account loading time",
    "Display recent transactions on dashboard",
    "Add transaction search and filtering",
    "Improve account balance refresh behaviour",
    "Display pending transactions clearly",
    "Improve domestic transfer confirmation screen",
    "Add international transfer functionality",
    "Validate beneficiary details before payment",
    "Improve payment failure messaging",
    "Add payment status tracking",
    "Allow customers to freeze debit cards",
    "Display card transaction details",
    "Improve card activation experience",
    "Add card status notifications",
    "Improve beneficiary creation flow",
    "Add beneficiary deletion confirmation",
    "Improve push notification preferences",
    "Handle duplicate push notifications",
    "Add API health monitoring",
    "Improve backend error logging",
    "Investigate intermittent authentication timeouts",
    "Reduce dashboard API response time",
    "Review payment service retry behaviour",
    "Improve mobile application crash reporting",
    "Add automated API integration tests",
    "Update mobile API documentation",
    "Resolve inconsistent account balance display",
    "Investigate failed payment notifications",
    "Review application accessibility",
    "Prepare release regression test checklist",
]

DESCRIPTIONS = [
    "Customers need this functionality in the mobile banking application. The expected behaviour and detailed business rules require further clarification.",
    "The application should support this capability on compatible devices. Please review the existing product behaviour and identify any dependencies.",
    "Improve the existing customer journey. The team should confirm the expected user experience, error handling and acceptance criteria.",
    "Implement the requested functionality in coordination with the relevant backend service. Technical dependencies have not yet been fully documented.",
    "Investigate the reported behaviour and identify the root cause. Document findings and propose an appropriate solution.",
]

STATUSES = [
    "Done", "Done", "Done", "Done", "Done",
    "Done", "Done", "Done", "Done", "Done",
    "In Progress", "In Progress", "In Progress", "In Progress",
    "In Progress", "In Progress", "In Progress",
    "To Do", "To Do", "To Do", "To Do", "To Do",
    "To Do", "To Do", "To Do", "To Do", "To Do",
    "Blocked", "Blocked", "In Review", "In Review",
    "Done", "Done", "To Do", "In Progress",
    "To Do", "To Do", "Blocked", "Done", "In Progress",
    "To Do", "To Do", "In Review", "Done", "To Do",
    "To Do", "In Progress", "Blocked", "To Do", "To Do",
]

PRIORITIES = ["Highest", "High", "Medium", "Low"]
ISSUE_TYPES = ["Story", "Story", "Task", "Bug", "Spike"]
STORY_POINTS = [1, 2, 3, 5, 8]

# A selection of tickets intentionally has missing acceptance criteria.
TICKETS_WITHOUT_AC = {
    101, 102, 104, 107, 111, 113, 116, 119, 121, 124,
    127, 129, 132, 136, 138, 141, 143, 147, 148, 150
}


def generate_tickets():
    tickets = []

    for index, title in enumerate(TICKET_TITLES):
        number = 101 + index
        epic_number = (index // 9) + 1
        sprint_number = min((index // 13) + 1, 4)

        assignee_id = (index % len(TEAM)) + 1
        status = STATUSES[index]
        priority = PRIORITIES[(index * 3) % len(PRIORITIES)]
        issue_type = ISSUE_TYPES[index % len(ISSUE_TYPES)]
        story_points = STORY_POINTS[index % len(STORY_POINTS)]

        description = DESCRIPTIONS[index % len(DESCRIPTIONS)]

        if number in TICKETS_WITHOUT_AC:
            acceptance_criteria = None
        else:
            acceptance_criteria = (
                "The requested behaviour is implemented and verified. "
                "Relevant success and failure scenarios are covered by testing."
            )

        due_day = 5 + (index % 25)
        due_date = f"2026-12-{due_day:02d}"

        tickets.append((
            f"NSB-{number}",
            title,
            description,
            status,
            priority,
            issue_type,
            story_points,
            assignee_id,
            f"SPRINT-0{sprint_number}",
            f"EPIC-0{min(epic_number, 6)}",
            "2026-11-01",
            due_date,
            acceptance_criteria
        ))

    return tickets


DEPENDENCIES = [
    ("NSB-102", "NSB-101", "blocks"),
    ("NSB-103", "NSB-101", "blocks"),
    ("NSB-104", "NSB-101", "blocks"),
    ("NSB-108", "NSB-107", "blocks"),
    ("NSB-113", "NSB-111", "blocks"),
    ("NSB-127", "NSB-128", "relates_to"),
    ("NSB-130", "NSB-128", "blocks"),
    ("NSB-142", "NSB-141", "blocks"),
]


def populate_database():
    initialize_database()

    with get_connection() as connection:
        # Clear existing records so running the generator is repeatable.
        connection.execute("DELETE FROM ticket_dependencies")
        connection.execute("DELETE FROM tickets")
        connection.execute("DELETE FROM product_features")
        connection.execute("DELETE FROM sprints")
        connection.execute("DELETE FROM epics")
        connection.execute("DELETE FROM team_members")

        connection.executemany(
            """INSERT INTO team_members
            (name, role, email, team) VALUES (?, ?, ?, ?)""",
            TEAM
        )

        connection.executemany(
            """INSERT INTO epics
            (id, name, description, status) VALUES (?, ?, ?, ?)""",
            EPICS
        )

        connection.executemany(
            """INSERT INTO sprints
            (id, name, start_date, end_date, status, goal)
            VALUES (?, ?, ?, ?, ?, ?)""",
            SPRINTS
        )

        connection.executemany(
            """INSERT INTO product_features
            (id, name, description, module, status)
            VALUES (?, ?, ?, ?, ?)""",
            FEATURES
        )

        connection.executemany(
            """INSERT INTO tickets
            (id, title, description, status, priority, issue_type,
             story_points, assignee_id, sprint_id, epic_id,
             created_at, due_date, acceptance_criteria)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            generate_tickets()
        )

        connection.executemany(
            """INSERT INTO ticket_dependencies
            (ticket_id, depends_on_ticket_id, dependency_type)
            VALUES (?, ?, ?)""",
            DEPENDENCIES
        )

        connection.commit()

    print("Northstar synthetic data generated successfully.")
    print(f"Team members: {len(TEAM)}")
    print(f"Epics: {len(EPICS)}")
    print(f"Sprints: {len(SPRINTS)}")
    print(f"Tickets: {len(TICKET_TITLES)}")
    print(f"Product features: {len(FEATURES)}")
    print(f"Dependencies: {len(DEPENDENCIES)}")


if __name__ == "__main__":
    populate_database()

