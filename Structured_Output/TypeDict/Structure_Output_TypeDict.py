from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from typing import TypedDict

class QNA(TypedDict):
    answer: str

load_dotenv()
model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
model = model.with_structured_output(QNA)
template = PromptTemplate(
    template=
    """
    You are a helpful assistant. Who answers question in as minimum answer an possible {question}.
    """,
    validate_template=True,
    input_variables = ["question"]
)
chain = template | model
response = chain.invoke({"question": "What is the capital of france?"})
print(response)

