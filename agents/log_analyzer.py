
def analyze_log(incident):
    required_fields = ["service", "level", "message"]

    for field in required_fields:
        if field not in incident or not str(incident[field]).strip():
            raise ValueError(
                f"Missing or empty required field: {field}"
            )

    message = str(incident["message"]).lower()
    service = str(incident["service"]).lower()
    level = str(incident["level"]).upper()

    # Normal information logs should not be treated as failures
    if level == "INFO":
        incident_type = "Normal Activity"
        severity = "LOW"

    elif service == "database":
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
