import truststore
truststore.inject_into_ssl()

import os,urllib.request
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

PAPERS={"attention": "1706.03762", "qzhou": "2508.21632"}
PICK={"attention":[3,4],"qzhou":[0,1]}
pages=[]

for name,arxiv_id in PAPERS.items():
    if not os.path.exists(f"{name}.pdf"):
        urllib.request.urlretrieve(f"https://arxiv.org/pdf/{arxiv_id}",f"{name}.pdf")
docs=PyPDFLoader(f"{name}.pdf").load()
pages+=[docs[i] for i in PICK[name]]

chunks=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200).split_documents(pages)
print(repr(chunks))
for i,c in enumerate(chunks):
    c.id=f"c{i}"
print(len(pages),"pages-->",len(chunks),"chunks")

store=InMemoryVectorStore.from_documents(chunks,GoogleGenerativeAIEmbeddings(model="gemini-embedding-001"))

for q in ["What is scaled dot-product attention?", "Which model is QZhou-Embedding built on?"]:
    print(q)
    for doc, score in store.similarity_search_with_score(q,k=3):
        print(" ",round(score,3),doc.id,doc.metadata["source"],doc.metadata["page"],repr(doc.page_content[:40]))