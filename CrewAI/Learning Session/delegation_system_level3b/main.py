from crewai import Crew
from agents import project_manager, concept_researcher, tutor_agent
from tasks import delegation_flow

topic = input("Enter topic: ")

crew = Crew(
    agents=[project_manager, concept_researcher, tutor_agent],
    tasks=delegation_flow(project_manager,concept_researcher,tutor_agent,topic=topic),
    verbose=True
)

print("\n================ FINAL OUTPUT ================\n")
print(crew.kickoff())
