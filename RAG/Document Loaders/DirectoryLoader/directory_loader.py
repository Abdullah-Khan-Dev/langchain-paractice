from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()
loader = DirectoryLoader(
    "./files/",
    glob="*.pdf",
    loader_cls= PyPDFLoader,
)
load = loader.load()
lazy_load = loader.lazy_load()
for doc in lazy_load:
    print(doc)