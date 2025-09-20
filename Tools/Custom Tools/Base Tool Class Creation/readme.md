BaseTool is the abstract base class for all tools in LangChain.
It defines the core structure and interface that any tool must follow, whether it's a simple one-liner or a fully customized function.
All other tool types like @tool, StructuredTool are built on top of
BaseTool