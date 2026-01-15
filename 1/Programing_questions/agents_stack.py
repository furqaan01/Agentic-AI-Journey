from crewai import Agent,LLM
import os
from crewai_tools import SerplyWebSearchTool
from dotenv import load_dotenv
load_dotenv()

GEMINI_KEY=os.getenv("GEMINI_API_KEY")
scraper=SerplyWebSearchTool()
get_llm=LLM(
    model="gemini/gemini-2.0-flash",
    api_key=GEMINI_KEY
)

scraping_agent=Agent(
    name="StackOverflow Scraper",
    role="You are a scraping agent",
    goal="Fetch top python programing questions",
    backstory="You are a person with over 10 years of experience in scraping out important and most liekly asked questions from python programming language",
    tools=[scraper],
    verbose=True,
    llm=get_llm
)
explaining_agent=Agent(
    name="Explaining programing questions",
    role="You are a teacher/simplifer of programing questions",
    goal="Turn questions into easy explanations",
    backstory="You are a person with over 10 years of experience in making technical topics easy",
    verbose=True,
    llm=get_llm
)

