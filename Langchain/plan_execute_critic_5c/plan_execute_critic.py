# import os 
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain.tools import Tool
# from langchain.agents import AgentType,initialize_agent
# from dotenv import load_dotenv
# load_dotenv()

# llm=ChatGoogleGenerativeAI(
#     model="gemini-2.5-flash",
#     api_key=os.getenv("GEMINI_API_KEY")
# )


# def fake_search(query: str):
#     """Mock search tool — behaves like a small search engine."""
#     return f"🔍 Search Results: Pretend I searched the web for: {query}"

# def bullet_formatter(text: str):
#     """Converts long text → clean bullet points."""
#     points = text.split(".")
#     bullets = "\n".join([f"• {p.strip()}" for p in points if p.strip()])
#     return bullets


# search_tool = Tool(
#     name="Search Tool",
#     func=fake_search,
#     description="Useful for searching information"
# )

# bullet_tool = Tool(
#     name="Formatter Tool",
#     func=bullet_formatter,
#     description="Converts text into bullet points"
# )

# def generate_plan(query:str):
#     planner_prompt=f'''
#                         You are a plan generator.
#                         Break the following user goal into 3-6 steps.
#                         Output onlya number list of steps
#                         Goal:
#                         {query}
#                         '''    
#     print(llm.invoke(planner_prompt))
#     return llm.invoke(planner_prompt)


# def execute_step(step:str):
#     print(f"\n===Executing step:{step} ===\n")
#     executor=initialize_agent(
#         llm=llm,
#         verbose=True,
#         agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
#         tools=[search_tool,bullet_tool],
#         handle_parsing_errors=True
#     )
#     return executor.invoke(step)


# def critic_review(text: str):
#     critic_prompt = f"""
# Review the following content for clarity, accuracy, and flow.
# Improve it and return a polished FINAL version.

# Content:
# {text}
#     """
#     return llm.invoke(critic_prompt)



# if __name__ == "__main__":
#     query = "Create a 3-slide presentation about Large Language Models."

#     print("\n📌 USER QUERY:", query)

#     # --- Step 1: PLAN ---
#     plan = generate_plan(query)
#     print("\n🧠 PLAN GENERATED:\n", plan)
#     plan_text = plan.content   
#     steps = [s for s in plan_text.split("\n") if s.strip()]

#     # --- Step 2: EXECUTE ---
#     outputs = []
#     for step in steps:
#         result = execute_step(step)
#         outputs.append(str(result))

#     merged_output = "\n\n".join(outputs)

#     # --- Step 3: CRITIC ---
#     final_answer = critic_review(merged_output)

#     print("\n\n🎯 FINAL OUTPUT AFTER CRITIC:\n")
#     print(final_answer)
    


import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import Tool
from langchain.agents import AgentType,initialize_agent
from duckduckgo_search import DDGS
from dotenv import load_dotenv
load_dotenv()

llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)


def web_search(query:str):
    with DDGS() as ddgs:
        results=ddgs.text(query,max_results=3)
        return results
def math(query:str):
    return eval(query)

web_tool=Tool(
    name="Web search",
    func=web_search,
    description="Used for better web searching for queries"
)

calc_tool=Tool(
    name="Calculator",
    func=math,
    description="Used for faster calculation"
)

def planner(query:str):
    prompt=f'''
    Your task is to break the user goal into the 3-6 sub tasks
    You will be returning only the list of subtasks for the user goal
    Goal:{query}

'''
    return llm.invoke(prompt)

def executor(subtasks):
    execute=initialize_agent(
        llm=llm,
        verbose=True,
        agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
        tools=[web_tool,calc_tool],
        handle_parsing_errors=True
    )
    return execute.invoke(subtasks)

def critic(query:str):
        critic_prompt = f"""
    Review the following content for clarity, accuracy, and flow.
    Improve it and return a polished FINAL version.

    Content:
    {query}
        """
        return llm.invoke(critic_prompt)

if __name__=="__main__":
    query="Explain what is RAG in 2 lines"

    a=planner(query)
    print("\n🧠 PLAN GENERATED:\n", a)
    plan_text =a.content   
    steps = [s for s in plan_text.split("\n") if s.strip()]

    outputs=[]
    for step in steps:
        a=executor(step)
        outputs.append(a)
    merged_output = "\n\n".join(outputs)    
    final_answer = critic(merged_output)

    print("\n\n🎯 FINAL OUTPUT AFTER CRITIC:\n")
    print(final_answer)