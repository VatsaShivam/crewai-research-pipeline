from crewai import Task

def review_task(agent):
    return Task(
        description="Review and improve the final content",
        expected_output="A final revised version of the article with improved clarity, accuracy, and flow.",
        output_file="outputs/final_article.md",
        create_directory=True,
        agent=agent
    )
