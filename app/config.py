import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)
api_key=os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("GROQ API key is missing. Check your .env configuration.")
client=Groq(api_key=api_key)
MODEL="openai/gpt-oss-120b"
if __name__ == "__main__":
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": "Say 'Config works!' in 2 words."}
        ],
    )
    print(response.choices[0].message.content)