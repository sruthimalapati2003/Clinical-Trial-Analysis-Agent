import streamlit as st
from pathlib import Path
import sys
import pandas as pd

# Fix Python Path
ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT_DIR))

# Imports
from src.agent.agent_core import ClinicalAgent
from src.issue_detection import generate_issue_summary
from src.cohort_analysis import cohort_summary
from src.scenario_simulation import simulate_dosage_adjustment, summarize_simulation
from src.genai_interface import summarize_doctor_notes, generate_fda_style_report

# Page Configuration
st.set_page_config(
    page_title="Clinical Trial AI Intelligence System",
    layout="wide"
)

st.title("Clinical Trial AI Intelligence System")
st.markdown("Interactive analytical dashboard with agentic AI reasoning.")

# Session State Initialization
if "agent" not in st.session_state:
    st.session_state.agent = None

if "df" not in st.session_state:
    st.session_state.df = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar Controls
st.sidebar.header("Control Panel")

uploaded_file = st.sidebar.file_uploader(
    "Upload Clinical Trial CSV",
    type=["csv"]
)

dosage_increase = st.sidebar.slider(
    "Dosage Increase (mg)",
    min_value=0,
    max_value=100,
    value=25,
    step=5
)

if st.sidebar.button("Reset Session"):
    st.session_state.clear()
    st.rerun()

# Load Dataset
if uploaded_file is not None:

    temp_path = Path("temp_uploaded.csv")

    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    try:
        agent = ClinicalAgent(temp_path)
        st.session_state.agent = agent
        st.session_state.df = agent.df
        st.success("Dataset loaded successfully.")
    except Exception as e:
        st.error(f"Error loading dataset: {e}")

# Cache Heavy Computations
@st.cache_data
def get_issue_summary(df):
    return generate_issue_summary(df)

@st.cache_data
def get_cohort_summary(df):
    return cohort_summary(df)

# Dashboard
if st.session_state.df is None:
    st.info("Upload a clinical trial CSV file from the sidebar to activate dashboard.")
else:

    df = st.session_state.df

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Safety Analysis", "Cohort Comparison", "Simulation", "FDA Report"]
    )

    # Tab 1 – Safety Analysis
    with tab1:

        st.subheader("Safety Metrics Overview")

        issue_results = get_issue_summary(df)

        col1, col2, col3 = st.columns(3)

        col1.metric("Non-Compliance Rate (%)", issue_results["non_compliance_rate_pct"])
        col2.metric("Adverse Event Rate (%)", issue_results["adverse_event_rate_pct"])
        col3.metric("Inefficacy Rate (%)", issue_results["inefficacy_rate_pct"])

        st.divider()

        issue_df = pd.DataFrame({
            "Metric": ["Non-Compliance", "Adverse Events", "Inefficacy"],
            "Rate (%)": [
                issue_results["non_compliance_rate_pct"],
                issue_results["adverse_event_rate_pct"],
                issue_results["inefficacy_rate_pct"],
            ]
        })

        st.bar_chart(issue_df.set_index("Metric"))

    # Tab 2 – Cohort Comparison
    with tab2:

        st.subheader("Cohort-Level Comparison")

        cohort_results = get_cohort_summary(df)
        cohort_df = pd.DataFrame(cohort_results).T

        st.dataframe(cohort_df)

        st.bar_chart(cohort_df[["mean_outcome_score", "adverse_event_rate_pct"]])

    # Tab 3 – Simulation
    with tab3:

        st.subheader("Dosage Simulation")

        simulated_df = simulate_dosage_adjustment(
            df,
            dosage_increase_mg=dosage_increase
        )

        simulation_summary = summarize_simulation(simulated_df)

        col1, col2 = st.columns(2)

        col1.metric("Original Mean Outcome", simulation_summary["mean_original_outcome"])
        col2.metric("Simulated Mean Outcome", simulation_summary["mean_simulated_outcome"])

        st.divider()

        st.write("Mean Original Dosage:", simulation_summary["mean_original_dosage"])
        st.write("Mean Simulated Dosage:", simulation_summary["mean_simulated_dosage"])

        st.caption("Projection based on simplified linear exploratory assumptions.")

    # Tab 4 – FDA Report
    with tab4:

        st.subheader("Generate FDA-Style Regulatory Summary")

        if st.button("Generate Report"):

            with st.spinner("Generating regulatory summary..."):

                notes = df["doctor_notes"].dropna().tolist()
                doctor_summary = summarize_doctor_notes(notes)

                issue_results = get_issue_summary(df)
                cohort_results = get_cohort_summary(df)

                simulated_df = simulate_dosage_adjustment(
                    df,
                    dosage_increase_mg=dosage_increase
                )

                simulation_summary = summarize_simulation(simulated_df)

                fda_report = generate_fda_style_report(
                    doctor_summary,
                    issue_results,
                    cohort_results,
                    simulation_summary
                )

                st.markdown("### FDA-Style Summary")
                st.markdown(fda_report)

                st.download_button(
                    label="Download Report",
                    data=fda_report,
                    file_name="fda_report.txt",
                    mime="text/plain"
                )

    # Agent Chat Section
    st.divider()
    st.subheader("Clinical AI Assistant")

    # Display existing chat history
    for chat in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(chat["user"])

        with st.chat_message("assistant"):
            st.markdown(chat["agent"])

    # Chat input at bottom (ChatGPT style)
    user_query = st.chat_input("Ask a clinical question")

    if user_query:

        if st.session_state.agent is None:
            st.warning("Please upload dataset first.")
        else:
            # Display user message immediately
            with st.chat_message("user"):
                st.write(user_query)

            # Generate response
            with st.chat_message("assistant"):
                with st.spinner("Analyzing..."):
                    response = st.session_state.agent.run(user_query)
                    st.markdown(response)

            # Store conversation
            st.session_state.chat_history.append({
                "user": user_query,
                "agent": response
            })