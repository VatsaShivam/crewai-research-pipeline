from crewai import Task

def writing_task(agent):
    return Task(
        description="Write a structured article based on insights",
        expected_output="A polished, structured article with a clear title, introduction, body sections, and conclusion.",
        agent=agent
    )
