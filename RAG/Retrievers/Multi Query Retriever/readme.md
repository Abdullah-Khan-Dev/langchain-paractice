**Multi-Query Retriever**

Sometimes a single query might not capture all the different ways information can be expressed in your documents.

**Example:**
Query: *“How can I stay healthy?”*
This could mean:

* What should I eat?
* How often should I exercise?
* How can I manage stress?

A simple similarity search might miss documents that cover these aspects but don’t explicitly use the word *“healthy.”*

**How It Works**

1. Takes your original query
2. Uses an LLM (e.g., GPT-3.5) to generate multiple semantically different versions of the query
3. Performs retrieval for each sub-query
4. Combines and deduplicates the results

---