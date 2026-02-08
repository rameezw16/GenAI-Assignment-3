import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_api():
    with open("api_test_log.txt", "w", encoding="utf-8") as f:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            f.write("Error: GROQ_API_KEY not found in .env file.\n")
            return

        f.write(f"API Key found: {api_key[:5]}...{api_key[-5:]}\n")

        try:
            client = Groq(api_key=api_key)
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": "Hello, can you hear me? Reply with 'Yes, I am online'.",
                    }
                ],
                model="llama-3.3-70b-versatile",
            )
            response = chat_completion.choices[0].message.content
            f.write(f"API Response: {response}\n")
            f.write("API Connectivity Verified!\n")
        except Exception as e:
            f.write(f"API Connection Failed: {e}\n")

if __name__ == "__main__":
    test_api()
