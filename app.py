import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Groq API
API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    st.error("API Key not found. Please set the GROQ_API_KEY environment variable.")
    st.stop()

client = Groq(api_key=API_KEY)

def get_llm_response(prompt):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# App Configuration
st.set_page_config(page_title="LLM Security Helper", page_icon="🛡️", layout="wide")

st.title("🛡️ LLM Security Helper")
st.markdown("---")

# Sidebar for Navigation
st.sidebar.title("Navigation")
app_mode = st.sidebar.radio("Choose Mode:", ["Code Security Fixer", "App Spec Vulnerability Scanner"])

# Part 1: Code Security Fixer
if app_mode == "Code Security Fixer":
    st.header("💻 Code Security Fixer")
    st.markdown("Paste your code snippet below to identify security vulnerabilities and get recommended fixes.")

    code_input = st.text_area("Enter Code Snippet:", height=300, placeholder="Paste your code here...")

    if st.button("Analyze Code"):
        if code_input:
            with st.spinner("Analyzing code for security vulnerabilities..."):
                prompt = f"""
                Analyze the following code snippet for security vulnerabilities.
                Focus STRICTLY on security issues (e.g., SQL injection, XSS, buffer overflows, hardcoded secrets), NOT general refactoring or style.
                
                For each vulnerability found:
                1. Name the vulnerability.
                2. Explain why it is a risk.
                3. Provide the FIXED code snippet.
                
                Code Snippet:
                ```
                {code_input}
                ```
                """
                response = get_llm_response(prompt)
                st.markdown(response)
        else:
            st.warning("Please enter a code snippet first.")

# Part 2: App Spec Vulnerability Scanner
elif app_mode == "App Spec Vulnerability Scanner":
    st.header("📋 App Spec Vulnerability Scanner")
    st.markdown("Enter your application specifications to identify potential vulnerabilities based on OWASP Top 10 for LLMs and MITRE ATLAS.")

    spec_input = st.text_area("Enter App Specifications:", height=300, placeholder="Describe your GenAI/Agentic app features, architecture, and flows...")

    if st.button("Analyze Specs"):
        if spec_input:
            with st.spinner("Analyzing specs for potential vulnerabilities..."):
                prompt = f"""
                Analyze the following application specifications for potential security vulnerabilities.
                Reference the **OWASP Top 10 for LLM Applications** and **MITRE ATLAS** framework.
                
                For each potential risk:
                1. Identify the vulnerability category (e.g., Prompt Injection, Data Leakage).
                2. Explain how it applies to this specific use case.
                3. Suggest specific mitigation strategies.
                
                Application Specs:
                {spec_input}
                """
                response = get_llm_response(prompt)
                st.markdown(response)
        else:
            st.warning("Please enter application specifications first.")

st.sidebar.markdown("---")
st.sidebar.info("Built with Streamlit & Groq (Llama 3)")
