
from pathlib import Path
import csv

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Incident Information Server")

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "incidents.csv"
)


def load_incidents():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


@mcp.tool()
def get_incident_details(incident_id: str) -> dict:
    """Retrieve incident details using its incident ID."""

    incidents = load_incidents()

    for incident in incidents:
        if incident["incident_id"] == incident_id:
            return incident

    return {
        "error": f"Incident {incident_id} not found"
    }


@mcp.tool()
def get_service_incidents(service_name: str) -> list:
    """Retrieve all incidents associated with a service."""

    incidents = load_incidents()

    matching_incidents = [
        incident
        for incident in incidents
        if incident["service"].lower()
        == service_name.lower()
    ]

    return matching_incidents


if __name__ == "__main__":
    mcp.run(transport="stdio")
