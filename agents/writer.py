from crewai import Agent
from config import settings

def create_writer():
    return Agent(
        role="Content Writer",
        goal="Write clear and engaging content",
        backstory="Professional writer",
        verbose=True,
        llm=settings.create_llm()
    )
