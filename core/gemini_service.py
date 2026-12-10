import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

SYSTEM_INSTRUCTION = """You are an expert technical and career resume strategist.
Tailor the candidate's existing resume to fit the target Job Description (JD).

Rules:
1. Never invent companies, degrees, dates, certifications, metrics, or skills not supported by the resume.
2. Reorder, rephrase, and highlight relevant experience, projects, and skills so they align clearly with the JD.
3. Incorporate important JD terminology naturally where accurate.
4. Keep bullet points crisp, action-oriented, and well-structured.
5. Return clean Markdown containing:
   - The tailored resume
   - A short "Key Alignments & Skill Gaps" section.
"""


def _get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY", "").strip().strip('"').strip("'")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing or empty in .env")
    return genai.Client(api_key=api_key)


def tailor_resume(
    resume_text: str,
    job_description: str,
    target_role: str = "",
    model_name: str = DEFAULT_MODEL,
) -> str:
    if not resume_text or not resume_text.strip():
        raise ValueError("Please upload a resume file or paste your resume text.")
    if not job_description or not job_description.strip():
        raise ValueError("Please paste the target job description.")

    client = _get_client()
    chosen_model = (model_name or DEFAULT_MODEL).strip()
    role_header = f"Target Role: {target_role.strip()}\n" if target_role and target_role.strip() else ""

    prompt = f"""{role_header}
=== JOB DESCRIPTION ===
{job_description.strip()}

=== CURRENT RESUME ===
{resume_text.strip()}
"""

    response = client.models.generate_content(
        model=chosen_model,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.3,
        ),
    )

    return response.text or "No response returned from Gemini."