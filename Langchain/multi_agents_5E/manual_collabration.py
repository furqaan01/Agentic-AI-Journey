import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import Tool
from dotenv import load_dotenv
from langchain.agents import AgentType,initialize_agent
load_dotenv()

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",
                           api_key=os.getenv("GOOGLE_API_KEY"))


def researcher(query:str):
    prompt=f"""
        You are a professional user who will be researching about the topic and return:
        1. A small description about the research query
        2. One advantage about the research
        3. One disadvantage about the research 
        Research topic:
        {query}

"""
    return llm.invoke(prompt)


def writer(query:str):
    prompt=f"""
        You are a professional writer who will be sumarizing efficently the research notes in simple words with following rules:
        1. Only one line exaplanation about the summary
        2. Bullet point explanation
        Writing topic:
        {query}

"""
    return llm.invoke(prompt)

def token(query:str):
    prompt=f"""
        You are token counter:
        return me only the numeric value of tokens like 36 tokens and all
        {query}

"""
    return llm.invoke(prompt)



if __name__=="__main__":
    question="Tell me about LLMs and thn also return me the token size of output "
    a=researcher(question)
    b=writer(a)
    print(b)
    c=token(b)
    print(c)

