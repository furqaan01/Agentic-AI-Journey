from crewai import Crew
from agents import researcher,writer
from tasks import create_tasks

if __name__=="__main__":
    tasks=create_tasks(researcher,writer)

    crew=Crew(
        agents=[researcher,writer],
        tasks=tasks,
        verbose=True
    )
    result=crew.kickoff()
    print("\n\n========Final Output ========\n")
    print(result)