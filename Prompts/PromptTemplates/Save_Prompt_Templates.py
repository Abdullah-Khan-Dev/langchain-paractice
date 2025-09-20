from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import load_prompt
from dotenv import load_dotenv
load_dotenv()

# template.save("Template.json")

template = load_prompt('Template.json')

prompt = template.invoke({"question": "What is the machine learning?"})
llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
result = llm.invoke(prompt)
print(result.content)