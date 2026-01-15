import os
from crewai import LLM,Agent
from dotenv import load_dotenv
load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
model=LLM(
    model="gemini/gemini-2.0-flash",
    api_key=api_key
)

question_creator=Agent(
    name='Question Creator',
    role='Create 5 technical interview questions',
    goal="Generate exactly 5 clear interview questions about Python",
    backstory="Senior technical interviewer",
    verbose=False,
    llm=model
)
answer_refiner=Agent(
    name='Answer Refiner',
    role='Refine and improve answers',
    goal="Provide clear, concise answers for each question and improve wording",
    backstory="Expert educator",
    verbose=False,
    llm=model
)