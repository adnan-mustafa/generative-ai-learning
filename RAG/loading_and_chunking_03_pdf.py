import truststore
truststore.inject_into_ssl()

from langchain_community.document_loaders import TextLoader,DirectoryLoader,PyPDFLoader

import os,urllib.request

PAPERS={"attention": "1706.03762", "qzhou": "2508.21632", "objdet": "1807.05511"}

pages=[]

for name,arxiv_id in PAPERS.items():
    if not os.path.exists(f"{name}.pdf"):
        urllib.request.urlretrieve(f"https://arxiv.org/pdf/{arxiv_id}",f"{name}.pdf")
    docs=PyPDFLoader(f"{name}.pdf").load()
    for d in docs:
        d.metadata["source_file"]=f"{name}.pdf"
    pages+=docs

for name in PAPERS:
    print(name,sum(d.metadata["source_file"]==f"{name}.pdf" for d in pages),"pages")
print("total documents:",len(pages))
print(sorted(pages[0].metadata))
print(pages[0].metadata["source_file"],pages[0].metadata["page"],pages[0].metadata["total_pages"])

