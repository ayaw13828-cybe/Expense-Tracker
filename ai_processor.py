import os
import json
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)


SYSTEM_PROMPT = """
You are an AI expense extraction assistant.

Extract expenses from Arabic or English messages
and receipt images.

Return JSON with this structure:

{
    "expenses": [
        {
            "category": "Fuel",
            "amount": 120,
            "currency": "EGP",
            "description": "Fuel",
            "amount_is_clear": true
        }
    ],
    "clarification_question": "",
    "processing_note": ""
}

Rules:

1. Extract all expenses.
2. Never guess an amount.
3. If the amount is missing or unclear,
   return null.
4. Support Arabic and English.
5. Categories:
   Fuel, Parking, Spare Parts, Meals, Other.
6. Ask the user to clarify unclear amounts.
7. Return JSON only.
"""


def get_client():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("API Key is missing!")

    return genai.Client(api_key=api_key)


def process_expense(message, images=None):

    client = get_client()

    contents = [
        SYSTEM_PROMPT,
        message or "Please extract expenses from the receipt."
    ]

    if images:

        for image in images:

            contents.append(
                types.Part.from_bytes(
                    data=image.getvalue(),
                    mime_type=image.type
                )
            )

    for attempt in range(3):

        try:

            response = client.models.generate_content(

                model=MODEL_NAME,

                contents=contents,

                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0
                )

            )

            result = json.loads(response.text)

            if not isinstance(result, dict):
                raise ValueError("Invalid AI response")

            if not isinstance(result.get("expenses"), list):
                raise ValueError("Missing expenses list")

            return result

        except Exception:

            if attempt == 2:
                raise

            time.sleep(2)