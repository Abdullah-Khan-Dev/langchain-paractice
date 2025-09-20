**Vector Store Retriever**

A Vector Store Retriever in LangChain is the most common type of retriever. It enables you to search and fetch documents from a vector store based on **semantic similarity** using vector embeddings.

**How It Works**

1. Documents are stored in a vector store (e.g., FAISS, Chroma, Weaviate).
2. Each document is converted into a dense vector using an embedding model.
3. When a user enters a query:

   * The query is also converted into a vector.
   * The retriever compares the query vector with the stored vectors.
   * It retrieves the **top-k most similar documents**.

---