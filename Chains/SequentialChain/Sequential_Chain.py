from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
parser = StrOutputParser()
template = PromptTemplate (
    template="Answer user question in a single word, here is the user question : {question}?",
    input_variables=["question"],
)
template2 = PromptTemplate (
    template="Translate this word to French, just only give the translation of: {word}",
    input_variables=["word"],
)

chain = template | model | parser | template2 | model | parser
response = chain.invoke({"question": "What is the capital of France?"})
print(response)