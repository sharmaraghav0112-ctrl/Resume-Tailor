from pathlib import Path
import gradio as gr
from core import DEFAULT_MODEL, extract_resume_text, tailor_resume


def generate_tailored_resume(
    resume_file,
    pasted_resume: str,
    job_description: str,
    target_role: str,
    model_name: str,
) -> str:
    if resume_file is not None:
        path = Path(resume_file)
        resume_text = extract_resume_text(path.read_bytes(), path.name)
    else:
        resume_text = pasted_resume or ""

    return tailor_resume(
        resume_text=resume_text,
        job_description=job_description or "",
        target_role=target_role or "",
        model_name=model_name or DEFAULT_MODEL,
    )


with gr.Blocks(title="AI Resume Tailor") as demo:
    gr.Markdown("# AI Resume Tailor\nTailor any resume to a target job description using Gemini.")

    with gr.Row():
        with gr.Column():
            resume_file = gr.File(
                label="Upload Resume (PDF, DOCX, TXT)",
                file_types=[".pdf", ".docx", ".txt"],
                type="filepath",
            )
            pasted_resume = gr.Textbox(
                label="Or Paste Resume Text",
                lines=10,
                placeholder="Paste your resume here...",
            )
            target_role = gr.Textbox(
                label="Target Role (Optional)",
                placeholder="e.g., GenAI Developer",
            )
            model_name = gr.Textbox(label="Gemini Model", value=DEFAULT_MODEL)

        with gr.Column():
            job_description = gr.Textbox(
                label="Job Description",
                lines=16,
                placeholder="Paste the job description here...",
            )
            run_btn = gr.Button("Tailor Resume", variant="primary")

    output_box = gr.Markdown(label="Tailored Output")

    run_btn.click(
        fn=generate_tailored_resume,
        inputs=[resume_file, pasted_resume, job_description, target_role, model_name],
        outputs=[output_box],
    )

if __name__ == "__main__":
    demo.launch(share=True)