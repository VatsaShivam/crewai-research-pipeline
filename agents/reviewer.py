from crewai import Agent
from config import settings

def create_reviewer():
    return Agent(
        role="Quality Reviewer",
        goal="Ensure accuracy and clarity",
        backstory="Expert editor",
        verbose=True,
        llm=settings.create_llm()
    )
