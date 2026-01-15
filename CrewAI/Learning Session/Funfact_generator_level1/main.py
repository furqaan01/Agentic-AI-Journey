from agents import funfact_agent
from tasks import funfact
from crewai import Crew

if __name__=="__main__":
    tasks=[funfact(funfact_agent)]

    crew=Crew(
        agents=[funfact_agent],
        tasks=tasks,
        verbose=True
    )
    print(crew.kickoff())