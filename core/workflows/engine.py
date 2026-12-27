"""Tenant-scoped workflow ledger for the VISION INFINITE MVP.

This module tracks work and approvals. It deliberately does not execute external
actions or call AI providers; orchestration and connector execution are separate
layers with their own permission checks.
"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

STATUSES = {"received", "triaged", "in_progress", "waiting", "completed", "cancelled"}
TRANSITIONS = {
    "received": {"triaged", "waiting", "cancelled"},
    "triaged": {"in_progress", "waiting", "cancelled"},
    "in_progress": {"waiting", "completed", "cancelled"},
    "waiting": {"triaged", "in_progress", "cancelled"},
    "completed": set(),
    "cancelled": set(),
}
PRIORITIES = {"low", "normal", "high", "urgent"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class WorkflowError(ValueError):
    """Raised when a workflow operation violates its state or tenant boundary."""


class WorkflowEngine:
    """Small SQLite-backed workflow engine for local MVP and automated tests."""

    def __init__(self, db_path: str | Path = "data/workflows/workflows.sqlite3"):
        self.db_path = str(db_path)
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _initialize(self) -> None:
        with self._connect() as db:
            db.executescript(
                """
                CREATE TABLE IF NOT EXISTS work_items (
                    id TEXT PRIMARY KEY,
                    tenant_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    priority TEXT NOT NULL,
                    status TEXT NOT NULL,
                    assigned_to TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_work_items_tenant_status
                    ON work_items(tenant_id, status);
                CREATE TABLE IF NOT EXISTS workflow_events (
                    id TEXT PRIMARY KEY,
                    tenant_id TEXT NOT NULL,
                    item_id TEXT NOT NULL REFERENCES work_items(id),
                    actor_id TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    from_status TEXT,
                    to_status TEXT,
                    details_json TEXT NOT NULL DEFAULT '{}',
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_workflow_events_tenant_item
                    ON workflow_events(tenant_id, item_id);
                CREATE TABLE IF NOT EXISTS approval_requests (
                    id TEXT PRIMARY KEY,
                    tenant_id TEXT NOT NULL,
                    item_id TEXT NOT NULL REFERENCES work_items(id),
                    action_type TEXT NOT NULL,
                    payload_summary TEXT NOT NULL,
                    status TEXT NOT NULL,
                    requested_by TEXT NOT NULL,
                    decided_by TEXT,
                    decision_note TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    decided_at TEXT
                );
                CREATE INDEX IF NOT EXISTS idx_approvals_tenant_status
                    ON approval_requests(tenant_id, status);
                """
            )

    @staticmethod
    def _row(row):
        return dict(row) if row is not None else None

    def create_item(
        self,
        tenant_id: str,
        title: str,
        description: str = "",
        priority: str = "normal",
        assigned_to: str | None = None,
        actor_id: str = "system",
    ) -> dict:
        tenant_id, title = tenant_id.strip(), title.strip()
        if not tenant_id or not title:
            raise WorkflowError("tenant_id and title are required")
        if priority not in PRIORITIES:
            raise WorkflowError(f"priority must be one of: {', '.join(sorted(PRIORITIES))}")
        item_id, now = str(uuid4()), _now()
        with self._connect() as db:
            db.execute(
                """INSERT INTO work_items
                   (id, tenant_id, title, description, priority, status, assigned_to, created_at, updated_at)
                   VALUES (?, ?, ?, ?, ?, 'received', ?, ?, ?)""",
                (item_id, tenant_id, title, description, priority, assigned_to, now, now),
            )
            self._event(db, tenant_id, item_id, actor_id, "item.created", None, "received",
                        {"priority": priority})
            row = db.execute("SELECT * FROM work_items WHERE id = ?", (item_id,)).fetchone()
        return self._row(row)

    def get_item(self, item_id: str, tenant_id: str) -> dict | None:
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM work_items WHERE id = ? AND tenant_id = ?",
                (item_id, tenant_id),
            ).fetchone()
        return self._row(row)

    def list_items(self, tenant_id: str, status: str | None = None) -> list[dict]:
        if status is not None and status not in STATUSES:
            raise WorkflowError("unknown status")
        query = "SELECT * FROM work_items WHERE tenant_id = ?"
        params: list[str] = [tenant_id]
        if status:
            query += " AND status = ?"
            params.append(status)
        query += " ORDER BY created_at DESC"
        with self._connect() as db:
            rows = db.execute(query, params).fetchall()
        return [self._row(row) for row in rows]

    def transition(
        self,
        item_id: str,
        tenant_id: str,
        to_status: str,
        actor_id: str,
        reason: str = "",
    ) -> dict:
        if to_status not in STATUSES:
            raise WorkflowError("unknown target status")
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM work_items WHERE id = ? AND tenant_id = ?",
                (item_id, tenant_id),
            ).fetchone()
            if row is None:
                raise WorkflowError("work item not found in this tenant")
            current = row["status"]
            if to_status not in TRANSITIONS[current]:
                raise WorkflowError(f"transition not allowed: {current} -> {to_status}")
            now = _now()
            db.execute(
                "UPDATE work_items SET status = ?, updated_at = ? WHERE id = ? AND tenant_id = ?",
                (to_status, now, item_id, tenant_id),
            )
            self._event(db, tenant_id, item_id, actor_id, "item.status_changed",
                        current, to_status, {"reason": reason})
            updated = db.execute("SELECT * FROM work_items WHERE id = ?", (item_id,)).fetchone()
        return self._row(updated)

    def request_approval(
        self,
        item_id: str,
        tenant_id: str,
        action_type: str,
        payload_summary: str,
        requested_by: str,
    ) -> dict:
        if not all(value.strip() for value in (tenant_id, action_type, payload_summary, requested_by)):
            raise WorkflowError("tenant, action type, summary and requester are required")
        approval_id, now = str(uuid4()), _now()
        with self._connect() as db:
            item = db.execute(
                "SELECT id FROM work_items WHERE id = ? AND tenant_id = ?",
                (item_id, tenant_id),
            ).fetchone()
            if item is None:
                raise WorkflowError("work item not found in this tenant")
            db.execute(
                """INSERT INTO approval_requests
                   (id, tenant_id, item_id, action_type, payload_summary, status,
                    requested_by, created_at)
                   VALUES (?, ?, ?, ?, ?, 'pending', ?, ?)""",
                (approval_id, tenant_id, item_id, action_type, payload_summary, requested_by, now),
            )
            self._event(db, tenant_id, item_id, requested_by, "approval.requested",
                        None, None, {"approval_id": approval_id, "action_type": action_type})
            row = db.execute("SELECT * FROM approval_requests WHERE id = ?", (approval_id,)).fetchone()
        return self._row(row)

    def decide_approval(
        self,
        approval_id: str,
        tenant_id: str,
        decision: str,
        decided_by: str,
        note: str = "",
    ) -> dict:
        if decision not in {"approved", "rejected"}:
            raise WorkflowError("decision must be approved or rejected")
        with self._connect() as db:
            row = db.execute(
                "SELECT * FROM approval_requests WHERE id = ? AND tenant_id = ?",
                (approval_id, tenant_id),
            ).fetchone()
            if row is None:
                raise WorkflowError("approval not found in this tenant")
            if row["status"] != "pending":
                raise WorkflowError("approval has already been decided")
            now = _now()
            db.execute(
                """UPDATE approval_requests
                   SET status = ?, decided_by = ?, decision_note = ?, decided_at = ?
                   WHERE id = ? AND tenant_id = ? AND status = 'pending'""",
                (decision, decided_by, note, now, approval_id, tenant_id),
            )
            self._event(db, tenant_id, row["item_id"], decided_by, "approval.decided",
                        None, None, {"approval_id": approval_id, "decision": decision})
            updated = db.execute(
                "SELECT * FROM approval_requests WHERE id = ?", (approval_id,)
            ).fetchone()
        return self._row(updated)

    def events(self, item_id: str, tenant_id: str) -> list[dict]:
        with self._connect() as db:
            rows = db.execute(
                """SELECT * FROM workflow_events
                   WHERE item_id = ? AND tenant_id = ? ORDER BY created_at, id""",
                (item_id, tenant_id),
            ).fetchall()
        result = []
        for row in rows:
            item = self._row(row)
            item["details"] = json.loads(item.pop("details_json"))
            result.append(item)
        return result

    def metrics(self, tenant_id: str) -> dict:
        with self._connect() as db:
            rows = db.execute(
                "SELECT status, COUNT(*) AS count FROM work_items WHERE tenant_id = ? GROUP BY status",
                (tenant_id,),
            ).fetchall()
            pending = db.execute(
                "SELECT COUNT(*) FROM approval_requests WHERE tenant_id = ? AND status = 'pending'",
                (tenant_id,),
            ).fetchone()[0]
        counts = {status: 0 for status in STATUSES}
        counts.update({row["status"]: row["count"] for row in rows})
        return {
            "total": sum(counts.values()),
            "by_status": counts,
            "open": counts["received"] + counts["triaged"] + counts["in_progress"],
            "pending_approvals": pending,
        }

    @staticmethod
    def _event(db, tenant_id, item_id, actor_id, event_type, from_status, to_status, details):
        db.execute(
            """INSERT INTO workflow_events
               (id, tenant_id, item_id, actor_id, event_type, from_status, to_status,
                details_json, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (str(uuid4()), tenant_id, item_id, actor_id, event_type, from_status,
             to_status, json.dumps(details, ensure_ascii=False), _now()),
        )
