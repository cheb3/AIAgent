import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
#may be better to slice the list from 1 and .join all on space, this is how it is in the example solution
if len(sys.argv) == 1:
    print("Error, please provide a prompt")
    sys.exit(1)
response = client.models.generate_content(
    model="gemini-2.0-flash-001", contents=sys.argv[1])
print(response.text)
print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")