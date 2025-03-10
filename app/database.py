import sqlite3
from pathlib import Path

DB_PATH = Path("taskflow.db")

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with get_conn() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email    TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created  TEXT DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS projects (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT NOT NULL,
                description TEXT,
                owner_id    INTEGER NOT NULL REFERENCES users(id),
                created     TEXT DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT NOT NULL,
                description TEXT,
                status      TEXT DEFAULT 'todo' CHECK(status IN ('todo','in_progress','done')),
                priority    INTEGER DEFAULT 1,
                project_id  INTEGER REFERENCES projects(id),
                assignee_id INTEGER REFERENCES users(id),
                due_date    TEXT,
                created     TEXT DEFAULT (datetime('now')),
                updated     TEXT DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS task_comments (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id  INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
                user_id  INTEGER NOT NULL REFERENCES users(id),
                body     TEXT NOT NULL,
                created  TEXT DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS task_tags (
                task_id  INTEGER NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
                tag      TEXT NOT NULL,
                PRIMARY KEY (task_id, tag)
            );
        """)
