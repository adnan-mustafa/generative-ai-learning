#Checking the text a parser returned

import truststore
truststore.inject_into_ssl()

import os,urllib.request

from langchain_community.document_loaders import TextLoader,DirectoryLoader,PyPDFLoader

PAPERS={"attention":"1706.03762","qzhou":"2508.21632","objdet":"1807.05511"}

pages=[]

for name,arxiv_id in PAPERS.items():
    if not os.path.exists(f"{name}.pdf"):
        urllib.request.urlretrieve(f"https://arxiv.org/pdf/{arxiv_id}",f"{name}.pdf")
    docs=PyPDFLoader(f"{name}.pdf").load()
    for d in docs:
        d.metadata["source_file"]=f"{name}.pdf"
    pages+=docs

qzhou_first=next(d for d in pages if d.metadata["source_file"]=="qzhou.pdf" and d.metadata["page"]==0)
start=qzhou_first.page_content.index("ranking")
print(repr(qzhou_first.page_content[start-30:start+50]))