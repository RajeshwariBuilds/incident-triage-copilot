
import streamlit as st
import pandas as pd
import plotly.express as px
import requests

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="Incident Triage Copilot",
    page_icon="🛡️",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    [data-testid="stMetric"] {
        background-color: #1b2333;
        padding: 18px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- API FUNCTIONS ----------------

def check_api():
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        return None


def get_incidents():
    try:
        response = requests.get(f"{API_URL}/incidents", timeout=10)
        response.raise_for_status()
        return response.json().get("incidents", [])
    except requests.RequestException as error:
        st.error(f"Could not connect to FastAPI: {error}")
        return []


def analyze_incident(incident):
    response = requests.post(
        f"{API_URL}/incidents/analyze",
        json=incident,
        timeout=60
    )
    response.raise_for_status()
    return response.json()


# ---------------- HEADER ----------------

st.title("🛡️ Incident Triage Copilot")
st.caption("AI-powered incident detection, analysis and troubleshooting")

api_status = check_api()

if api_status:
    st.success("FastAPI Backend: Connected")
else:
    st.error(
        "FastAPI Backend: Disconnected. "
        "Please start your Docker container."
    )

st.divider()

# ---------------- LOAD INCIDENTS ----------------

incidents = get_incidents()
df = pd.DataFrame(incidents)

if not df.empty:
    df["level"] = df["level"].str.upper()

# ---------------- SIDEBAR ----------------

st.sidebar.title("Navigation")
st.sidebar.info("Incident Triage Copilot")
st.sidebar.write("Backend:", "Online" if api_status else "Offline")

if st.sidebar.button("Refresh Dashboard"):
    st.rerun()

# ---------------- DASHBOARD TABS ----------------

overview, explorer, ai_analysis, runbook, agents = st.tabs([
    "📊 Overview",
    "🔍 Incident Explorer",
    "🤖 AI Analysis",
    "📚 Runbook Viewer",
    "⚙️ Agent Activity"
])

# ---------------- 1. INCIDENT OVERVIEW ----------------

with overview:
    st.header("Incident Overview")

    if df.empty:
        st.warning("No incidents available.")
    else:
        total = len(df)
        high = int((df["expected_severity"] == "HIGH").sum())
        medium = int((df["expected_severity"] == "MEDIUM").sum())
        low = int((df["expected_severity"] == "LOW").sum())

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Incidents", total)
        col2.metric("High Severity", high)
        col3.metric("Medium Severity", medium)
        col4.metric("Low Severity", low)

        st.subheader("Severity Analytics")

        chart_col1, chart_col2 = st.columns(2)

        severity_data = pd.DataFrame({
            "Severity": ["HIGH", "MEDIUM", "LOW"],
            "Count": [high, medium, low]
        })

        with chart_col1:
            fig = px.pie(
                severity_data,
                names="Severity",
                values="Count",
                title="Incident Severity Distribution",
                hole=0.45
            )
            st.plotly_chart(fig, use_container_width=True)

        with chart_col2:
            fig = px.bar(
                severity_data,
                x="Severity",
                y="Count",
                title="Incidents by Severity",
                text="Count"
            )
            st.plotly_chart(fig, use_container_width=True)

        st.subheader("Incidents by Service")

        service_data = (
            df.groupby("service")
            .size()
            .reset_index(name="Count")
        )

        fig = px.bar(
            service_data,
            x="service",
            y="Count",
            title="Service-wise Incident Distribution",
            text="Count"
        )

        st.plotly_chart(fig, use_container_width=True)

# ---------------- 2. INCIDENT EXPLORER ----------------

with explorer:
    st.header("Incident Explorer")

    if df.empty:
        st.warning("No incidents found.")
    else:
        col1, col2 = st.columns(2)

        with col1:
            services = ["All"] + sorted(df["service"].unique().tolist())
            selected_service = st.selectbox(
                "Filter by Service",
                services
            )

        with col2:
            levels = ["All", "ERROR", "WARNING", "INFO"]
            selected_level = st.selectbox(
                "Filter by Log Level",
                levels
            )

        filtered_df = df.copy()

        if selected_service != "All":
            filtered_df = filtered_df[
                filtered_df["service"] == selected_service
            ]

        if selected_level != "All":
            filtered_df = filtered_df[
                filtered_df["level"] == selected_level
            ]

        st.write(f"Showing {len(filtered_df)} incidents")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        if not filtered_df.empty:
            selected_id = st.selectbox(
                "Select Incident ID",
                filtered_df["incident_id"].tolist()
            )

            selected_incident = filtered_df[
                filtered_df["incident_id"] == selected_id
            ].iloc[0]

            st.write("### Selected Incident")
            st.json(selected_incident.to_dict())

# ---------------- 3. AI ANALYSIS ----------------

with ai_analysis:
    st.header("AI-Powered Incident Analysis")

    with st.form("incident_analysis_form"):
        incident_id = st.text_input("Incident ID", "INC011")
        service = st.selectbox(
            "Service",
            ["Database", "API", "Memory", "Authentication",
             "CPU", "Network"]
        )
        level = st.selectbox(
            "Log Level",
            ["ERROR", "WARNING", "INFO"]
        )
        message = st.text_area(
            "Incident Message",
            "Database connection failed"
        )

        submitted = st.form_submit_button("Analyze Incident")

    if submitted:
        if not all([
            incident_id.strip(),
            service.strip(),
            level.strip(),
            message.strip()
        ]):
            st.warning("Please fill in all fields.")
        elif not api_status:
            st.error("FastAPI backend is not connected.")
        else:
            incident_input = {
                "incident_id": incident_id,
                "service": service,
                "level": level,
                "message": message
            }

            try:
                with st.spinner("AI agents are analyzing the incident..."):
                    result = analyze_incident(incident_input)

                st.session_state["latest_analysis"] = result
                st.success("Incident analysis completed!")

            except requests.RequestException as error:
                st.error(f"Analysis failed: {error}")

    result = st.session_state.get("latest_analysis")

    if result:
        analysis = result["analysis"]
        report = result["report"]

        st.subheader("Analysis Result")

        col1, col2, col3 = st.columns(3)
        col1.metric("Incident Type", analysis["incident_type"])
        col2.metric("Severity", analysis["severity"])
        col3.metric("Incident ID", analysis["incident_id"])

        st.subheader("Matched Runbook")
        st.write(report["matched_runbook"])
        st.write("Similarity Score:", report["similarity_score"])

        st.subheader("Troubleshooting Recommendations")
        st.markdown(report["troubleshooting"])

# ---------------- 4. RUNBOOK VIEWER ----------------

with runbook:
    st.header("Runbook Viewer")

    result = st.session_state.get("latest_analysis")

    if result:
        runbook_data = result["runbook"]

        st.success(
            f"Matched Runbook: {runbook_data['matched_runbook']}"
        )
        st.write(
            "Similarity Score:",
            runbook_data["similarity_score"]
        )
        st.markdown(runbook_data["content"])
    else:
        st.info(
            "Run an incident analysis in the AI Analysis tab "
            "to view its matched runbook here."
        )

# ---------------- 5. AGENT ACTIVITY ----------------

with agents:
    st.header("AI Agent Activity")

    result = st.session_state.get("latest_analysis")

    agent_names = [
        "Log Analyzer Agent",
        "Runbook Retrieval Agent",
        "Incident Summarizer Agent"
    ]

    if result:
        st.success("Latest workflow execution completed.")

        for agent_name in agent_names:
            st.write(f"✅ {agent_name} – Completed")

        st.subheader("Workflow Output")
        st.json(result["analysis"])

        st.write("Matched Runbook:", result["runbook"]["matched_runbook"])
        st.write("Final Report Generated: Yes")
    else:
        st.info(
            "No analysis has been performed in this dashboard session yet."
        )

# ---------------- FOOTER ----------------

st.divider()
st.caption("Incident Triage Copilot | Built with Streamlit, FastAPI and LangGraph")
