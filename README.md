# 🛡️ Incident Triage Copilot

**An AI-powered incident detection and triage system that analyzes incidents, identifies severity, retrieves relevant troubleshooting runbooks, and generates structured incident reports using specialized agents.**

Built with Python, LangGraph, RAG, MCP, FastAPI, Streamlit and Docker.

> **Status:** 10-day MVP development completed. The system includes an AI workflow, REST API, Docker containerization, interactive dashboard and automated evaluation.

---

## Results

| Check | Result |
|---|---:|
| Unit tests passed | **6 / 6** |
| Synthetic incidents evaluated | **10** |
| Correct incident type classifications | **10 / 10** |
| Correct severity classifications | **10 / 10** |
| Successful workflow executions | **10 / 10** |
| Runbook retrieval coverage | **10 / 10** |
| Type accuracy | **100%** |
| Severity accuracy | **100%** |
| Workflow success rate | **100%** |
| Runbook retrieval coverage | **100%** |

**Evaluation note:** Results are based on a small synthetic dataset of 10 incidents. They demonstrate the current MVP's performance, not guaranteed real-world accuracy.

---

## What it does

Incident Triage Copilot automates the initial incident analysis process.

1. Accepts incident information and log messages.
2. Identifies the incident type and severity.
3. Retrieves relevant troubleshooting documentation using RAG.
4. Coordinates specialized agents through LangGraph.
5. Generates a structured incident summary and troubleshooting recommendations.
6. Exposes the workflow through a FastAPI backend.
7. Provides an interactive Streamlit dashboard.

---

## Architecture

```text
             User / Incident Input
                      |
                      v
             Streamlit Dashboard
                      |
                      v
                FastAPI API
                      |
                      v
              LangGraph Workflow
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
      Log Analyzer  Runbook    Incident
         Agent      Agent     Summarizer
          |           |
          |           v
          |       RAG Retrieval
          |           |
          |       Runbook Files
          |           |
          +-----------+
                      |
                      v
              Incident Report
```

MCP integration provides tools to retrieve incident information from the incident dataset.

---

## Key Features

| Area | Implementation |
|---|---|
| Incident classification | Identifies incident types from log information |
| Severity detection | HIGH, MEDIUM and LOW classification |
| RAG | Retrieves relevant runbooks using lexical similarity |
| Log Analyzer Agent | Analyzes incident details |
| Runbook Agent | Retrieves matching troubleshooting documentation |
| Incident Summarizer | Generates structured incident reports |
| LangGraph | Orchestrates the multi-agent workflow |
| MCP | Provides incident information retrieval tools |
| FastAPI | REST API for incident analysis |
| Streamlit | Interactive incident management dashboard |
| Docker | Containerized API deployment |
| Evaluation | Automated unit tests and incident evaluation |

---

## Dashboard

The Streamlit dashboard contains five main areas:

### 1. Incident Overview
- Total incident count
- High, medium and low severity metrics
- Severity distribution charts
- Service-wise incident analytics

### 2. Incident Explorer
- View all available incidents
- Filter by service
- Filter by log level
- Inspect individual incident details

### 3. AI-Powered Incident Analysis
- Submit incident details
- Generate AI-based classification
- Identify severity
- Retrieve matching runbooks
- Display troubleshooting recommendations

### 4. Runbook Viewer
- View the matched runbook
- Display similarity score
- Read troubleshooting instructions

### 5. Agent Activity
- Log Analyzer Agent status
- Runbook Retrieval Agent status
- Incident Summarizer Agent status
- Latest workflow output

---

## Tech Stack

- **Language:** Python
- **Agent Orchestration:** LangGraph
- **MCP Integration:** Python MCP SDK
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Data Processing:** Pandas
- **Visualization:** Plotly
- **RAG:** Python-based lexical retrieval
- **Containerization:** Docker
- **Testing:** Unittest

---

## Project Structure

```text
incident-triage-copilot/
│
├── agents/
│   ├── __init__.py
│   ├── log_analyzer.py
│   ├── runbook_agent.py
│   └── incident_summarizer.py
│
├── data/
│   └── incidents.csv
│
├── runbooks/
│   ├── database.md
│   ├── memory.md
│   ├── api.md
│   └── network.md
│
├── mcp_servers/
│   └── incident_server.py
│
├── tests/
│   └── test_reliability.py
│
├── main.py
├── dataset.py
├── rag.py
├── agent_demo.py
├── workflow.py
├── mcp_client.py
├── evaluation.py
├── api.py
├── dashboard.py
│
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── DEPLOYMENT.md
├── README.md
└── .gitignore
```

---

## Quick Start (Windows PowerShell)

### 1. Clone Repository

```powershell
git clone https://github.com/RajeshwariBuilds/incident-triage-copilot.git

cd incident-triage-copilot
```

### 2. Create Virtual Environment

```powershell
python -m venv venv

.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Start FastAPI Backend

```powershell
uvicorn api:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 5. Start Streamlit Dashboard

Open a second terminal, activate the virtual environment and run:

```powershell
streamlit run dashboard.py
```

Open dashboard:

http://localhost:8501

---

## Docker Deployment

### Build Image

```powershell
docker build -t incident-triage-copilot .
```

### Run Container

```powershell
docker run -d -p 8000:8000 --name incident-copilot-container incident-triage-copilot
```

### Verify API

```text
http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "healthy",
  "workflow": "ready"
}
```

For more information, see [DEPLOYMENT.md](DEPLOYMENT.md).

---

## Testing and Evaluation

### Run Unit Tests

```powershell
python -m unittest discover -s tests -v
```

### Run Incident Evaluation

```powershell
python evaluation.py
```

The evaluation checks:
- Incident type classification
- Severity classification
- Workflow execution
- Runbook retrieval coverage

---

## Limitations

- Evaluation currently uses only 10 synthetic incidents.
- RAG uses lexical similarity rather than embedding-based semantic retrieval.
- Incident classification uses rule-based logic.
- Runbook retrieval quality depends on available documentation and matching terms.
- The application is an MVP and has not undergone production-scale validation.
- AWS deployment has not yet been performed.

---

## Roadmap

| Day | Development | Status |
|---|---|---|
| 1 | Initial project setup | Done |
| 2 | Incident dataset creation | Done |
| 3 | RAG and runbook retrieval | Done |
| 4 | Three specialist agents | Done |
| 5 | LangGraph orchestration | Done |
| 6 | MCP server and client | Done |
| 7 | Reliability and evaluation | Done |
| 8 | FastAPI backend | Done |
| 9 | Docker and deployment preparation | Done |
| 10 | Streamlit dashboard and integration | Done |

---

⭐ If you find this project interesting, feel free to explore the repository!