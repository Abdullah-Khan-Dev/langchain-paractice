from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel
from dotenv import load_dotenv
load_dotenv()

gemini = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation",
)
gpt = ChatHuggingFace(llm=llm)
parser = StrOutputParser()
text = """
NumPy, or Numerical Python, is a foundational Python library for scientific computing, primarily known for its powerful N-dimensional array object, ndarray.
Key Features and Concepts:
ndarray Object:
The core of NumPy, representing a multi-dimensional array of homogeneous data (all elements of the same type). Unlike Python lists, ndarray objects have fixed sizes upon creation, and resizing creates a new array.
Performance:
NumPy arrays are significantly faster and more memory-efficient than standard Python lists for numerical operations, due to their contiguous memory allocation and optimized C/Fortran implementations.
Vectorized Operations:
NumPy allows for element-wise operations on arrays without explicit loops, leading to more concise and efficient code.
Broadcasting:
A mechanism that allows NumPy to perform operations on arrays of different shapes, automatically aligning them for computation.
Mathematical Functions:
Provides a rich set of mathematical functions for linear algebra (e.g., matrix multiplication, inversion), Fourier transforms, random number generation, and statistical operations (e.g., mean, median, standard deviation).
Data Types (dtype):
Each ndarray has an associated dtype object, defining the type of elements within the array (e.g., int, float, bool). NumPy often infers the dtype but can be explicitly specified.
Creation:
Arrays can be created from Python lists using np.array(), or pre-built arrays can be generated with functions like np.zeros(), np.ones(), np.full(), and np.random.rand().
Indexing and Slicing:
Elements and sub-arrays can be accessed and manipulated using various indexing and slicing techniques, similar to Python lists but with enhanced multi-dimensional capabilities.
Integration:
Seamlessly integrates with other scientific computing libraries in Python, such as Pandas, SciPy, and scikit-learn.
Why Use NumPy?
Speed and Efficiency:
Crucial for handling large datasets and computationally intensive tasks in data science, machine learning, and scientific research.
Simplicity and Readability:
Vectorized operations reduce code complexity compared to traditional Python loops.
Foundation for Data Science:
Many other popular data science libraries rely on NumPy as their underlying data structure.
"""
prompt1 = PromptTemplate (
    template="Generate good precise notes for students, notes should be conceptual and precise no extra text, for this text : {text}",
    input_variables=["text"],
)
prompt2 = PromptTemplate (
    template="Generate quiz of 5 questions from this text, just create questions because this is a quiz : {text}",
    input_variables=["text"],
)
prompt3 = PromptTemplate (
    template="Merge the notes and questions, notes should be top and question will be below, notes: {notes} and questions: {questions}",
    input_variables=["notes", "questions"],
)

parallel_chain = RunnableParallel({
    "notes": prompt1 | gemini | parser,
    "questions": prompt2 | gpt | parser,
})
merge_chain = prompt3 | gemini | parser

chain = parallel_chain | merge_chain
response = chain.invoke({"text": text})
print(response)