from crewai import Crew 
from agents import headline_generator,summary_writer
from tasks import headline_summarizer

if __name__=="__main__":
    tasks=headline_summarizer(headline_generator,summary_writer)
    crew=Crew(
        agents=[headline_generator,summary_writer],
        tasks=tasks,
        verbose=True
    )
    result=crew.kickoff()
    print("-----------------------------------------------------------------------")
    print(result)