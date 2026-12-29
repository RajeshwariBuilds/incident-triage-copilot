
from pathlib import Path
import csv

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from workflow import create_workflow


# Initialize FastAPI
app = FastAPI(
    title="Incident Triage Copilot API",
    description="AI-powered incident analysis and triage backend",
    version="1.0.0"
)


# Create LangGraph workflow
workflow = create_workflow()


# Dataset location
DATA_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "incidents.csv"
)


# Request validation model
class IncidentRequest(BaseModel):
    incident_id: str = Field(min_length=1)
    service: str = Field(min_length=1)
    level: str = Field(min_length=1)
    message: str = Field(min_length=1)


# Health check endpoint
@app.get("/")
def home():
    return {
        "message": "Incident Triage Copilot API is running",
        "status": "healthy"
    }


# Health endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "workflow": "ready"
    }


# Analyze incident endpoint
@app.post("/incidents/analyze")
def analyze_incident(incident: IncidentRequest):

    try:
        incident_data = incident.model_dump()

        result = workflow.invoke({
            "incident": incident_data
        })

        return {
            "status": "success",
            "analysis": result["analysis"],
            "runbook": result["runbook"],
            "report": result["report"]
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Incident processing failed."
        )


# Get all incidents
@app.get("/incidents")
def get_all_incidents():

    try:
        with open(
            DATA_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            incidents = list(csv.DictReader(file))

        return {
            "total_incidents": len(incidents),
            "incidents": incidents
        }

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Incident dataset not found."
        )


# Get incident using incident ID
@app.get("/incidents/{incident_id}")
def get_incident(incident_id: str):

    try:
        with open(
            DATA_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            incidents = csv.DictReader(file)

            for incident in incidents:
                if incident["incident_id"] == incident_id:
                    return incident

        raise HTTPException(
            status_code=404,
            detail="Incident not found."
        )

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Incident dataset not found."
        )
