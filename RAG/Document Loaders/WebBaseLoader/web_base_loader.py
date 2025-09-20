from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://en.wikipedia.org/wiki/Machine_learning")
data = loader.load()
print(data[0].metadata)