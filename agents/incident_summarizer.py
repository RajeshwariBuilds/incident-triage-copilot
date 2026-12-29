
def summarize_incident(analysis, runbook):
    report = {
        "incident_id": analysis["incident_id"],
        "service": analysis["service"],
        "incident_type": analysis["incident_type"],
        "severity": analysis["severity"],
        "original_message": analysis["message"],
        "matched_runbook": runbook["matched_runbook"],
        "similarity_score": runbook["similarity_score"],
        "troubleshooting": runbook["content"]
    }

    return report


def display_report(report):
    print("\n===== INCIDENT SUMMARY REPORT =====")

    print("Incident ID:", report["incident_id"])
    print("Service:", report["service"])
    print("Incident Type:", report["incident_type"])
    print("Severity:", report["severity"])
    print("Original Message:", report["original_message"])

    print("\nMatched Runbook:", report["matched_runbook"])
    print("Similarity Score:", report["similarity_score"])

    print("\n===== TROUBLESHOOTING RECOMMENDATIONS =====")
    print(report["troubleshooting"])
