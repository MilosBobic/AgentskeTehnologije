from crewai import Agent

def create_agents(llm):

    summary_agent = Agent(
        role="Summary Expert",
        goal="Create concise summaries of study materials",
        backstory="You are an expert at summarizing academic content.",
        verbose=True,
        llm=llm
    )

    quiz_agent = Agent(
        role="Quiz Generator",
        goal="Generate study questions with answers",
        backstory="You create educational quizzes.",
        verbose=True,
        llm=llm
    )

    flashcard_agent = Agent(
        role="Flashcard Creator",
        goal="Create flashcards from study material",
        backstory="You create efficient flashcards for memorization.",
        verbose=True,
        llm=llm
    )

    planner_agent = Agent(
        role="Study Planner",
        goal="Create study schedules",
        backstory="You organize study plans efficiently.",
        verbose=True,
        llm=llm
    )

    coordinator_agent = Agent(
        role="Coordinator",
        goal="Coordinate all agents",
        backstory="You manage educational workflows.",
        verbose=True,
        llm=llm
    )

    return summary_agent, quiz_agent, flashcard_agent, planner_agent, coordinator_agent