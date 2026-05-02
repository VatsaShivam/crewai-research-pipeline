from crewai import Task

def research_task(agent, topic):
    return Task(
        description=f"Research the topic: {topic}",
        expected_output="A concise research brief with the most important findings, examples, and source considerations.",
        agent=agent
    )
