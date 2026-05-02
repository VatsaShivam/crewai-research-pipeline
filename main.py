import os
from pathlib import Path


storage_root = Path(__file__).resolve().parent / ".crewai"
storage_root.mkdir(exist_ok=True)
os.environ["CREWAI_STORAGE_DIR"] = str(storage_root)
os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")

from crewai import Crew


if hasattr(__import__("sys").stdout, "reconfigure"):
    __import__("sys").stdout.reconfigure(encoding="utf-8")
    __import__("sys").stderr.reconfigure(encoding="utf-8")

from agents.researcher import create_researcher
from agents.analyst import create_analyst
from agents.writer import create_writer
from agents.reviewer import create_reviewer

from tasks.research_task import research_task
from tasks.analysis_task import analysis_task
from tasks.writing_task import writing_task
from tasks.review_task import review_task


def run():
    topic = "AI trends in 2026"

    researcher = create_researcher()
    analyst = create_analyst()
    writer = create_writer()
    reviewer = create_reviewer()

    tasks = [
        research_task(researcher, topic),
        analysis_task(analyst),
        writing_task(writer),
        review_task(reviewer)
    ]

    crew = Crew(
        agents=[researcher, analyst, writer, reviewer],
        tasks=tasks,
        verbose=True
    )

    result = crew.kickoff()
    print("\nFINAL OUTPUT:\n", result)


if __name__ == "__main__":
    run()
