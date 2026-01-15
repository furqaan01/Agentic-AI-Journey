from crewai import Agent,LLM
import os
from crewai_tools import SerplyWebSearchTool
from dotenv import load_dotenv
load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")

search_tool=SerplyWebSearchTool()
gemini_llm = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=GEMINI_KEY
)


researcher= Agent(
    name="AI Researcher",
    role="Finds the latest AI-related news from the web.",
    goal="Gather recent and relevant AI news efficiently.",
    backstory=(
        "You are an expert researcher who knows how to search,"
        "extract, and analyze the web results."
    ),
    tools=[search_tool],
    verbose=True,
    llm=gemini_llm
)



writer=Agent(
    name="AI writer",
    role="Writes a clear and concise summary.",
    goal="Summarize the findings from the researcher.",
    backstory=(
        "You take research material and write clean summaries"
        "suited for business and technical people"
    ),
    verbose=True,
    llm=gemini_llm

)
