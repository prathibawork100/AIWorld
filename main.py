
import os
from pathlib import Path
from time import time

from crewai import Crew
from agents import thinker1
from tasks import conflict_task
 
from openai import RateLimitError


BASE_DIR = Path(__file__).resolve().parent
storage_dir = os.getenv("CREWAI_STORAGE_DIR", ".crewai_memory")
os.environ["CREWAI_STORAGE_DIR"] = str(BASE_DIR / storage_dir)

# Define the Crew with agents and tasks
crew = Crew(
    agents=[thinker1],
    tasks=[conflict_task],
    memory=False,
    verbose=False,
    tracing=os.getenv("CREWAI_TRACING_ENABLED", False)   # ← enable tracing here
)


def safe_kickoff(crew, inputs):
    while True:
        try:
            return crew.kickoff(inputs=inputs)
        except RateLimitError:
            time.sleep(10)  # wait 10 seconds then retry

            
result = safe_kickoff(crew, {"text": "Alice says 3 PM, Bob says 4 PM"  })
print(result)