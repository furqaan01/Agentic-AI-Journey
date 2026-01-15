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
    role="Break topic into sub-tasks and orchestrate workflow",
    goal="Divide the topic into subtasks and coordinate agents",
    backstory="A senior orchestrator who knows how to delegate perfectly",
    verbose=True,
    llm=model
)

concept_researcher = Agent(
    name="Concept Researcher",
    role="Research complex concepts",
    goal="Provide clear and accurate research",
    backstory="Expert technical researcher",
    verbose=True,
    llm=model
)


tutor_agent = Agent(
    name="Tutor Agent",
    role="Simplify and teach",
    goal="Convert research into an easy tutorial",
    backstory="Elite educator with clean explanation skills",
    verbose=True,
    llm=model
)
