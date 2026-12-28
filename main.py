from datetime import datetime


def analyze_incident(log):

    log = log.upper()

    print("\n===== INCIDENT TRIAGE COPILOT =====")

    if "DATABASE" in log and "ERROR" in log:
        incident_type = "Database Failure"
        severity = "HIGH"

    elif "MEMORY" in log:
        incident_type = "Memory Issue"
        severity = "HIGH"

    elif "TIMEOUT" in log:
        incident_type = "Service Timeout"
        severity = "MEDIUM"

    elif "WARNING" in log:
        incident_type = "System Warning"
        severity = "LOW"

    elif "ERROR" in log:
        incident_type = "Application Error"
        severity = "MEDIUM"

    else:
        incident_type = "Normal Activity"
        severity = "LOW"

    print("Incident Type:", incident_type)
    print("Severity:", severity)
    print("Timestamp:", datetime.now())


incident_log = input("Enter application log: ")

analyze_incident(incident_log)