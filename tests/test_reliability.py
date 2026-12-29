
import unittest

from agents.log_analyzer import analyze_log
from agents.runbook_agent import run_runbook_agent
from workflow import create_workflow


class TestIncidentSystem(unittest.TestCase):

    def test_database_classification(self):
        incident = {
            "incident_id": "INC001",
            "service": "Database",
            "level": "ERROR",
            "message": "Database connection failed"
        }

        result = analyze_log(incident)

        self.assertEqual(
            result["incident_type"], "Database Failure"
        )
        self.assertEqual(result["severity"], "HIGH")

    def test_api_timeout_classification(self):
        incident = {
            "incident_id": "INC002",
            "service": "API",
            "level": "ERROR",
            "message": "API request timeout"
        }

        result = analyze_log(incident)

        self.assertEqual(
            result["incident_type"], "Service Timeout"
        )
        self.assertEqual(result["severity"], "MEDIUM")

    def test_normal_database_activity(self):
        incident = {
            "incident_id": "INC006",
            "service": "Database",
            "level": "INFO",
            "message": "Database backup completed"
        }

        result = analyze_log(incident)

        self.assertEqual(
            result["incident_type"], "Normal Activity"
        )
        self.assertEqual(result["severity"], "LOW")

    def test_missing_required_field(self):
        incident = {
            "incident_id": "INC003",
            "service": "Database",
            "level": "ERROR"
        }

        with self.assertRaises(ValueError):
            analyze_log(incident)

    def test_database_runbook_retrieval(self):
        incident = {
            "incident_id": "INC001",
            "service": "Database",
            "level": "ERROR",
            "message": "Database connection failed"
        }

        result = run_runbook_agent(incident)

        self.assertEqual(
            result["matched_runbook"], "database.md"
        )

    def test_workflow_execution(self):
        workflow = create_workflow()

        result = workflow.invoke({
            "incident": {
                "incident_id": "INC001",
                "service": "Database",
                "level": "ERROR",
                "message": "Database connection failed"
            }
        })

        self.assertIn("report", result)
        self.assertEqual(
            result["report"]["severity"], "HIGH"
        )


if __name__ == "__main__":
    unittest.main()
