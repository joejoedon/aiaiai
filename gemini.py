from google import genai
from google.genai.types import HttpOptions
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(http_options=HttpOptions(api_version="v1"))
from langsmith import traceable

@traceable(name="aiaiai")
def run_agent(question:str):
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=question,
    )
    print(response.text)

if __name__ == "__main__":
    run_agent("What is the capital of France?")


    