from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from dotenv import load_dotenv
load_dotenv()

def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
model = model.bind_tools([add])
response = model.invoke("What is 6 + 7?")
print(response)