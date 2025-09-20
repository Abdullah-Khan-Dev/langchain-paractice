from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.prompts import load_prompt
from dotenv import load_dotenv
load_dotenv()

# template.save("Template.json")

template = load_prompt('../PromptTemplates/Template.json')
model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')

chat_history = []
while True:
    question = input("You: ")
    chat_history.append(HumanMessage(content=question))
    if question.lower() == 'exit':
        break
    chain = template | model
    result = chain.invoke({"question": chat_history})
    chat_history.append(AIMessage(content=result.content))
    print("Ai: " + result.content)

print(chat_history)