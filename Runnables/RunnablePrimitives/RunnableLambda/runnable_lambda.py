from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableLambda, RunnableSequence, RunnableParallel, RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
prompt =  PromptTemplate (
    template="Generate a one line joke in this topic : {topic}",
    input_variables = ['topic']
)
def count_words(para : str) -> int :
    count = 0
    for word in para:
        if word == " ":
            count += 1
    return count
parser = StrOutputParser()
chain = RunnableSequence(prompt, model, parser) | RunnableParallel({
    "joke" : RunnablePassthrough(),
    "words" : RunnableLambda(lambda x : count_words(x))
})
response = chain.invoke({"topic" : "Artificial Intelligence"})
print(response)