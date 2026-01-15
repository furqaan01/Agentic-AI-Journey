import os
from crewai import Agent, LLM
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

model = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=api_key
)

project_manager = Agent(
    name="Project Manager",
    role="Manager",
    goal="Fully delegate tasks and produce final output",
    backstory="Senior orchestrator who only delegates work.",
    verbose=True,
    allow_delegation=True,
    llm=model
)

concept_researcher = Agent(
    name="Concept Researcher",
    role="Researcher",
    goal="Research clearly and concisely",
    backstory="Expert researcher",
    verbose=True,
    llm=model
)

tutor_agent = Agent(
    name="Tutor Agent",
    role="Tutor",
    goal="Convert research into tutorial",
    backstory="Expert educator",
    verbose=True,
    llm=model
)
