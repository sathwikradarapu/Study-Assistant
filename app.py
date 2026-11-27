import os

from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from google import genai
client=genai.Client(api_key=GEMINI_API_KEY)

def study_assistant(user_prompt):
    response=client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=user_prompt
    )
    return response

user_prompt="Explain Generative AI"
output=study_assistant(user_prompt)
print(output.text)