from langchain_community.tools import DuckDuckGoSearchRun, ShellTool


search = DuckDuckGoSearchRun()
query = "What is LangChain?"
result = search.invoke(query)
print(result)

shell = ShellTool()
command = "whoami "
output = shell.invoke(command)
print(output)