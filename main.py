import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("API_KEY"))

question= input("whats the question?")
answer = client.responses.create(model="", input=question)
print(answer.output_text)