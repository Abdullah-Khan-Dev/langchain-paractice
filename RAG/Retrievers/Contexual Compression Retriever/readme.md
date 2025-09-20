**Contextual Compression Retriever**

The **Contextual Compression Retriever** in LangChain is an advanced retriever that improves retrieval quality by **compressing documents after retrieval**—keeping only the parts that are relevant to the user’s query.

**Example**

**Query:** *“What is photosynthesis?”*

**Retrieved Document (traditional retriever):**
*"The Grand Canyon is a famous natural site. Photosynthesis is how plants convert light into energy. Many tourists visit every year."*

**Problem:**

* The retriever returns the **entire paragraph**
* Only one sentence is actually relevant to the query
* The rest is irrelevant noise that:

  * Wastes context window space
  * May confuse the LLM

**What Contextual Compression Retriever does:**
Instead of returning the whole paragraph, it extracts only the relevant portion:
*"Photosynthesis is how plants convert light into energy."*

**How It Works**

1. A **base retriever** (e.g., FAISS, Chroma) retrieves *N* documents.
2. A **compressor** (usually an LLM) is applied to each document.
3. The compressor keeps only the query-relevant parts, discarding irrelevant content.

**When to Use**

* Your documents are **long** and contain **mixed information**
* You want to **reduce context length** for the LLM
* You need **clean, focused retrieval results**

---