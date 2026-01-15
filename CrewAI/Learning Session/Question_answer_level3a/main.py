from crewai import Crew
from agents import question_creator,answer_refiner
from tasks import collabrative

if __name__=="__main__":
    tasks=collabrative(question_creator,answer_refiner)
    crew=Crew(
        agents=[question_creator,answer_refiner],
        tasks=tasks,
        verbose=False
    )
    print("________________________________________________________________________")
    print(crew.kickoff())