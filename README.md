# AI Resume Tailor

An AI-powered Streamlit app that tailors resumes to job descriptions using Google Gemini.

## Features

- Upload PDF, DOCX, or TXT resumes
- Paste resume text directly
- Paste a target job description
- Generate a tailored resume with Markdown formatting
- Download the generated result

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Start the app:

```bash
streamlit run app_streamlit.py
```

## Deploy to Streamlit Community Cloud

1. Open <https://share.streamlit.io/> and sign in with GitHub.
2. Choose **Create app**.
3. Select `sharmaraghav0112-ctrl/Resume-Tailor`, branch `main`, and main file `app_streamlit.py`.
4. Before deploying, open **Advanced settings > Secrets** and add:

```toml
GEMINI_API_KEY = "your_gemini_api_key"
GEMINI_MODEL = "gemini-3.8-flash"
```

5. Click **Deploy**. Streamlit will provide the live URL after deployment.

The app is not suitable for GitHub Pages because GitHub Pages only hosts static files; this project requires a Python server and a Gemini API key.
