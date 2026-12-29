
import csv
from pathlib import Path

from workflow import create_workflow


DATA_FILE = Path("data/incidents.csv")


def evaluate_system():

    workflow = create_workflow()

    total = 0
    correct_type = 0
    correct_severity = 0
    successful_runs = 0
    runbook_found = 0

    print("\n===== INCIDENT SYSTEM EVALUATION =====")

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        incidents = csv.DictReader(file)

        for row in incidents:
            total += 1

            incident = {
                "incident_id": row["incident_id"],
                "service": row["service"],
                "level": row["level"],
                "message": row["message"]
            }

            try:
                result = workflow.invoke({
                    "incident": incident
                })

                analysis = result["analysis"]
                runbook = result["runbook"]

                successful_runs += 1

                type_match = (
                    analysis["incident_type"]
                    == row["expected_type"]
                )

                severity_match = (
                    analysis["severity"]
                    == row["expected_severity"]
                )

                if type_match:
                    correct_type += 1

                if severity_match:
                    correct_severity += 1

                if runbook["matched_runbook"]:
                    runbook_found += 1

                print(f"\nIncident: {row['incident_id']}")
                print("Expected Type:", row["expected_type"])
                print("Predicted Type:", analysis["incident_type"])
                print("Expected Severity:", row["expected_severity"])
                print("Predicted Severity:", analysis["severity"])
                print("Runbook:", runbook["matched_runbook"])

                print(
                    "Classification:",
                    "PASS" if type_match and severity_match
                    else "FAIL"
                )

            except Exception as error:
                print(f"\nIncident {row['incident_id']} failed:")
                print(error)

    print("\n===== EVALUATION SUMMARY =====")

    print("Total Incidents:", total)
    print("Successful Workflow Runs:", successful_runs)
    print("Correct Incident Types:", correct_type)
    print("Correct Severities:", correct_severity)
    print("Runbooks Retrieved:", runbook_found)

    if total:
        print(
            "Type Accuracy:",
            round(correct_type / total * 100, 2), "%"
        )

        print(
            "Severity Accuracy:",
            round(correct_severity / total * 100, 2), "%"
        )

        print(
            "Workflow Success Rate:",
            round(successful_runs / total * 100, 2), "%"
        )

        print(
            "Runbook Retrieval Coverage:",
            round(runbook_found / total * 100, 2), "%"
        )


if __name__ == "__main__":
    evaluate_system()
