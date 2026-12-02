#Seeing the overlap
#A short text makes the overlap visible. 
# With a chunk size of 90 characters and an overlap of 30, 
# each chunk starts with words that ended the one before

import truststore
truststore.inject_into_ssl()

from langchain_text_splitters import RecursiveCharacterTextSplitter

text=("RAG splits long documents into chunks. Each chunk is embedded and stored. "
    "At question time the closest chunks are retrieved. They are placed in the prompt. "
    "The model then answers from them.")

splitter=RecursiveCharacterTextSplitter(chunk_size=90,chunk_overlap=30)

for chunk in splitter.split_text(text):
    print(repr(chunk))