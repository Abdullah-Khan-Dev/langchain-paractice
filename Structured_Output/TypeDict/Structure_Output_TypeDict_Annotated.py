from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Literal, Optional

class QNA(TypedDict):
    answer: Annotated[str, "The answer to the question in one word"]
    question: Annotated[Literal["easy", "medium", "hard"], "The question asked by user ranks it."]
    details: Annotated[Optional[str], "Additional details about the answer, if any"]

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
response = chain.invoke({"question": "What is capital of france?"})
print(response)

