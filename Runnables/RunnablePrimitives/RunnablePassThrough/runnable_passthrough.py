from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
prompt =  PromptTemplate (
    template="Write a one line joke in this topic : {topic}",
    input_variables = ['topic']
)
prompt2 = PromptTemplate (
    template="Write two line's of explanation of this joke : {joke}",
    input_variables=['joke'],
)
parser = StrOutputParser()
chain = RunnableSequence(prompt, model, parser) | RunnableParallel({
    "joke" : RunnablePassthrough(),
    "explanation" : RunnableSequence(prompt2, model, parser )
})
response = chain.invoke({"topic" : "Artificial Intelligence"})
print(response)