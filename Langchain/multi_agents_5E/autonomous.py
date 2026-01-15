import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import Tool
from duckduckgo_search import DDGS
from langchain.agents import AgentType, initialize_agent
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)

# ------------------ PLANNER -------------------
def planner(query: str):
    prompt = f"""
You are the PLANNER AGENT.

Break the user query into 3–6 subtasks.
Return ONLY the list, nothing else.

User query:
{query}
"""
    return llm.invoke(prompt).content


planner_tool = Tool(
    name="Planner",
    func=planner,
    description="Breaks task into subtasks"
)

# ------------------ WEB SEARCH -------------------
def web_search(query: str):
    with DDGS() as ddgs:
        return ddgs.text(query, max_results=3)


search_tool = Tool(
    name="WebSearch",
    func=web_search,
    description="Useful for searching the web"
)

# ------------------ CALCULATOR -------------------
def calc(expr: str):
    try:
        return str(eval(expr))
    except:
        return "Invalid math expression"


calc_tool = Tool(
    name="Calculator",
    func=calc,
    description="Useful for math expressions like '2+2*10'"
)

# ------------------ SUMMARIZER -------------------
def summarizer(text: str):
    words = text.split()
    if len(words) > 20:
        return " ".join(words[:20]) + "... (summary)"
    return text


summarizer_tool = Tool(
    name="Summarizer",
    func=summarizer,
    description="Simple custom summarizer"
)

# ------------------ WRITER -------------------
def writer(research_output: str):
    prompt = f"""
You are the WRITER AGENT.
Write a clean explanation using the research below:

RESEARCH:
{research_output}

Return a well-written explanation.
"""
    return llm.invoke(prompt).content


writer_tool = Tool(
    name="Writer",
    func=writer,
    description="Turns research into a good explanation"
)

# ------------------ CRITIC + REFINER -------------------
def critic_refiner(writer_output: str):
    prompt = f"""
You are the CRITIC AGENT.

1. Evaluate the text
2. List issues
3. Produce an improved version

TEXT:
{writer_output}

Return ONLY the improved version.
"""
    return llm.invoke(prompt).content


critic_refiner_tool = Tool(
    name="CriticRefiner",
    func=critic_refiner,
    description="Critiques and refines text"
)

# ------------------ FINALIZER -------------------
def finalizer(text: str):
    prompt = f"""
You are the FINALIZER AGENT.
Rewrite the text into a polished, production-ready answer.

TEXT:
{text}
"""
    return llm.invoke(prompt).content


finalizer_tool = Tool(
    name="Finalizer",
    func=finalizer,
    description="Produces final polished output"
)

# ------------------ MASTER AGENT -------------------
agent = initialize_agent(
    tools=[
        planner_tool,
        search_tool,
        calc_tool,
        summarizer_tool,
        writer_tool,
        critic_refiner_tool,
        finalizer_tool
    ],
    llm=llm,
    verbose=True,
    agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    handle_parsing_errors=True,
    max_iterations=4
)

agent.invoke("Compare ChatGPT, Gemini, and Claude")
