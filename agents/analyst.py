from crewai import Agent
from config import settings

def create_analyst():
    return Agent(
        role="Data Analyst",
        goal="Analyze and extract insights",
        backstory="Expert in breaking down complex info",
        verbose=True,
        llm=settings.create_llm()
    )
