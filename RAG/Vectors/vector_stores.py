from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.schema import Document
from dotenv import load_dotenv

load_dotenv()

# doc1 = Document(
#     page_content='Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass.',
#     metadata={'agriculture': True, 'weather': 'sunny'}
# )
# doc2 = Document(
#     page_content='The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.',
#     metadata={'sports': True, 'cricket': True}
# )

# docs = [doc1, doc2]

vector_store = Chroma(
    embedding_function=GoogleGenerativeAIEmbeddings(model='gemini-embedding-001'),
    persist_directory='./chroma_db',
    collection_name='my_collection',
)
# vt = vector_store.as_retriever(filter={'sports': True})
# res=vt.invoke('What is IPL?')

# vector_store.add_documents(docs)

# res = vector_store.get(include=['embeddings','metadatas', 'documents'])

# res = vector_store.similarity_search(
#     query='What is IPL?', k=2
# )

# Filter
res = vector_store.similarity_search_with_score(
    query='What is IPL?',
    filter={'sports': True},
)

print(res)