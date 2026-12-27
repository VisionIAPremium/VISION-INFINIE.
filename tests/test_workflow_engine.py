import tempfile
import unittest
from pathlib import Path

from core.workflows.engine import WorkflowEngine, WorkflowError


class WorkflowEngineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.engine = WorkflowEngine(Path(self.temp.name) / "workflow.sqlite3")
        self.item = self.engine.create_item(
            "tenant-a", "Classer une demande", "Dossier fictif", actor_id="manager-a"
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_create_transition_and_metrics(self):
        self.assertEqual(self.item["status"], "received")
        updated = self.engine.transition(
            self.item["id"], "tenant-a", "triaged", "agent-triage", "Classification proposée"
        )
        self.assertEqual(updated["status"], "triaged")
        metrics = self.engine.metrics("tenant-a")
        self.assertEqual(metrics["total"], 1)
        self.assertEqual(metrics["by_status"]["triaged"], 1)
        self.assertEqual(len(self.engine.events(self.item["id"], "tenant-a")), 2)

    def test_invalid_transition_is_rejected(self):
        with self.assertRaises(WorkflowError):
            self.engine.transition(self.item["id"], "tenant-a", "completed", "agent")

    def test_tenant_isolation(self):
        self.assertIsNone(self.engine.get_item(self.item["id"], "tenant-b"))
        with self.assertRaises(WorkflowError):
            self.engine.transition(self.item["id"], "tenant-b", "triaged", "agent")

    def test_approval_is_explicit_and_single_use(self):
        approval = self.engine.request_approval(
            self.item["id"], "tenant-a", "send_customer_reply",
            "Réponse préparée; aucun envoi effectué", "agent-customer"
        )
        self.assertEqual(approval["status"], "pending")
        self.assertEqual(self.engine.metrics("tenant-a")["pending_approvals"], 1)
        decided = self.engine.decide_approval(
            approval["id"], "tenant-a", "approved", "manager-a", "Vérifié"
        )
        self.assertEqual(decided["status"], "approved")
        with self.assertRaises(WorkflowError):
            self.engine.decide_approval(approval["id"], "tenant-a", "rejected", "manager-a")

    def test_invalid_priority_and_empty_tenant(self):
        with self.assertRaises(WorkflowError):
            self.engine.create_item("tenant-a", "Task", priority="impossible")
        with self.assertRaises(WorkflowError):
            self.engine.create_item(" ", "Task")


if __name__ == "__main__":
    unittest.main()
