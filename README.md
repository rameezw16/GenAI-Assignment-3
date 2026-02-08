# LLM Security Helper App 🛡️

A Streamlit-based application designed to assist developers in identifying security vulnerabilities in code and application specifications. Initially built with Google Gemini, it now utilizes the **Groq API** (powered by `llama-3.3-70b-versatile`) for high-performance analysis.

## Features

### 1. 💻 Code Security Fixer
- Analyzes code snippets for security vulnerabilities (e.g., SQL Injection, XSS, Hardcoded Secrets).
- Provides detailed explanations of risks.
- Suggests secure code fixes.

### 2. 📋 App Spec Vulnerability Scanner
- Scans application specifications and architecture descriptions.
- Identifies potential risks based on **OWASP Top 10 for LLMs** and **MITRE ATLAS** frameworks.
- Recommends mitigation strategies.

## Prerequisites

- Python 3.8 or higher
- Currently supported LLM Provider: **Groq** (Free tier available)

## Installation

1.  **Clone the Repository**
    ```bash
    git clone <repository-url>
    cd GenAI-Assignment-3
    ```

2.  **Create a Virtual Environment (Optional but Recommended)**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  Create a `.env` file in the root directory.
2.  Add your **Groq API Key**:
    ```ini
    GROQ_API_KEY=your_groq_api_key_here
    ```
    *(You can get a free API key from [console.groq.com](https://console.groq.com/keys))*

## Usage

1.  **Run the Streamlit App**
    ```bash
    streamlit run app.py
    ```

2.  The application will open in your default browser at `http://localhost:8501`.

3.  Use the sidebar to switch between "Code Security Fixer" and "App Spec Vulnerability Scanner".

## Project Structure

- `app.py`: Main application code (Streamlit UI + Groq Logic).
- `requirements.txt`: Python dependencies.
- `.env`: API Key storage (Ensure this is in your `.gitignore`).
- `test_api.py`: Script to verify API connectivity.
