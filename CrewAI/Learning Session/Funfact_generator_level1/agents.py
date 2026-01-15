import os
from crewai import Agent,LLM
from dotenv import load_dotenv
load_dotenv()

API_KEY=os.getenv("GEMINI_API_KEY")
model=LLM(
    model="gemini/gemini-2.0-flash",
    api_key=API_KEY
)

funfact_agent=Agent(
    name="Fun Fact Generator",
    role="Share suprising fun facts",
    goal="Give exactly 3 fun facts about any topic",
    backstory="Expert science communicator who shares fun facts in a playful style",
    verbose=True,
    llm=model
)