from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-8B",
    task="text-generation",
)
model = ChatHuggingFace(llm=llm)

class User(BaseModel):
    name : str = Field(..., description="The user's full name", pattern="^[A-Z]+$")
    age : int = Field(..., description="The user's age in years", ge=18, le=60)
    city : str = Field(..., description="The city where the user lives", pattern="^[A-Z]+$")

parser = PydanticOutputParser(pydantic_object=User)

template = PromptTemplate(
    template="Generate name, age, city of a fictional person. {format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)
chain = template | model | parser
response = chain.invoke({})
print(response)