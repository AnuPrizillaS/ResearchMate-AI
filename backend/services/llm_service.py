
import time
from google import genai

from backend.config import GEMINI_API_KEY, MODEL_NAME

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(prompt: str) -> str:
    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            return response.text or "No response was generated."

        except Exception as error:
            error_message = str(error)

            print("Gemini API Error:", error_message)

            if "503" in error_message or "429" in error_message:
                if attempt < max_attempts - 1:
                    wait_time = 5 * (attempt + 1)

                    print(
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)
                    continue

            return "Gemini is temporarily unavailable. Please try again later."

    return "Sorry, I couldn't generate a response."
