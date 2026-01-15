import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool
from ddgs import DDGS

load_dotenv()


# ----------------------------
# 1. LLM
# ----------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)


# ----------------------------
# 2. TOOLS
# ----------------------------

# Tool 1: Web Search
def web_search(query: str):
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=2)
        return results

web_tool = Tool(
    name="WebSearch",
    func=web_search,
    description="Use this tool to search the web."
)


# Tool 2: Calculator
def calculator(expr: str):
    try:
        return str(eval(expr))
    except:
        return "Error evaluating expression."

calc_tool = Tool(
    name="Calculator",
    func=calculator,
    description="Perform math calculations."
)


# ----------------------------
# 3. REACT AGENT (multi-step)
# ----------------------------
agent = initialize_agent(
    tools=[web_tool, calc_tool],
    llm=llm,
    verbose=True,                      # <-- shows Thoughts, Actions, Observations
    agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    handle_parsing_errors=True,
    max_iterations=4
)


# ----------------------------
# 4. RUN AN AUTOMATIC MULTI-STEP QUERY
# ----------------------------
query = "Search population of India, divide it by 2, and tell me the number."

print("\n================ FINAL ANSWER ================\n")
print(agent.invoke(query))



