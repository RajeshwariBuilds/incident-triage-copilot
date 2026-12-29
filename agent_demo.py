
from agents.log_analyzer import analyze_log
from agents.runbook_agent import run_runbook_agent
from agents.incident_summarizer import (
    summarize_incident,
    display_report
)


# Sample incident
incident = {
    "incident_id": "INC001",
    "service": "Database",
    "level": "ERROR",
    "message": "Database connection failed"
}


# Agent 1: Log Analyzer
print("\n===== LOG ANALYZER AGENT =====")

analysis = analyze_log(incident)

print(analysis)


# Agent 2: Runbook Agent
print("\n===== RUNBOOK AGENT =====")

runbook = run_runbook_agent(incident)

print("Matched Runbook:", runbook["matched_runbook"])
print("Similarity Score:", runbook["similarity_score"])


# Agent 3: Incident Summarizer
print("\n===== SUMMARIZER AGENT =====")

report = summarize_incident(
    analysis,
    runbook
)

display_report(report)
