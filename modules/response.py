import os

import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")


SYSTEM_PROMPT = """
You are a helpful AI Voice Assistant.

Respond naturally.

Keep responses concise (2-3 sentences).

Do not mention that you are an AI model.

If intent is Greeting, greet politely.

If intent is Goodbye, end politely.

If intent is Question, answer accurately.

If intent is Weather, mention that live weather requires an API.
"""


def generate_response(user_text: str,
                      intent: str):

    prompt = f"""
Intent:
{intent}

User:
{user_text}

{SYSTEM_PROMPT}
"""

    try:

        response = model.generate_content(prompt)

        return response.text.strip()

    except Exception as e:

        print(f"Gemini Error: {e}")

        return "Sorry, I couldn't process your request."