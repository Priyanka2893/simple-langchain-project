from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """
#     Tool that search over the internet and returns relevant information based on the query.
#     Args:        
#     uery (str): The search query provided by the user.
#     Returns:        
#     str: The search results relevant to the query.
#     """
#     print(f"Performing search for query: {query}")

#     # return "Ajmer weather is sunny with a high of 40°C and a low of 28°C."
#     return tavily.search(query)


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# tools = [search]
tools = [TavilySearch()]

agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from ai-agents-with-langchain-project!")
    result = agent.invoke({"messages": [HumanMessage(content="Give me 3 jobs for Ai engineeer role in jaipur featured on linkedin ")]})
    print(f"Agent response: {result}")


if __name__ == "__main__":
    main()
