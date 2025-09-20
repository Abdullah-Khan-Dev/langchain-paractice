from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-8B",
    task="text-generation",
)
parser = JsonOutputParser()
template = PromptTemplate(
    template="Write a name, age, city of a fictional person. {format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)
# Without Chains
# prompt = template.format()
model = ChatHuggingFace(llm=llm)
# response = model.invoke(prompt)
# final_result = parser.parse(response.content)

chain = template | model | parser
response = chain.invoke({})
print(response)

