from crewai import Task

def agentic_ai(scrape,explain):
    task1=Task(
        description="Fetch top python programming questions",
        agent=scrape,
        expected_output="Provide me most likely asked top 10 python programming questions "
    )
    task2=Task(
        description="Convert these questions into simple explanations",
        agent=explain,
        expected_output="A simple explanatyion for each question in plain English"
    )
    return [task1,task2]