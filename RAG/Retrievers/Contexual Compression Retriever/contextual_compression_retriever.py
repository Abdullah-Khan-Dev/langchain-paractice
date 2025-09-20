from langchain.retrievers.document_compressors import LLMChainExtractor
from langchain_google_genai import GoogleGenerativeAIEmbeddings, GoogleGenerativeAI
from langchain.retrievers.contextual_compression import ContextualCompressionRetriever
from langchain_chroma import Chroma
from langchain.schema import Document
from dotenv import load_dotenv

load_dotenv()

docs = [
    Document(
        page_content=(
            "The Grand Canyon is one of the most visited natural wonders in the world. "
            "Photosynthesis is the process by which green plants convert sunlight into energy. "
            "Millions of tourists travel to see it every year. The rocks date back millions of years."
        ),
        metadata={"source": "Doc1"}
    ),
    Document(
        page_content=(
            "In medieval Europe, castles were built primarily for defense. "
            "The chlorophyll in plant cells captures sunlight during photosynthesis. "
            "Knights wore armor made of metal. Siege weapons were often used to breach castle walls."
        ),
        metadata={"source": "Doc2"}
    ),
    Document(
        page_content=(
            "Basketball was invented by Dr. James Naismith in the late 19th century. "
            "It was originally played with a soccer ball and peach baskets. "
            "The NBA is now a global league."
        ),
        metadata={"source": "Doc3"}
    ),
    Document(
        page_content=(
            "The history of cinema began in the late 1800s. Silent films were the earliest form. "
            "Thomas Edison was among the pioneers. Photosynthesis does not occur in animal cells."
        ),
        metadata={"source": "Doc4"}
    ),
]

vector_store = Chroma(
    embedding_function=GoogleGenerativeAIEmbeddings(model='gemini-embedding-001'),
    persist_directory='./chroma_db',
    collection_name='my_collection',
)
# vector_store.add_documents(docs)
base_retriever = vector_store.as_retriever(search_kwargs={"k": 5})

# Initialize the compression model
llm = GoogleGenerativeAI(model='gemini-1.5-flash')
compressor = LLMChainExtractor.from_llm(llm)
# Create the Contextual Compression Retriever
compression_retriever = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=compressor,
)
query = 'What is photosynthesis?'
result = compression_retriever.invoke(query)
for num, doc in enumerate(result):
    print(f"Result {num + 1}: {doc.page_content} (Source: {doc.metadata['source']})")