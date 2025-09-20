from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import load_prompt
from dotenv import load_dotenv
load_dotenv()

# template.save("Template.json")

template = load_prompt('../Prompts/PromptTemplates/Template.json')
model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')

while True:
    question = input("You: ")
    if question.lower() == 'exit':
        break
    chain = template | model
    result = chain.invoke({"question": question})
    print("Ai: " + result.content)