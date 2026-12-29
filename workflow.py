
from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END

from agents.log_analyzer import analyze_log
from agents.runbook_agent import run_runbook_agent
from agents.incident_summarizer import summarize_incident


# Step 1: Define shared workflow state
class IncidentState(TypedDict, total=False):
    incident: dict
    analysis: dict
    runbook: dict
    report: dict


# Step 2: Log Analyzer Node
def log_analyzer_node(state: IncidentState):
    print("\n===== LOG ANALYZER AGENT =====")

    analysis = analyze_log(state["incident"])

    print(analysis)

    return {"analysis": analysis}


# Step 3: Runbook Agent Node
def runbook_agent_node(state: IncidentState):
    print("\n===== RUNBOOK AGENT =====")

    runbook = run_runbook_agent(state["incident"])

    print("Matched Runbook:", runbook["matched_runbook"])
    print("Similarity Score:", runbook["similarity_score"])

    return {"runbook": runbook}


# Step 4: Summarizer Node
def summarizer_node(state: IncidentState):
    print("\n===== INCIDENT SUMMARIZER =====")

    report = summarize_incident(
        state["analysis"],
        state["runbook"]
    )

    return {"report": report}


# Step 5: Create LangGraph workflow
def create_workflow():

    graph = StateGraph(IncidentState)

    graph.add_node("log_analyzer", log_analyzer_node)
    graph.add_node("runbook_agent", runbook_agent_node)
    graph.add_node("summarizer", summarizer_node)

    graph.add_edge(START, "log_analyzer")
    graph.add_edge("log_analyzer", "runbook_agent")
    graph.add_edge("runbook_agent", "summarizer")
    graph.add_edge("summarizer", END)

    return graph.compile()


# Step 6: Execute workflow
if __name__ == "__main__":

    incident = {
    "incident_id": "INC002",
    "service": "API",
    "level": "ERROR",
    "message": "API request timeout"
}

    workflow = create_workflow()

    result = workflow.invoke({
        "incident": incident
    })

    print("\n===== FINAL INCIDENT REPORT =====")

    for key, value in result["report"].items():
        print(f"{key}: {value}")
