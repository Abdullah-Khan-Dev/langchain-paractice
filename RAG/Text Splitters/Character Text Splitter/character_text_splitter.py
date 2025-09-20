from langchain.text_splitter import CharacterTextSplitter
from langchain.document_loaders import PyPDFLoader

loader = PyPDFLoader("cv.pdf")
docs = loader.load()

text = '''
The rapid growth of technology is transforming how we live, work, and communicate. From artificial intelligence to renewable energy, innovation is shaping industries and creating new opportunities. Adapting to these changes requires continuous learning, resilience, and a mindset open to progress and collaboration.
'''

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator="",
)
# res = splitter.split_text(text)
res = splitter.split_documents(docs )
print(res)