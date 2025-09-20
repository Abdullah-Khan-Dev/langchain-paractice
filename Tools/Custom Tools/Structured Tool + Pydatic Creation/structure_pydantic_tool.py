from langchain.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(..., description="The first number to multiply")
    b: int = Field(..., description="The second number to multiply")

def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b

structured_multiply_tool = StructuredTool.from_function(
    name="multiply",
    func=multiply,
    args_schema=MultiplyInput,
    description="Multiply two numbers and return the result.",
)

result = structured_multiply_tool.invoke({"a": 6, "b": 7})
print(result)
print(structured_multiply_tool.name)
print(structured_multiply_tool.description)
print(structured_multiply_tool.args_schema.model_json_schema( ))