from crewai import Crew
from agents import project_manager, concept_researcher, tutor_agent
from tasks import autonomous_task

topic = input("Enter topic: ")

crew = Crew(
    agents=[project_manager, concept_researcher, tutor_agent],
    tasks=[autonomous_task(project_manager, topic)],
    verbose=True
)

print("\n================ FINAL OUTPUT ================\n")
print(crew.kickoff())
