
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS team_members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    email TEXT UNIQUE,
    team TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS epics (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'Open'
);

CREATE TABLE IF NOT EXISTS sprints (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Planned',
    goal TEXT
);

CREATE TABLE IF NOT EXISTS tickets (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'To Do',
    priority TEXT NOT NULL DEFAULT 'Medium',
    issue_type TEXT NOT NULL DEFAULT 'Story',
    story_points INTEGER,
    assignee_id INTEGER,
    sprint_id TEXT,
    epic_id TEXT,
    created_at TEXT,
    due_date TEXT,
    acceptance_criteria TEXT,
    FOREIGN KEY (assignee_id) REFERENCES team_members(id),
    FOREIGN KEY (sprint_id) REFERENCES sprints(id),
    FOREIGN KEY (epic_id) REFERENCES epics(id)
);

CREATE TABLE IF NOT EXISTS ticket_dependencies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_id TEXT NOT NULL,
    depends_on_ticket_id TEXT NOT NULL,
    dependency_type TEXT NOT NULL DEFAULT 'blocks',
    FOREIGN KEY (ticket_id) REFERENCES tickets(id),
    FOREIGN KEY (depends_on_ticket_id) REFERENCES tickets(id),
    UNIQUE (ticket_id, depends_on_ticket_id)
);

CREATE TABLE IF NOT EXISTS product_features (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    module TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Planned'
);

CREATE INDEX IF NOT EXISTS idx_tickets_status
ON tickets(status);

CREATE INDEX IF NOT EXISTS idx_tickets_sprint
ON tickets(sprint_id);

CREATE INDEX IF NOT EXISTS idx_tickets_assignee
ON tickets(assignee_id);

