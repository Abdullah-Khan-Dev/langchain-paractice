from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
load_dotenv()


# history
chat_history = []

# Define the chat prompt template
template = ChatPromptTemplate([
    ("system", "You are a helpful assistant. Who answers question in one word always."),
    MessagesPlaceholder("chat_history"),
])

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')

# Create a chain with the template
chain = template | model

while True:
    question = input("You: ")
    chat_history.append(HumanMessage(content=question))  # Append the user's question to the chat history
    if question.lower() == 'exit':
        break
    # Invoke the chain with the question and chat history
    result = chain.invoke({"chat_history": chat_history})
    chat_history.append(AIMessage(content=result.content))  # Append the AI's response to the chat history
    print("Ai: " + result.content)  # Print the AI's response

print(chat_history)