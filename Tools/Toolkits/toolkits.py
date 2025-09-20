from langchain.tools import tool

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
@tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b

class MathToolkit:
    """A toolkit for math operations."""
    def get_tools(self):
        return [add, subtract]

tools = MathToolkit().get_tools()
print(tools)