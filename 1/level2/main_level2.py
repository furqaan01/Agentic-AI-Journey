from tasks_level2 import customtools
from agents_level2 import read_agent,count_agent
from crewai import Crew

if __name__=="__main__":
  tasks=customtools(read_agent,count_agent)
  crew=Crew(
    agents=[read_agent,count_agent],
    tasks=tasks,
    verbose=True
  )
  a=crew.kickoff()
  print(a)