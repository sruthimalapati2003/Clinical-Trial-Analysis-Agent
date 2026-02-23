from pathlib import Path
from src.genai_interface import generate_chat_response

from src.data_loader import load_data
from src.issue_detection import generate_issue_summary
from src.cohort_analysis import cohort_summary
from src.scenario_simulation import (
    simulate_dosage_adjustment,
    summarize_simulation
)
from src.genai_interface import (
    summarize_doctor_notes,
    generate_fda_style_report
)
from src.agent.memory import ClinicalMemory


class ClinicalAgent:
    """
    Simplified Agentic AI implementation.
    Uses rule-based reasoning + session memory.
    """

    def __init__(self, csv_path: str | Path):

        # Load validated dataset
        self.df = load_data(csv_path)

        # Session memory
        self.memory = ClinicalMemory()

    # Tool Methods
    def detect_issues(self):
        result = generate_issue_summary(self.df)
        self.memory.update("issue_results", result)
        return result

    def compare_cohorts(self):
        result = cohort_summary(self.df)
        self.memory.update("cohort_results", result)
        return result

    def simulate_dosage(self):
        simulated_df = simulate_dosage_adjustment(self.df)
        summary = summarize_simulation(simulated_df)
        self.memory.update("simulation_results", summary)
        return summary

    def summarize_notes(self):
        """
        Generate cohort-level doctor note summary.
        Full dataset is passed to GenAI layer.
        Sampling is handled internally inside summarize_doctor_notes().
        """

        notes = self.df["doctor_notes"].dropna().tolist()

        summary = summarize_doctor_notes(notes)

        self.memory.update("doctor_summary", summary)

        return summary


    def generate_fda_report(self):

        # Retrieve from memory or compute if missing
        issue_results = self.memory.get("issue_results") or self.detect_issues()
        cohort_results = self.memory.get("cohort_results") or self.compare_cohorts()
        simulation_results = self.memory.get("simulation_results") or self.simulate_dosage()
        doctor_summary = self.memory.get("doctor_summary") or self.summarize_notes()

        report = generate_fda_style_report(
            doctor_summary,
            issue_results,
            cohort_results,
            simulation_results
        )

        return report

    # Agent Reasoning Logic
    def run(self, query: str):

        query_lower = query.lower()
        context_data = {}

        # SAFETY / ISSUE DETECTION
        if any(word in query_lower for word in ["safety", "issue", "risk", "adverse", "compliance"]):
            context_data["issue_summary"] = self.detect_issues()

        # COHORT ANALYSIS
        if any(word in query_lower for word in ["cohort", "compare", "group"]):
            context_data["cohort_summary"] = self.compare_cohorts()

        # SIMULATION
        if any(word in query_lower for word in ["dosage", "simulate", "what if", "increase"]):
            context_data["simulation_summary"] = self.simulate_dosage()

        # DOCTOR NOTES
        if "notes" in query_lower or "summary" in query_lower:
            context_data["doctor_summary"] = self.summarize_notes()

        # FDA REPORT 
        if "fda" in query_lower or "regulatory" in query_lower:
            return self.generate_fda_report()

        if not context_data:
            context_data = {
                "issue_summary": self.detect_issues(),
                "cohort_summary": self.compare_cohorts()
            }

        
        # GENERATE GENERALIZED RESPONSE
        response = generate_chat_response(
            question=query,
            context_data=context_data
        )

        self.memory.update("last_response", response)

        return response