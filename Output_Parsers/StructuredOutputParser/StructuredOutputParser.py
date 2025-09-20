from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-8B",
    task="text-generation",
)

schema = [
    ResponseSchema(name="difficult", description="Rank user question in 'easy', 'medium', 'hard'"),
    ResponseSchema(name="answer", description="Answer user question in one word only"),
]
parser = StructuredOutputParser.from_response_schemas(schema)
template = PromptTemplate(
    template="Answer user's question in one word only, here is the question: {question} {format_instructions}",
    input_variables=["question"],
    partial_variables={'format_instructions': parser.get_format_instructions()},
)
model = ChatHuggingFace(llm = llm)
chain = template | model | parser
response = chain.invoke({'question':"What is (2*2-9/3)/8-9"})
print(response)

