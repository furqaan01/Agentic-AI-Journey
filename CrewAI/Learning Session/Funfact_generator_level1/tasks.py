from crewai import Task

def funfact(agent):
    new_task=Task(
        description="Give 3 fun facts about space",
        agent=agent,
        expected_output="Three small bullet pointed fun facts"
    )
    return [new_task]