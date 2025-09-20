from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain.schema import Document
from dotenv import load_dotenv
load_dotenv()

documents = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a vector database optimized for LLM-based search."),
    Document(page_content="Embeddings convert text into high-dimensional vectors."),
    Document(page_content="OpenAI provides powerful embedding models."),
]
prompt = PromptTemplate(
    template=
    """
    You are helpful assistant who answers
    user query according to the context you have.
    Always answer user's query according to the context,
    if query's answer is not in the context,
    then apologize and say I do not know.
    This the context you have {context}.
    User's question : {question}.
    """,
    validate_template=True,
    input_variables = ["question", "context"]
)
vector_store = Chroma(
    embedding_function=GoogleGenerativeAIEmbeddings(model='gemini-embedding-001'),
    persist_directory='./chroma_db',
    collection_name='my_collection',
)
# vector_store.add_documents(documents)
# To convert vector_store into retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

query = "What is Chroma used for?"

chain = RunnableParallel({
    "context": retriever,
    "question": RunnablePassthrough()
}) | prompt
res = chain.invoke(query)
print(res)