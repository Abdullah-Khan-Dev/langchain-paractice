from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel, RunnableSequence
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
parser = StrOutputParser()
prompt1 =  PromptTemplate (
    template="Generate a one line tweet on this topic : {topic}",
    input_variables = ['topic']
)
prompt2 =  PromptTemplate (
    template="Generate a one line quote to post on instagram on this topic : {quote}",
    input_variables = ['quote']
)
parallel_chain = RunnableParallel({
    "tweet" : RunnableSequence(prompt1, model, parser),
    "instagram" : RunnableSequence(prompt2, model, parser),
})
response = parallel_chain.invoke({"topic":"Generative Ai", "quote":"Machine Learning "})
print(response )