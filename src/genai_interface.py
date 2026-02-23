import os
from openai import OpenAI
from dotenv import load_dotenv

# Load .env file
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

MODEL_NAME = "openai/gpt-oss-120B"


# --------------------------------------------------
# 1 Summarize Doctor Notes
# --------------------------------------------------

import random

def summarize_doctor_notes(
    notes: list[str],
    max_samples: int = 100
) -> str:
    """
    Generate clinical summary from sampled doctor notes.

    Sampling is used to respect token limits for demonstration purposes.
    Structured analytics still operate on the full dataset.
    """

    # Remove missing notes
    notes = [n for n in notes if n]

    # Partial sampling 
    if len(notes) > max_samples:
        random.seed(42)
        notes = random.sample(notes, max_samples)

    combined_notes = "\n".join(notes)

    prompt = f"""
You are a clinical documentation assistant.

Summarize the following clinical notes at the cohort level.

Instructions:
- Write in plain paragraph format.
- Do NOT use bullet points.
- Do NOT use percentages.
- Do NOT use markdown formatting.
- Do NOT use headings.
- Do NOT use bold text.
- Do NOT provide structured lists.
- Provide one cohesive clinical paragraph.

Maintain a neutral, conservative clinical tone.
Do not speculate or introduce assumptions.
Focus only on recurring symptoms, safety observations,
and general therapeutic response patterns.

Clinical Notes:
{combined_notes}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.05,
        messages=[
            {"role": "system", "content": "You are a regulatory clinical reporting assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()


# --------------------------------------------------
# 2  Generate FDA-Style Report
# --------------------------------------------------
def generate_fda_style_report(
    doctor_summary: str,
    issue_results: dict,
    cohort_results: dict,
    simulation_results: dict | None = None
) -> str:
    """
    Generate 3-paragraph FDA-style regulatory summary.
    Must maintain conservative, evidence-based tone.
    Returns structured clinical report as string.
    """

    prompt = f"""
You are generating a regulatory clinical summary for review.

STRICT FORMAT REQUIREMENTS:

Return output strictly in this format:

Study Overview:
<write paragraph here>

(blank line)

Key Findings:
<write paragraph here>

(blank line)

Risk-Benefit Assessment:
<write paragraph here>

FORMAT RULES:
- Exactly three paragraphs.
- Titles must appear exactly as written above.
- Each title must begin at the start of a new line.
- There must be exactly one blank line between paragraphs.
- No text is allowed before "Study Overview:".
- Do not use markdown, bold text, or bullet points.
- Use only standard ASCII characters.
- Do not use non-breaking spaces or special Unicode spacing.
- Write percentages without a space before the % symbol (e.g., 15.4%).
- Round numeric values to one decimal place.

CONTENT REQUIREMENTS:
- Use neutral, objective, regulatory tone.
- Describe findings at the dataset or cohort level only.
- Do not refer to a single patient.
- Do not infer causality.
- Do not speculate beyond provided inputs.
- Avoid promotional or endorsement language (e.g., avoid words like "favorable" or "supports use").
- Describe simulation strictly as exploratory under assumed linear conditions.
- Do not claim dose-response relationships.
- Use conservative wording such as "observed", "reported", "may indicate", or "requires monitoring".
- Do not use phrases such as "therapeutic effect", "dose-response", "improvement", or "benefit appears".
- Limit conclusions to descriptive statements only.

Inputs:

Doctor Notes Summary:
{doctor_summary}

Issue Detection Results:
{issue_results}

Cohort Comparison Results:
{cohort_results}

Simulation Results:
{simulation_results}

Generate the report now.
"""


    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "You are a regulatory clinical reporting assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()

# -------------
def generate_chat_response(question: str, context_data: dict) -> str:
    """
    Convert structured analytical outputs into
    generalized clinical explanation.

    LLM does NOT compute values.
    It only interprets structured data.
    """

    prompt = f"""
You are a clinical AI assistant.

Using ONLY the structured clinical data below,
answer the user's question in a professional,
clear, and generalized clinical tone.

Important Rules:
- Do NOT invent numbers.
- Do NOT introduce assumptions.
- Use only provided structured data.
- Keep response concise but informative.

Structured Clinical Data:
{context_data}

User Question:
{question}

Provide a generalized clinical explanation.
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "You are a clinical analysis assistant."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()
