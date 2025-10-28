from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain import  hub
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
search = DuckDuckGoSearchRun()
prompt = hub.pull("hwchase17/react")

agent = create_react_agent(
    llm=model,
    tools=[search],
    prompt=prompt,
)
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search],
    verbose=True
)

response = agent_executor.invoke({"input": "What is weather in New York?"})
print(response)