from crewai import Task

from agents import thinker1

# Define a task with a description and expected output
conflict_task = Task(
    description=(
        "Find if there are any conflicting statement / information in text. \n Text : \n{text}"
    ),
    expected_output="Respond with 'conflict' / 'no conflict'",
    agent=thinker1, 
)