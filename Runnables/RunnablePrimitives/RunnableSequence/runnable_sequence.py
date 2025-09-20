from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
prompt =  PromptTemplate (
    template="Answer user's question in one word only if possible, question : {question}",
    input_variables = ['question']
)
parser = StrOutputParser()
chain = RunnableSequence(prompt, model, parser)
response = chain.invoke({"question" : "What is capital of france?"})
print(response)