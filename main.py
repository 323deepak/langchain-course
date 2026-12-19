from dotenv import load_dotenv

load_dotenv()

from typing import List
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

class Source(BaseModel):
    """Schema for source used by the agent"""

    url: str = Field(description="URL of the source")

class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="Answer provided by the agent to the query")
    sources: List[Source] = Field(default_factory=list, description="List of sources used to generate the answer")

# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches ove rthe internet
#     Args:
#         query: The query to search for

#     Returns:
#         The search result as a string
#     """

#     print(f"Searching for: {query}")
#     # return f"Today on 17th Dec Delhi temperature at 12:30PM is 12°C"
#     return tavily.search(query)

llm = ChatGoogleGenerativeAI(temperature = 0,model="gemini-3.5-flash-lite")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":[HumanMessage(content="What is the weather in Delhi?")]})
    print(result)
    print(result["messages"][-1].text)

if __name__ == "__main__":
    main()





