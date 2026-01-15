import os
from crewai import Agent, LLM
from crewai.tools import tool
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

language_model = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=api_key
)

@tool
def read_file(file_path: str) -> str:
    """Reads a text file from the given file path and returns its full content."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

@tool
def count_words(file_content: str) -> int:
    """Counts the total number of words in the given text."""
    return len(file_content.split())

read_agent = Agent(
    name="Read file",
    role="Read the file efficiently",
    goal="Provide me all the content of the file",
    backstory="You are an expert in reading data from files and understanding their structure.",
    tools=[read_file],
    verbose=True,
    llm=language_model
)

count_agent = Agent(
    name="Count words",
    role="Count the words",
    goal="Give me numerical integer value of total words",
    backstory="You specialize in analyzing text and extracting numerical insights like word counts.",
    tools=[count_words],
    verbose=True,
    llm=language_model
)
