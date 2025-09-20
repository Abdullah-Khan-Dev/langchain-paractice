**MMR Retriever (Maximal Marginal Relevance Retriever)**

*How can we pick results that are not only relevant to the query but also different from each other?*

MMR is an information retrieval algorithm designed to **reduce redundancy** in the retrieved results while still maintaining **high relevance** to the query.

**Why MMR Retriever?**
In a regular similarity search, the retrieved documents may be:

* Very similar to each other
* Repeating the same information
* Lacking diverse perspectives

**MMR Retriever solves this by:**

* Selecting the most relevant document first
* Choosing the next document that is both relevant **and** least similar to already selected documents
* Continuing this process to maximize diversity

**Why it’s useful in RAG pipelines:**

* Ensures the context window contains diverse yet relevant information
* Particularly effective when documents are **semantically overlapping**

---