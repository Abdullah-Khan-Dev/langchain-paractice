from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate, StringPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-8B",
    task="text-generation",
)

template1 = PromptTemplate(
    input_variables=["topic"],
    template="Write a 500 words report on this topic : {topic}",
)
template2 = PromptTemplate(
    input_variables=["report"],
    template="Write a 5 line summary on this report : {report}",
)
model = ChatHuggingFace(llm=llm)
# Simple Method response.content which cannot be used in chains
# prompt1 = template1.format(topic="Artificial Intelligence")
# response1 = model.invoke(prompt1)
# prompt2 = template2.format(report=response1.content)
# response = model.invoke(prompt2)

parser = StrOutputParser()
# chain = template1 | model | parser | template2 | model | parser
chain = template1
response = chain.invoke({"topic": "Artificial Intelligence"})
print(response.to_string())