from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Literal, Optional

class QNA(BaseModel):
    answer: str = Field(..., description="The answer to the question")
    question: Literal["easy", "medium", "hard"] = Field(..., description="The question asked by user ranks it.")
    details: Optional[str] = Field(None, description="Additional details about the answer, if any")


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
print(response.model_dump())

