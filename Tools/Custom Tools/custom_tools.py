from langchain_core.tools import tool


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


result = multiply.invoke({"a": 6, "b": 7})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)

# This what AI sees
print(multiply.args_schema.model_json_schema())
