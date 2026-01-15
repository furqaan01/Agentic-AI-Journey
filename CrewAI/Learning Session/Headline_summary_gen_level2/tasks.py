from crewai import Task

def headline_summarizer(agent1,agent2):
    task1=Task(
        description="Generate a short news headline about Artificial Intelligence.",
        agent=agent1,
        expected_output="One catchy headline."
    )
    task2=Task(
        description="Write a 4–5 line summary of the headline produced above",
        agent=agent2,
        expected_output="A 4–5 line summary."
    )
    return[task1,task2]