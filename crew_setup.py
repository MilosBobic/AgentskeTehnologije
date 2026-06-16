from dotenv import load_dotenv
load_dotenv()

import os
from crewai import Agent, Task, Crew, LLM, Process
from agents import create_agents
from tasks import create_tasks


llm = LLM(
    model="gemini/gemini-3.5-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

summary_agent, quiz_agent, flashcard_agent, planner_agent, coordinator_agent = create_agents(llm)


def pokreni_crew(text, days):

    tasks = create_tasks(
        text,
        days,
        summary_agent,
        quiz_agent,
        flashcard_agent,
        planner_agent
    )

    crew = Crew(
        agents=[
            summary_agent,
            quiz_agent,
            flashcard_agent,
            planner_agent
        ],
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    return crew.kickoff()