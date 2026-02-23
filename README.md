# Clinical Trial Analysis Agent

### An Agentic AI System for Clinical Insights

This project implements an intelligent clinical trial analysis system that combines structured analytics with Generative AI and agent-based orchestration.

The goal of the system is to assist in analyzing clinical trial data, identifying safety concerns, comparing cohort performance, simulating dosage adjustments, and generating structured regulatory-style summaries.

The application is delivered through an interactive Streamlit interface and containerized using Docker.

---

# 📌 Project Overview

Clinical trial datasets contain both structured numerical data and unstructured clinical notes.

This system integrates:

* Deterministic analytical tools for structured data
* Generative AI for clinical text summarization
* An agent layer to coordinate tools and respond to user queries
* A web interface for interactive exploration

The result is a modular AI assistant capable of supporting exploratory and regulatory-style analysis.

---

# 🏗️ System Architecture

```
User (Streamlit UI)
        ↓
Clinical Agent
        ↓
Analytical Tools
   - Issue Detection
   - Cohort Comparison
   - Dosage Simulation
        ↓
GenAI Layer
   - Doctor Notes Summarization
   - FDA-Style Report Generation
        ↓
Session Memory
```

The system separates analytical computation from language generation to maintain clarity, explainability, and structured outputs.

---

# 📂 Project Structure

Based on the current repository:

```
CAPSTONE PROJECT/
│
├── data/
│   └── clinical_trial_data.csv
│
├── Notebooks/
│   ├── 01_data_ingestion_and_eda.ipynb
│   ├── 02_issue_detection.ipynb
│   ├── 03_cohort_comparison.ipynb
│   ├── 04_scenario_simulation.ipynb
│   ├── 05_genai_summary_generation.ipynb
│   └── 06_agentic_ai_loop.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── issue_detection.py
│   ├── cohort_analysis.py
│   ├── scenario_simulation.py
│   ├── genai_interface.py
│   ├── Agent/
│   │   ├── agent_core.py
│   │   └── memory.py
│   └── ui/
│       ├── streamlit_app.py
│       └── cli.py
│
├── tests/
│   ├── test_data_loader.py
│   ├── test_issue_detection.py
│   ├── test_cohort_analysis.py
│   ├── test_scenario_simulation.py
│   └── test_agent.py
│
├── requirements.txt
├── pytest.ini
├── Dockerfile
└── README.md
```

The project follows a modular structure separating analytics, AI components, UI, and testing.

---

# 🔍 Key Functional Components

## 1️⃣ Issue Detection

Identifies:

* Low compliance cases
* Adverse events
* Treatment inefficacy

Outputs structured summary metrics suitable for regulatory reporting.

---

## 2️⃣ Cohort Comparison

Performs cohort-level aggregation:

* Mean outcome score
* Mean compliance percentage
* Adverse event rate
* Visit counts

This enables performance comparison between different trial groups.

---

## 3️⃣ Dosage Simulation

Simulates outcome projections under dosage adjustments.

Important note:

The simulation uses simplified assumptions and is intended for exploratory demonstration rather than validated pharmacodynamic modeling.

---

## 4️⃣ GenAI Text Intelligence

Two primary text-generation functions:

* Summarize doctor notes
* Generate FDA-style regulatory summaries

The summaries:

* Maintain clinical tone
* Use conservative wording
* Avoid introducing unsupported claims
* Follow structured paragraph formatting

---

## 5️⃣ Agentic AI Layer

The Clinical Agent:

* Interprets user queries
* Selects appropriate analytical tools
* Executes structured computations
* Uses LLM to generate generalized explanations
* Maintains session memory during interaction

This allows the system to function as an interactive clinical insights assistant rather than a static dashboard.

---

# 💻 Running the Project Locally

### 1. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Set:

```
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://api.groq.com/openai/v1
```

These are required for GenAI summarization.

### 4. Run the Application

```bash
streamlit run src/ui/streamlit_app.py
```

Then open:

```
http://localhost:8501
```

---

# 🐳 Running with Docker

### Build the image

```bash
docker build -t clinical-insights .
```

### Run the container

```bash
docker run -p 8501:8501 \
-e OPENAI_API_KEY=your_key \
-e OPENAI_BASE_URL=https://api.groq.com/openai/v1 \
clinical-insights
```

The application will be accessible at:

```
http://localhost:8501
```

Environment variables are injected at runtime and are not stored inside the container image.

---

# 🧪 Running Tests

Unit tests are included for:

* Data loading validation
* Issue detection logic
* Cohort aggregation
* Simulation outputs
* Agent routing behavior

Run tests using:

```bash
pytest
```

---

# ⚠️ Assumptions

* Simulation uses simplified linear assumptions.
* Doctor note summarization may use sampling to handle token constraints.
* FDA-style summaries are structured analytical narratives and not official regulatory submissions.
* LLM temperature is kept low to ensure consistency and reduce variability.

---

