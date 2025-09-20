from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence, RunnableBranch, RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
prompt =  PromptTemplate (
    template="Write a report on this topic : {topic}",
    input_variables = ['topic']
)
prompt2 = PromptTemplate(
    template="Summarize this text : {text}",
    input_variables=['text']
)
parser = StrOutputParser()

chain = RunnableSequence(prompt, model, parser) | RunnableBranch(
    (lambda x : len(x.split()) > 500, RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough()
)
response = chain.invoke({"topic":"Generative Ai"}).strip()
print(response)