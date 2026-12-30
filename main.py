from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from tools import search_tool, wiki_tool, save_to_txtfin
import uuid

load_dotenv()
class ResearchResponse(BaseModel):
    topic:str
    summary:str
    sources:list[str]
    tools_used:list[str]
#laoding model to feed to agent
llm = ChatOpenAI(model="gpt-4o-mini")




tools =[search_tool,wiki_tool, save_to_txt]
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a research assistant that will help generate a research paper. Answer the user query and use necessary tools.",
    response_format=ResearchResponse,  
)
query = input("What can i help you research? ")
raw_response = agent.invoke({
    "messages":[{"role":"user","content":query}]
    
    })
structured: ResearchResponse = raw_response["structured_response"]
print(structured)
print("Topic:", structured.topic)
print("Summary:", structured.summary)

