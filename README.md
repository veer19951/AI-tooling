# AI Career Intelligence Platform — Class 1 Starter Template

This is the starter template for Class 1 of the AI Career Intelligence Platform course.

## Setup Instructions

### 1. Fork this repository
Click the **Fork** button at the top right of this GitHub page. This creates your own personal copy.

### 2. Open in Replit
- Go to [replit.com](https://replit.com)
- Click **+ Create Repl**
- Select **Import from GitHub**
- Paste your forked repo URL

### 3. Add your API Key
- Copy `.env.example` and rename it to `.env`
- Replace `your_gemini_api_key_here` with your actual key from [Google AI Studio](https://aistudio.google.com)

### 4. Install dependencies
In the Replit Shell tab, run:
```
pip install -r requirements.txt
```

### 5. Run the app
Click the **Run** button in Replit, or in the Shell run:
```
streamlit run app.py
```

## File Structure
```
app.py              ← Main Streamlit application (you will build this out)
requirements.txt    ← Python packages needed
.env.example        ← Template for your API key (copy → rename to .env)
.gitignore          ← Tells Git to ignore your .env file (keeps keys safe)
README.md           ← This file
```

## What You'll Build in Class 1
By the end of this session, your app will:
- Accept a resume upload (TXT format)
- Send it to the Gemini API with a structured prompt
- Return a JSON analysis with skills, experience summary, and strengths
- Be deployed on a public URL via Streamlit Community Cloud

## Resources
- [Streamlit Docs](https://docs.streamlit.io)
- [Google AI Studio](https://aistudio.google.com)
- [Gemini Python SDK](https://ai.google.dev/api/python/google/generativeai)
