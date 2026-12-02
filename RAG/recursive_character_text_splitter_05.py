#RecursiveCharacterTextSplitter cuts text to at most chunk_size characters. 
# It prefers to cut at a paragraph break, then at a line break, then at a space, 
# then between characters, so chunks tend to end where a thought ends. In the video 
# the same kind of settings turn four PDFs of 64 pages into 359 chunks; the example 
# below prints the counts for the three papers used here. chunk_overlap repeats the 
# last characters of one chunk at the start of the next, so a sentence cut at the 
# boundary still appears whole in one of the two.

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

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200,separators=["\n\n","\n"," ",""])
chunks=splitter.split_documents(pages)

print(chunks[0])

print(len(pages),"pages -->",len(chunks),"chunks")

sizes=[len(c.page_content) for c in chunks]

print("shortest",min(sizes),"longest",max(sizes),"average",sum(sizes)//len(sizes))

print(chunks[5].metadata["source_file"],chunks[5].metadata["page"])

for size,overlap in [(500,100), (1000,200), (2000,200), (1000,0)]:
    n=len(RecursiveCharacterTextSplitter(chunk_size=size,chunk_overlap=overlap).split_documents(pages))
    print(f"chunk_size={size}, chunk_overlap={overlap}: {n} chunks")