from crewai import Task

def analysis_task(agent):
    return Task(
        description="Analyze the research and extract key insights",
        expected_output="A prioritized list of key insights, patterns, risks, and opportunities from the research.",
        agent=agent
    )
