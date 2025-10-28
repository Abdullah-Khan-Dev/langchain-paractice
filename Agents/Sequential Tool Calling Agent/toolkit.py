from langchain.tools import StructuredTool
from pydantic import BaseModel, Field
import requests

class CurrencyConvertionRate(BaseModel):
    from_currency: str = Field(..., description="The currency you want to convert from")
    to_currency: str = Field(..., description="The currency you want to convert to")

def get_conversion_rate(from_currency: str, to_currency: str) -> float:
    res = requests.get(f"https://v6.exchangerate-api.com/v6/e66ddd1ec1946d700081777c/pair/{from_currency}/{to_currency}")
    return res.json()["conversion_rate"]


get_convertion_rate = StructuredTool.from_function(
    name="get_convertion_rate",
    func= get_conversion_rate,
    args_schema=CurrencyConvertionRate,
    description="Get the conversion rate between two currencies.",
)

class ConvertCurrency(BaseModel):
    amount: float = Field(..., description="The amount of money you want to convert")
    convertion_rate: float = Field(..., description="The conversion rate between the two currencies")

def convert_currency(amount: float, convertion_rate: float) -> float:
    return amount * convertion_rate

convert_currency = StructuredTool.from_function(
    name="convert_currency",
    func= convert_currency,
    args_schema=ConvertCurrency,
    description="Convert an amount of money from one currency to another using the conversion rate.",
)


class CurrencyExchangeApi:
    """A toolkit for currency exchange operations."""
    tools = [get_convertion_rate, convert_currency]
    def get_tools(self):
        return self.tools