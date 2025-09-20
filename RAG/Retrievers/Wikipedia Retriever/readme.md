It hits the wikipedia api to fetch relevant articles
and gives Langchain document objects and gives the 
relevant articles using keyword matching.

**Wikipedia Retriever**

The Wikipedia Retriever is a tool that fetches the most relevant content from Wikipedia for a given query.

**How It Works**

1. You provide a query (e.g., *"Albert Einstein"*)
2. The query is sent to Wikipedia’s API
3. The retriever fetches the most relevant articles
4. The results are returned as **LangChain Document** objects

---