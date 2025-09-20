from langchain_community.retrievers import WikipediaRetriever


query = "Albert Einstein"
retriever = WikipediaRetriever(
    top_k_results=2,
    lang='en',
)
res = retriever.invoke(query)
print(res)
