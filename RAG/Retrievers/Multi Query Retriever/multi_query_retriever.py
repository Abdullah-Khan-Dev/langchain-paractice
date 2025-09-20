from langchain_google_genai import GoogleGenerativeAIEmbeddings, GoogleGenerativeAI
from langchain.retrievers.multi_query import MultiQueryRetriever
from langchain_chroma import Chroma
from langchain.schema import Document
from dotenv import load_dotenv
from wikipedia import search

load_dotenv()
# Define documents with different topics
all_docs = [
    Document(
        page_content="Regular walking boosts heart health and can reduce symptoms of depression.",
        metadata={"source": "H1"}
    ),
    Document(
        page_content="Consuming leafy greens and fruits helps detox the body and improve longevity.",
        metadata={"source": "H2"}
    ),
    Document(
        page_content="Deep sleep is crucial for cellular repair and emotional regulation.",
        metadata={"source": "H3"}
    ),
    Document(
        page_content="Mindfulness and controlled breathing lower cortisol and improve mental clarity.",
        metadata={"source": "H4"}
    ),
    Document(
        page_content="Drinking sufficient water throughout the day helps maintain metabolism and energy.",
        metadata={"source": "H5"}
    ),
    Document(
        page_content="The solar energy system in modern homes helps balance electricity demand.",
        metadata={"source": "I1"}
    ),
    Document(
        page_content="Python balances readability with power, making it a popular system design language.",
        metadata={"source": "I2"}
    ),
    Document(
        page_content="Photosynthesis enables plants to produce energy by converting sunlight.",
        metadata={"source": "I3"}
    ),
    Document(
        page_content="The 2022 FIFA World Cup was held in Qatar and drew global energy and excitement.",
        metadata={"source": "I4"}
    ),
    Document(
        page_content="Black holes bend spacetime and store immense gravitational energy.",
        metadata={"source": "I5"}
    ),
]
# Initialize vector store with Google Generative AI embeddings
vector_store = Chroma(
    embedding_function=GoogleGenerativeAIEmbeddings(model='gemini-embedding-001'),
    persist_directory='./chroma_db',
    collection_name='my_collection',
)
# Add documents to the vector store
# vector_store.add_documents(all_docs)
# Create a retriever from the vector store
similarity_retriever = vector_store.as_retriever(search_kwargs={"k": 5}, search_type="similarity")
# Initialize Multi Query Retriever
retriever = MultiQueryRetriever.from_llm(
    retriever=vector_store.as_retriever(search_kwargs={"k": 5}),
    llm=GoogleGenerativeAI(model='gemini-1.5-flash'),
)
# Example query
query = "How to improve energy levels and maintain balance?"
# Retrieve relevant documents
similarity_results = similarity_retriever.invoke(query)
multi_query_results = retriever.invoke(query)

print("--- Similarity Retriever Results ---")
for num, doc in enumerate(similarity_results):
    print(f"Result {num + 1}: {doc.page_content} (Source: {doc.metadata['source']})")
print("\n--- Multi Query Retriever Results ---")
for num, doc in enumerate(multi_query_results):
    print(f"Result {num + 1}: {doc.page_content} (Source: {doc.metadata['source']})")