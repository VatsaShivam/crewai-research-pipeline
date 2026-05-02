from crewai import Agent
from config import settings

def create_researcher():
    return Agent(
        role="Senior Researcher",
        goal="Find accurate and detailed information",
        backstory="Expert in gathering reliable data",
        verbose=True,
        llm=settings.create_llm()
    )
