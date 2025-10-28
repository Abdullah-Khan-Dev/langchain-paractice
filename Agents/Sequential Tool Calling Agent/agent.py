from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from toolkit import CurrencyExchangeApi
from dotenv import load_dotenv
load_dotenv()

tools = {
    "get_convertion_rate": CurrencyExchangeApi().get_tools()[0],
    "convert_currency": CurrencyExchangeApi().get_tools()[1],
}

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
model = model.bind_tools(CurrencyExchangeApi().get_tools())
messages = [HumanMessage(content="Convert 100 USD to EUR.")]
response = model.invoke(messages)
messages.append(response)
print(tools[response.tool_calls[0]["name"]].invoke(response.tool_calls[0]))
messages.append(tools[response.tool_calls[0]["name"]].invoke(response.tool_calls[0]))
response = model.invoke(messages)
print(response)