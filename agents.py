
import os

from crewai import Agent
from crewai.llm import LLM
from dotenv import load_dotenv

load_dotenv()
model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4.1-mini")
print ("Model:", model)
key = os.getenv("OPENROUTER_API_KEY")   
print("Key present?", bool(key))
 

for k, v in os.environ.items():
    if k.startswith("OPENROUTER_"):
        print(k, "=", v if k != "OPENROUTER_API_KEY" else "***hidden***")
        
llm = LLM(
    model=model,
    api_key=os.getenv("MY_OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7,
    max_tokens=4000,
    timeout=120,
)

# Define your agent with OpenAI LLM
thinker1 = Agent(
    role="Critical Thinker",
    goal="Analyse the text and identify if any conflicting information within",
    llm=llm,
    backstory=(
        "You are a critical thinker who understands details very well and expert negotiator. \
        You can identify conflicting statements, information in given text"
    ),
)