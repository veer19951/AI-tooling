import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    st.error("GEMINI_API_KEY not found. Please set it in your .env file or Streamlit secrets.")
    st.stop()

genai.configure(api_key=api_key)

# --- Page Config ---
st.set_page_config(
    page_title="AI Career Intelligence Platform",
    page_icon="🎯",
    layout="wide"
)

# --- Sidebar Navigation ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Resume Upload", "About"])

# --- Home Page ---
if page == "Home":
    st.title("AI Career Intelligence Platform")
    st.write("Welcome! Use the sidebar to navigate.")
    st.info("Upload your resume to get an AI-powered analysis of your skills, strengths, and areas to improve.")

# --- Resume Upload Page ---
elif page == "Resume Upload":
    st.title("Resume Upload & Analysis")
    st.write("Upload your resume below. Supported formats: TXT, PDF")

    uploaded_file = st.file_uploader("Choose your resume file", type=["txt", "pdf"])

    if uploaded_file is not None:
        # Read file content
        resume_text = uploaded_file.read().decode("utf-8")

        st.text_area("Resume Preview", resume_text, height=200)

        if st.button("Analyze Resume"):
            with st.spinner("Analyzing your resume..."):

                # --- STEP 3: Replace this with production prompt ---
                bad_prompt = f"Analyze this resume: {resume_text}"
                model = genai.GenerativeModel("gemini-2.5-flash")
                response = model.generate_content(bad_prompt)
                st.write(response.text)

# --- About Page ---
elif page == "About":
    st.title("About This Tool")
    st.write("This tool was built during the AI Career Intelligence Platform course.")
    st.write("It uses Google Gemini to analyze resumes and extract structured information.")
