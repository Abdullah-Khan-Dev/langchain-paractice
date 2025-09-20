from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.output_parsers import PydanticOutputParser
from langchain.schema.runnable import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
class Sentiment(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(..., description="The sentiment of the review")
sentiment_parser = PydanticOutputParser(pydantic_object=Sentiment)
parser = StrOutputParser()
prompt = PromptTemplate(
    template="Sentiment of this review: {review} {format_instructions}",
    input_variables=["review"],
    partial_variables={"format_instructions": sentiment_parser.get_format_instructions()},
)
feedback_response = PromptTemplate (
    template="You will be given a sentiment of feedback : {feedback}. Reply with appropriate response to user.",
    input_variables=["feedback"]
)
classifier_chain = prompt | model | sentiment_parser
branch_chain = RunnableBranch(
    (lambda x : x.sentiment == "positive", feedback_response | model | parser),
    (lambda x : x.sentiment == "negative", feedback_response | model | parser),
    RunnableLambda(lambda x: "No sentiment detected.")
)
chain = classifier_chain | branch_chain
response = chain.invoke({"review": "The product quality is outstanding and exceeded my expectations!"}).strip()
print(response)