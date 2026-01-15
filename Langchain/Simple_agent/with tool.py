from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import Tool
from langchain.agents import AgentType,initialize_agent
from dotenv import load_dotenv
import os
load_dotenv()

llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")

)
def calculator(query):
    return eval(query)

calc_tool=Tool(
    name="calculator",
    func=calculator,
    description="Useful form mathematical computations"
)

agent=initialize_agent(
    tools=[calc_tool],
    llm=llm,
    verbose=True,
    agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    handle_parsing_errors=True
)
print(agent.invoke({"input:What is mongodb in 2 lines"}))