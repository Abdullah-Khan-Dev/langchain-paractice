from langchain_community.document_loaders import CSVLoader

loader = CSVLoader('./winequality-red.csv')
print(loader.load()[1].page_content)