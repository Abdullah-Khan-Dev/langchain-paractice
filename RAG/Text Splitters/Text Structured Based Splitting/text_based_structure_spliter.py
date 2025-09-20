from langchain.text_splitter import RecursiveCharacterTextSplitter

text = '''
My name is Nitish
I am 35 years old

I live in gurgaon
How are you?
'''
splitter = RecursiveCharacterTextSplitter(
    chunk_size=25,
    chunk_overlap=0,
    # separators=["\n\n", "\n", " ", ""], Then it will ignore chunk_size and only split based on separator 
)
res = splitter.split_text(text)
print(res)