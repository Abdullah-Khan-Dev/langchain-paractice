from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

loader = TextLoader("cricket.txt", encoding="utf8")
parser = StrOutputParser()
prompt = PromptTemplate(
    template="Answer the user's question based on the context : {context} \n Question : {question}",
)
model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
chain =  prompt | model | parser
response = chain.invoke({"context": loader.load()[0].page_content, "question": "Who won the match?"})
print(response)

