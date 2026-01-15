from Programing_questions.agents_stack import scraping_agent,explaining_agent
from Programing_questions.tasks_new import agentic_ai
from crewai import Crew

if __name__=="__main__":
    tasks=agentic_ai(scraping_agent,explaining_agent)
    crew=Crew(
        agents=[scraping_agent,explaining_agent],
        tasks=tasks,
        verbose=True
    )
    a=crew.kickoff()
    print("❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️")
    print(a)