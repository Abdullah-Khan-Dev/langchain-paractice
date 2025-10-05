from langchain_google_genai import ChatGoogleGenerativeAI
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
    """Convert currency using exchangerate-api.com."""
    url = f"https://v6.exchangerate-api.com/v6/e66ddd1ec1946d700081777c/pair/{from_currency}/{to_currency}/{amount}"
    return requests.get(url).json()["conversion_result"]

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
model = model.bind_tools([add, exchange_currency])
response = model.invoke("Convert 100 EUR to USD")
print(exchange_currency.invoke(response.tool_calls[0]["args"]))