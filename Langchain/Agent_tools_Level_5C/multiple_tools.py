import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import Tool
from langchain.agents import AgentType,initialize_agent
from dotenv import load_dotenv
load_dotenv()


llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
)


def custom_summarizer(text: str):
    a=llm.invoke(f"Summarize it {text}")
    return a

def word_counter(text: str):
    words = text.split()
    num_words = len(words)
    num_chars = len(text)

    return f"Words: {num_words}, Characters: {num_chars}"

summarizer_tool=Tool(
    name="Text Summarizer",
    func=custom_summarizer,
    description="Useful for summarization of text"

)
word_counter_tool=Tool(
    name="Word counter tool",
    func=word_counter,
    description="Counts the number of words and charaters"

)
agent=initialize_agent(
    tools=[summarizer_tool,word_counter_tool],
    llm=llm,
    verbose=True,
    agent=AgentType.CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    handle_parsing_errors=True
)


print(agent.invoke("Summarize 'My name is Furkan ,I live at habak ,I am 23 years old workin as a AI Developer in my company from last 4 years,the comapany name is Aseef IT holding co.'"))