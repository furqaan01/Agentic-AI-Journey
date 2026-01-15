from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool
import os
from dotenv import load_dotenv
load_dotenv()
#Load model
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",
                           api_key=os.getenv("GEMINI_API_KEY"))
#Prompt template
prompt=ChatPromptTemplate.from_template(
    "Explain {topic} in a simple 4 summarized bullet points."
)

#Agent Creation
@tool
def add(x:int,y:int)->int:
    sum=x+y
    return sum
#Output Parsing
OutputParsing=StrOutputParser()    
#creating chain using LCEL
chain=prompt|llm|OutputParsing
#LLM call
print(chain.invoke({"topic":input("Please give your topic: ")}))
