from dotenv import load_dotenv
import os

load_dotenv()
if (os.environ['OPENAI_API_KEY'] == None):
    print("LLM API key not found")


