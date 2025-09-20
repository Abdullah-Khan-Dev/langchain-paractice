from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type

class AddInput(BaseModel):
    a: int = Field(..., description="The first number to add")
    b: int = Field(..., description="The second number to add")

class Add(BaseTool):
    name : str = "add",
    description : str = "Add two numbers and return the result.",
    args_schema : Type[BaseTool] = AddInput

    def _run(self, a: int, b: int) -> int:
        """Add two numbers."""
        return a + b

    # Using this BaseTool method for async
    async def _arun(self, a: int, b: int) -> int:
        """Add two numbers asynchronously."""
        return a + b

add_tool = Add()
result = add_tool.invoke({"a": 6, "b": 7})
print(result)