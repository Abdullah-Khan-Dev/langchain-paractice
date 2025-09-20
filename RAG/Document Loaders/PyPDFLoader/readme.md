It reads pdf page by page and convert each page into
Document object and return list of Document objects.Not
for complex pdf with tables and images.

#### PDF Loaders in LangChain
- PyPDFLoader (Simple, clean, for textual content)
- PDFlumberLoader (Handles complex layouts, tables)
- UnstructuredPDFLoader or AmazonTexttractPDFLoader (Scanned / Pdfs with images)
- PyMuPDFLoader (Need layout and image data)
- UnstructuredPDFLoader (Want best structure extraction)
- DoclingoPDFLoader (Best for super complex pdfs, docx, pptx etc)