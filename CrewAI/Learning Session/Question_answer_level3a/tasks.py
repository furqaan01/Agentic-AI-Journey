from crewai import Task
def collabrative(agent1,agent2):
    task1=Task(
        description="Create 5 interview questions about Python.",
        agent = agent1, 
        expected_output="Exactly 5 questions."
    )
    task2=Task(
        description="Read the 5 questions above and answer each one with a brief, clear explanation. Improve any unclear question wording before answering.",
        agent = agent2 ,
        expected_output= "5 short answers, each 1-2 sentences."

    )
    return [task1,task2]