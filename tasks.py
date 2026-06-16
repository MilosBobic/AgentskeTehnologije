from crewai import Task

def create_tasks(
    text,
    days,
    summary_agent,
    quiz_agent,
    flashcard_agent,
    planner_agent
):

    summary_task = Task(
        description=f"""
        Summarize the following study material:

        {text}
        """,
        expected_output="A concise summary.",
        agent=summary_agent
    )

    quiz_task = Task(
        description=f"""
        Create 10 questions with answers from:

        {text}
        """,
        expected_output="Quiz questions and answers.",
        agent=quiz_agent
    )

    flashcard_task = Task(
        description=f"""
        Create flashcards from:

        {text}
        """,
        expected_output="Flashcards.",
        agent=flashcard_agent
    )

    planner_task = Task(
        description=f"""
        Create a {days}-day study plan from:

        {text}
        """,
        expected_output="Study plan.",
        agent=planner_agent
    )

    return [
        summary_task,
        quiz_task,
        flashcard_task,
        planner_task
    ]