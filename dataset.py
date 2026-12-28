
import csv


# Step 1: Load incident dataset
def load_incidents():
    with open("data/incidents.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Step 2: Display incidents
def display_incidents():
    incidents = load_incidents()

    print("\n===== INCIDENT DATASET =====")
    print("Total incidents:", len(incidents))

    for incident in incidents:
        print("\nIncident ID:", incident["incident_id"])
        print("Service:", incident["service"])
        print("Level:", incident["level"])
        print("Message:", incident["message"])
        print("Expected Type:", incident["expected_type"])
        print("Expected Severity:", incident["expected_severity"])


# Step 3: Dataset statistics
def show_statistics():
    incidents = load_incidents()

    errors = sum(1 for i in incidents if i["level"] == "ERROR")
    warnings = sum(1 for i in incidents if i["level"] == "WARNING")
    info = sum(1 for i in incidents if i["level"] == "INFO")

    print("\n===== DATASET STATISTICS =====")
    print("Total Records:", len(incidents))
    print("Errors:", errors)
    print("Warnings:", warnings)
    print("Info:", info)


# Step 4: Incident classification
def classify_incident(incident):
    message = incident["message"].upper()
    service = incident["service"].upper()
    level = incident["level"].upper()

    if service == "DATABASE" and level == "ERROR":
        return "Database Failure", "HIGH"

    elif service == "MEMORY":
        return "Memory Issue", "HIGH"

    elif "TIMEOUT" in message:
        return "Service Timeout", "MEDIUM"

    elif level == "WARNING":
        return "System Warning", "LOW"

    elif level == "ERROR":
        return "Application Error", "MEDIUM"

    else:
        return "Normal Activity", "LOW"


# Step 5: Display classification
def display_classification():
    incidents = load_incidents()

    print("\n===== INCIDENT CLASSIFICATION =====")

    for incident in incidents:
        incident_type, severity = classify_incident(incident)

        print("\nIncident ID:", incident["incident_id"])
        print("Detected Type:", incident_type)
        print("Detected Severity:", severity)


# Step 6: Evaluate classifier
def evaluate_classifier():
    incidents = load_incidents()
    correct = 0

    for incident in incidents:
        predicted_type, predicted_severity = classify_incident(incident)

        if (
            predicted_type == incident["expected_type"]
            and predicted_severity == incident["expected_severity"]
        ):
            correct += 1

    accuracy = (correct / len(incidents)) * 100 if incidents else 0

    print("\n===== CLASSIFIER EVALUATION =====")
    print("Correct Predictions:", correct)
    print("Total Predictions:", len(incidents))
    print("Accuracy:", accuracy, "%")


# Main execution
if __name__ == "__main__":
    display_incidents()
    show_statistics()
    display_classification()
    evaluate_classifier()
