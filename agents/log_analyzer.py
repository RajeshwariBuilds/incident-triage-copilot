
def analyze_log(incident):
    message = incident["message"].lower()
    service = incident["service"].lower()
    level = incident["level"].upper()

    if service == "database":
        incident_type = "Database Failure"
        severity = "HIGH"

    elif service == "memory":
        incident_type = "Memory Issue"
        severity = "HIGH"

    elif "timeout" in message:
        incident_type = "Service Timeout"
        severity = "MEDIUM"

    elif level == "WARNING":
        incident_type = "System Warning"
        severity = "LOW"

    elif level == "ERROR":
        incident_type = "Application Error"
        severity = "MEDIUM"

    else:
        incident_type = "Normal Activity"
        severity = "LOW"

    return {
        "incident_id": incident.get("incident_id", "UNKNOWN"),
        "service": incident["service"],
        "message": incident["message"],
        "incident_type": incident_type,
        "severity": severity
    }
