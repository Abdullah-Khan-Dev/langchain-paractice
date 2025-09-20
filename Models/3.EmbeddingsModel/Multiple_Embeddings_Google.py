from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model='gemini-embedding-001')

queries = [
    'What is the capital of France?',
    'What is the capital of Germany?',
]

result = embeddings.embed_documents(queries)
print(result)