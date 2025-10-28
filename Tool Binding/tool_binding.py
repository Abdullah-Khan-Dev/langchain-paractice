from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain.tools import tool
from dotenv import load_dotenv
import requests
load_dotenv()

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@tool
def exchange_currency(amount: float, from_currency: str, to_currency: str) -> float:
    """Convert currency using exchangerate-api.com. Using this tool, you can convert an amount from one currency to another."""
    url = f"https://v6.exchangerate-api.com/v6/e66ddd1ec1946d700081777c/pair/{from_currency}/{to_currency}/{amount}"
    return requests.get(url).json()["conversion_result"]

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
messages = []
messages.append(HumanMessage(content="Convert 100 EUR to USD"))

# tool binding
model = model.bind_tools([add, exchange_currency])
response = model.invoke(messages)
messages.append(response)

# tool calling
messages.append(exchange_currency.invoke(response.tool_calls[0]))
print(messages)
response = model.invoke(messages)
print(response)