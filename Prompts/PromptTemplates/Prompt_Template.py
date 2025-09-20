from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

#template
template = PromptTemplate(
    template=
    """
    You are a helpful assistant. Who answers question in as minimum answer an possible {question}.
    """,
    validate_template=True,
    input_variables = ["question"]
)

prompt = template.invoke({"question": "What is the machine learning?"})
llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
result = llm.invoke(prompt)
print(result.content)