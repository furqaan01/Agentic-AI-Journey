from crewai import Task
def create_tasks(research,write):
    research_task=Task(
        description="Search for the latest news in Artificial Intelligence",
        agent=research,
        expected_output="A list of  important AI news items"
    )
    summary_task=Task(
        description="Write a clean summary of AI news found by the researcher",
        agent=write,
        expected_output="A 3-4 paragraph summary of AI news."
    )
    return [research_task,summary_task]