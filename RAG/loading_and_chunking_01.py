import truststore
truststore.inject_into_ssl()

from langchain_core.documents import Document

doc=Document(
    page_content="RAG gives a language model access to documents it was never trained on.",
    metadata={"source":"notes.txt","page":1,"author":"A.Writer"}
)
print(doc.page_content)
print(doc.metadata)
print(doc)