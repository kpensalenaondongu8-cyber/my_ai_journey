import os
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
import json


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Missing API key!")


client  = genai.Client(api_key=api_key,
        http_options=types.HttpOptions(timeout=15_000),
                                      )


def classify_tickets(cust_message):
    results = []

    for msg in cust_message:
        prompt = f"""
        Classify this customer support message into a JSON object with  exactly three keys:
        - "category": one of ["billing", "shipping", "technical", "general"]
        -"urgency": one of ["low", "medium", "high"]
        -"summary": a clear one-line summary of the issue

        Customer  message: "{msg}"
        """
        try:
            response = client.models.generate_content(
                model = "gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type= "application/json",
                    temperature=0.1
                ),
            )     
            ticket_data = json.loads(response.text)
            ticket_data["original_message"] = msg
            results.append(ticket_data)
        except json.JSONDecodeError:
            print(f"[Error] Invalid Json returned for message: {msg}")
        except errors.APIError as e:
            print(f"[Api Error] Failed on message '{msg}': {e.message}")
        except Exception as e:
            print(f"[Timeout/Unexpected Error] Failed on message '{msg}': {e}")  
    return results                    


if __name__ == "__main__":
    sample_messages = [
        "MY PACKAGE STILL ISNT HERE ITS BEEN 2 WEEKS!!",
        "Hey, I was charged twice for my subscription this month, please fix.",
        "The app crashes every time I click on my profile picture.",
        "Do you guys deliver to Otukpo on weekends?",
    ]

    classified = classify_tickets(sample_messages)
    print(json.dumps(classified, indent=2))
