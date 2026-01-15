from crewai import LLM,Agent
import os
from crewai_tools import SerplyWebSearchTool
from dotenv import load_dotenv
load_dotenv()
serply=SerplyWebSearchTool()

api_key=os.getenv("GEMINI_API_KEY")
model=LLM(
          model="gemini/gemini-2.0-flash",
          api_key=api_key
)

headline_generator=Agent(
    name="Headline Generator",
    role="Create short headlines",
    goal="Generate the best headline for any topic",
    backstory="Expert news headline writer",
    tools=[serply],
    verbose=True,
    llm=model
)
summary_writer=Agent(
    name="Summary Writer",
    role="Write summary based on the headline",
    goal="Write a 4–5 line summary",
    backstory="Professional news summarizer",
    verbose=True,
    llm=model
)